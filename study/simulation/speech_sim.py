#!/usr/bin/env python3
"""
The participant's voice, as the robot's microphone would hear it.

What the participant says (text) is spoken by a Piper TTS voice chosen for that
participant, passed through a simple model of the room and the laptop microphone
(distance reverberation, low-pass, background noise at a set SNR), resampled to the
robot's 16 kHz, and transcribed by the robot's OWN speech-recognition code:
speech_handler.SpeechDetector._transcribe (Faster-Whisper tiny.en, int8, beam 1,
Silero VAD, the same hallucination filter), plus the same "< 0.4 s is ignored" rule.

So recognition errors in the simulation are real errors of the robot's ASR on
synthetic speech. They are a lower bound: synthetic voices are clearer than people,
and non-native accents are only approximated (see VOICES below).
"""
import os
import sys
import time

import numpy as np
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
ROBOT_DIR = os.path.abspath(os.path.join(HERE, "..", "..", "advanced_topics_HRI_assignment"))
VOICE_DIR = os.path.join(HERE, "voices")
SR = 16000

_voices = {}
_detector = None


ROBOT_VOICE = os.path.join(ROBOT_DIR, "en_US-amy-medium.onnx")  # the robot's own TTS voice


def _load_voice(name):
    from piper.voice import PiperVoice
    if name not in _voices:
        path = name if os.path.isabs(name) else os.path.join(VOICE_DIR, f"{name}.onnx")
        _voices[name] = PiperVoice.load(path)
    return _voices[name]


def robot_speech_seconds(text):
    """How long the robot's voice (Piper amy, default settings as in voice_handler.py)
    takes to say this."""
    from piper import SynthesisConfig
    v = _load_voice(ROBOT_VOICE)
    n = sum(len(c.audio_float_array) for c in v.synthesize(text, syn_config=SynthesisConfig()))
    return n / v.config.sample_rate


def _load_asr():
    """The robot's SpeechDetector, with its Whisper model loaded (no microphone opened)."""
    global _detector
    if _detector is None:
        if ROBOT_DIR not in sys.path:
            sys.path.insert(0, ROBOT_DIR)
        import importlib
        sh = sys.modules.get("speech_handler")
        if sh is None or not hasattr(sh, "SpeechDetector") or sh.SpeechDetector is object:
            sys.modules.pop("speech_handler", None)
            sh = importlib.import_module("speech_handler")
        det = sh.SpeechDetector(model_size="tiny.en")
        if not det._load_whisper_model():
            raise RuntimeError("could not load Faster-Whisper tiny.en")
        _detector = det
    return _detector


def synthesize(text, voice, length_scale=1.0):
    from piper import SynthesisConfig
    v = _load_voice(voice)
    cfg = SynthesisConfig(length_scale=length_scale, noise_scale=0.75, noise_w_scale=0.9)
    chunks = [c.audio_float_array for c in v.synthesize(text, syn_config=cfg)]
    audio = np.concatenate(chunks) if chunks else np.zeros(0, np.float32)
    sr = v.config.sample_rate
    if sr != SR:
        g = np.gcd(sr, SR)
        audio = signal.resample_poly(audio, SR // g, sr // g)
    return audio.astype(np.float32)


def room(audio, snr_db=22.0, rt60=0.35, seed=0):
    """Speaker ~70 cm from a laptop mic in a quiet room: reverb, mic roll-off, noise."""
    rng = np.random.default_rng(seed)
    n = int(rt60 * SR)
    t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-6.9 * t / rt60) * 0.25
    ir[0] = 1.0
    wet = signal.fftconvolve(audio, ir)[: len(audio) + n]
    b, a = signal.butter(4, [120 / (SR / 2), 7000 / (SR / 2)], btype="band")
    wet = signal.lfilter(b, a, wet)
    pad = np.zeros(int(0.4 * SR))
    wet = np.concatenate([pad, wet, pad])
    # Pinkish background noise (ventilation, laptop fan) at the requested SNR.
    white = rng.standard_normal(len(wet))
    pink = signal.lfilter([0.049922035, -0.095993537, 0.050612699, -0.004408786],
                          [1, -2.494956002, 2.017265875, -0.522189400], white)
    sp = np.mean(wet[len(pad):-len(pad)] ** 2) + 1e-12
    pink *= np.sqrt(sp / (10 ** (snr_db / 10)) / (np.mean(pink ** 2) + 1e-12))
    out = wet + pink
    out = out / (np.max(np.abs(out)) + 1e-9) * 0.5
    return out.astype(np.float32)


def hear(text, voice, length_scale=1.0, snr_db=22.0, seed=0):
    """Return (transcript, asr_seconds, speech_seconds) for one utterance."""
    speech = synthesize(text, voice, length_scale)
    audio = room(speech, snr_db=snr_db, seed=seed)
    det = _load_asr()
    if len(audio) < int(0.4 * SR):  # same rule as SpeechDetector.stop_recording
        return "", 0.0, len(speech) / SR
    t0 = time.monotonic()
    out = det._transcribe(audio)
    return out, time.monotonic() - t0, len(speech) / SR


if __name__ == "__main__":
    import contextlib
    import io
    tests = ["Hi! Do you have a pumpkin spice latte?",
             "Hello, do you have matcha latte? I love matcha.",
             "Okay then, a large cappuccino with whole milk and an extra shot, please.",
             "Medium latte with oat milk and vanilla syrup.",
             "Um, sorry, I want... medium latte, please. Oat milk."]
    voices = sys.argv[1:] or ["en_US-ryan-medium"]
    for v in voices:
        for i, t in enumerate(tests):
            with contextlib.redirect_stdout(io.StringIO()):
                out, dt, dur = hear(t, v, seed=i)
            print(f"{v:36s} {dt:4.2f}s | {t}\n{'':36s}  -> {out}")
