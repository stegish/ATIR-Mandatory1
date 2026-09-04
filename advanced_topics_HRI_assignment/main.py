#!/usr/bin/env python3
"""
Virtual Robot Face with MAR Detection and FAST Speech Recognition
Ultra-fast streaming speech recognition with real-time transcription feedback.
"""
import asyncio
import random
import re
import time
import sys
from robot_face_system import RobotFace, RobotState, RobotExpression
from face_detector import FaceDetector
from speech_handler import SpeechDetector
from voice_handler import RobotVoice
from llm_handler import AsyncLLMHandler, LLMResponse
import threading

# Fixed opening lines spoken the instant a customer is seen, with zero LLM round-trip.
# See CHANGES.md ("Instant canned greeting") for why this is hardcoded instead of generated.
GREETING_LINES = [
    "Hey there, welcome in! What can I get started for you?",
    "Hi! What can I make you today?"
]

# A streamed chunk is flushed to speech once sentence-ending punctuation is followed
# by whitespace (confirming it wasn't just a chunk boundary landing on a period, e.g.
# mid-abbreviation) -- see CHANGES.md ("Streaming sentence-by-sentence TTS").
SENTENCE_END_RE = re.compile(r'[.!?]+\s+')

# Silent tag the LLM prefixes each reply with (never spoken -- stripped before TTS),
# choosing which expression the face should show while that reply is spoken. See
# CHANGES.md ("LLM-driven expressions").
EXPRESSION_TAG_RE = re.compile(r'^\s*\[(NEUTRAL|HAPPY|APOLOGETIC|SURPRISED|PLAYFUL)\]\s*', re.IGNORECASE)

EXPRESSION_BY_NAME = {
    "NEUTRAL": RobotExpression.NEUTRAL,
    "HAPPY": RobotExpression.HAPPY,
    "APOLOGETIC": RobotExpression.APOLOGETIC,
    "SURPRISED": RobotExpression.SURPRISED,
    "PLAYFUL": RobotExpression.PLAYFUL,
}


