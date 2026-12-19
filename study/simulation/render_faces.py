#!/usr/bin/env python3
"""
Render what the robot's screen shows while it speaks, for the simulated participants.

Uses the robot's own RobotFace class (robot_face_system.py) with a dummy video
driver, so the images are pixel-identical to the real window: same sprites, same
LED-grid expression overlays. For each expression we render a few frames of the
talking animation (different mouth shapes) and save them cropped to the face.

Output: study/simulation/faces/<expression>_<k>.png   (operator side only; the
participants get per-turn copies with neutral file names, see sim.py)
"""
import os
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

HERE = os.path.dirname(os.path.abspath(__file__))
ROBOT_DIR = os.path.join(HERE, "..", "..", "advanced_topics_HRI_assignment")
OUT = os.path.join(HERE, "faces")

# Talking-animation frames to render (indices into the "speaking" sequence).
SPEAKING_FRAMES = [3, 9, 15, 21]
CROP = (230, 150, 940, 700)   # x, y, w, h of the face inside the 1400x1000 window
OUT_WIDTH = 560


def main():
    sys.path.insert(0, ROBOT_DIR)
    cwd = os.getcwd()
    os.chdir(ROBOT_DIR)  # RobotFace loads sprites_eyes/ and sprites_mouth/ relative to cwd
    try:
        import pygame
        from robot_face_system import RobotFace, RobotExpression
        face = RobotFace()
    finally:
        os.chdir(cwd)
    os.makedirs(OUT, exist_ok=True)
    speaking = face.animations["speaking"]
    # Between replies the face idles (neutral in BOTH conditions: main.py resets the
    # expression when a reply ends). idle_0 = eyes open, idle_1 = mid-blink.
    for k, (anim, frame) in enumerate([("idle", 0), ("blink", 3)]):
        face.current_animation = face.animations[anim]
        face.animation_frame = frame
        face.current_expression = RobotExpression.NEUTRAL
        face.draw()
        sub = face.screen.subsurface(pygame.Rect(*CROP)).copy()
        h = round(CROP[3] * OUT_WIDTH / CROP[2])
        pygame.image.save(pygame.transform.smoothscale(sub, (OUT_WIDTH, h)),
                          os.path.join(OUT, f"idle_{k}.png"))
        print("wrote", f"faces/idle_{k}.png")
    for expr in RobotExpression:
        for k, frame in enumerate(SPEAKING_FRAMES):
            face.current_animation = speaking
            face.animation_frame = frame
            face.current_expression = expr
            face.draw()
            sub = face.screen.subsurface(pygame.Rect(*CROP)).copy()
            h = round(CROP[3] * OUT_WIDTH / CROP[2])
            sub = pygame.transform.smoothscale(sub, (OUT_WIDTH, h))
            path = os.path.join(OUT, f"{expr.name.lower()}_{k}.png")
            pygame.image.save(sub, path)
            print("wrote", os.path.relpath(path, HERE))
    face.shutdown()


if __name__ == "__main__":
    main()