class Robot:
    """Manages robot state and responses"""
    robot_face = None
    face_detection = None
    speech_detection = None
    robot_voice = None
    llm_handler = None

    # State tracking
    last_speaking = False
    last_face_visible = False
    mouth_speaking = None
    face_visible = None
    head_x = None
    head_y = None
    mar_value = None
    expression_hint = None

    has_greeted = False

    # Buffer of not-yet-spoken text for the in-progress LLM turn, and whether the
    # mic has already been gated for this turn -- see "Streaming sentence-by-sentence TTS".
    stream_buffer = ""
    turn_speech_started = False

    # Whether this turn's leading expression tag has already been parsed out of
    # stream_buffer (or confirmed absent), so handle_LLM_chunk stops checking once
    # it's known -- see resolveExpressionTag().
    expression_tag_resolved = False

    def __init__(self):
        """Initialize all systems."""
        print("Initializing robot")
        self.robot_face = RobotFace()
        self.robot_face.start_animation("idle")
        self.face_detection = FaceDetector(speaking_threshold=0.04)
        self.speech_detection = SpeechDetector(device="hw:0,7")  # sof-hda-dsp DMIC16kHz (built-in mic array, native 16kHz path); by name, not index, since ALSA device indices shift as devices connect/disconnect
      
        self.robot_voice = RobotVoice(
            on_speech_start=self.handleRobotVoiceStarted,
            on_speech_end=self.handleRobotVoiceEnded,
            on_speech_interrupted=self.handleRobotVoiceInterrupted,
        )
    
        self.llm_handler = AsyncLLMHandler()
        self.face_detection.start()

        speech_thread = threading.Thread(target=self.start_speech_detection, daemon=True)
        speech_thread.start()
        print("Started background speech detection")

        # Let systems initialize
        time.sleep(1.0) 


    def updateFaceRecognitionInfo(self):
        # Get tracking data
        status = self.face_detection.get_status()
        self.mouth_speaking = status['speaking']
        self.face_visible = status['face_visible']
        self.head_x = status['head_x']
        self.head_y = status['head_y']
        self.mar_value = status['mar']
        self.expression_hint = status['expression_hint']

        # Handle face detection changes
        if self.face_visible != self.last_face_visible:
            if self.face_visible:
                print("👤 FACE DETECTED")
                self.greetIfNewCustomer()
            else:
                print("👤 FACE LOST")
                # Allow a fresh greeting next time someone steps up to the counter
                self.has_greeted = False
            self.last_face_visible = self.face_visible

    def greetIfNewCustomer(self):
        """
        Speak first when a customer arrives, instead of waiting to be spoken to.
        Uses a fixed canned line rather than an LLM call -- see CHANGES.md
        ("Instant canned greeting") for why.
        """
        if self.has_greeted:
            return
        if self.robot_voice.is_speaking():
            return
        self.has_greeted = True
        greeting = random.choice(GREETING_LINES)
        # Record it in the LLM's own history so it knows it already greeted and
        # doesn't re-introduce itself when the customer's first utterance comes in.
        self.llm_handler._add_to_history("[customer walked up to the counter]", greeting)
        self.robot_face.set_expression(RobotExpression.HAPPY)  # a welcome is a happy moment
        self.makeTheRobotSay(greeting)

    def build_expression_context(self):
        """Turn the current camera-derived expression hint into an ephemeral note for the LLM."""
        if not self.face_visible or not self.expression_hint:
            return None
        return f"[camera hint: {self.expression_hint}]"


    async def handle_human_speech_end(self, transcription: str):
        print(f"END: '{transcription}'")
        if transcription:
            self.processWithLLM(transcription)

    def start_speech_detection(self):
        """this method starts and runs the async voice activity detection in a separate thread"""
        async def speech_loop():
            speech_handler = self.speech_detection

            if not speech_handler.start():
                print("Failed to start speech handler")
                return
            
            try:
                await speech_handler.listen_with_voice_activity_detection(
                    voice_threshold=-40,
                    silence_timeout=3.0,
                    on_end=self.handle_human_speech_end
                )
            finally:
                speech_handler.stop()
        
        asyncio.run(speech_loop())


    def handle_LLM_chunk(self, chunk: str):
        print(chunk, end='', flush=True)
        self.stream_buffer += chunk
        self.resolveExpressionTag()

        # Flush every sentence that's already complete; keep any trailing partial
        # sentence in the buffer until either more text or the final callback arrives.
        last_break = 0
        for match in SENTENCE_END_RE.finditer(self.stream_buffer):
            last_break = match.end()
        if last_break > 0:
            ready_text = self.stream_buffer[:last_break].strip()
            self.stream_buffer = self.stream_buffer[last_break:]
            if ready_text:
                self.speakStreamedText(ready_text)

    def handle_LLM_complete(self, response: LLMResponse):
        print(f"\nComplete response received: {response.content}")
        self.resolveExpressionTag()  # defensive: catch it if the whole reply was one tiny chunk
        # Speak whatever's left in the buffer -- e.g. a final sentence with no
        # trailing space, or the whole reply if it never matched a sentence break.
        remaining = self.stream_buffer.strip()
        self.stream_buffer = ""
        self.turn_speech_started = False
        if response.success and remaining:
            self.speakStreamedText(remaining)

    def resolveExpressionTag(self):
        """
        Look for the leading expression tag (e.g. "[HAPPY]") at the start of the
        streamed buffer, strip it out so it's never spoken, and apply it to the face
        immediately -- before the first word of the reply is even spoken. Only tries
        once per turn: as soon as the buffer has content that isn't the start of a
        tag, it's resolved as "no tag" and left alone from then on.
        """
        if self.expression_tag_resolved or not self.stream_buffer:
            return
        if not self.stream_buffer.startswith('['):
            self.expression_tag_resolved = True
            return
        match = EXPRESSION_TAG_RE.match(self.stream_buffer)
        if match:
            self.stream_buffer = self.stream_buffer[match.end():]
            self.expression_tag_resolved = True
            self.applyExpression(match.group(1).upper())

    def applyExpression(self, name: str):
        expression = EXPRESSION_BY_NAME.get(name, RobotExpression.NEUTRAL)
        self.robot_face.set_expression(expression)

    def speakStreamedText(self, text: str):
        """
        Queue one sentence of a streaming reply. The first sentence of a turn gates
        the mic (like makeTheRobotSay did) and starts a new speech burst; later
        sentences in the same turn are appended to that same burst instead of
        interrupting it. See CHANGES.md ("Streaming sentence-by-sentence TTS").
        """
        if not text:
            return
        if not self.turn_speech_started:
            self.speech_detection.pause_voice_detection(True)
            self.turn_speech_started = True
        self.robot_voice.enqueue(text)

    def handleRobotVoiceEnded(self):
        print("\n unpausing speech recognition \n")
        self.speech_detection.pause_voice_detection(False)
        # This reply's expression only applies while it's being spoken.
        self.robot_face.set_expression(RobotExpression.NEUTRAL)

    def handleRobotVoiceStarted(self, text):
        # Pause transcription so the robot does not transcribe itself.
        print("\n pausing speech recognition \n")
        self.speech_detection.pause_voice_detection(True)

    def handleRobotVoiceInterrupted(self):
        print("\n unpausing speech recognition after interruption \n")
        self.speech_detection.pause_voice_detection(False)
        self.robot_face.set_expression(RobotExpression.NEUTRAL)

    def processWithLLM(self, utterance):
        self.stream_buffer = ""
        self.turn_speech_started = False
        self.expression_tag_resolved = False
        self.robot_face.set_expression(RobotExpression.NEUTRAL)  # clear any leftover expression while it thinks
        asyncio.get_event_loop().create_task(self.llm_handler.send_prompt_streaming(
            utterance,
            callback=self.handle_LLM_chunk,
            final_callback=self.handle_LLM_complete,
            extra_context=self.build_expression_context()
        ))

    def makeTheRobotSay(self, utterance):
        if not utterance:
            return
        # Close the microphone gate before audio playback can begin. The voice
        # callbacks keep it closed for the complete queued speech burst.
        self.speech_detection.pause_voice_detection(True)
        self.robot_voice.speak(utterance)

    def reactWithRobotFace(self):
        self.robot_face.loop()

        if self.robot_voice.is_speaking():
            self.robot_face.set_state(RobotState.SPEAKING)
        else:
            self.robot_face.set_state(RobotState.IDLE)

    def run_loop(self):
        """Main loop"""
        try:
            while self.robot_face.handle_events():
                self.updateFaceRecognitionInfo()
                self.reactWithRobotFace()
                
        except KeyboardInterrupt:
            print("\n🛑 Shutdown requested...")
        except Exception as e:
            print(f"\n❌ Error in main loop: {e}")
            import traceback
            traceback.print_exc()
        
        self.face_detection.stop()
        self.speech_detection.stop()
        self.robot_voice.shutdown()
        self.robot_face.shutdown()
        


def main():
    """Main entry point."""
    robot = Robot()
    robot.run_loop()
 

if __name__ == "__main__":
    sys.exit(main())
