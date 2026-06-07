"""
main.py — Vortex Entry Point

Boots all subsystems:
  1. Memory (persistent)
  2. Voice engine (VAD → Whisper → Ollama → TTS)
  3. Vision (MediaPipe hand tracking)
  4. System controller (OS integration)
  5. GUI (CustomTkinter dashboard)

Run: python main.py
"""

import sys
import os

print("""
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║   ██╗   ██╗ ██████╗ ██████╗ ████████╗███████╗██╗  ██╗       ║
║   ██║   ██║██╔═══██╗██╔══██╗╚══██╔══╝██╔════╝╚██╗██╔╝       ║
║   ██║   ██║██║   ██║██████╔╝   ██║   █████╗   ╚███╔╝        ║
║   ╚██╗ ██╔╝██║   ██║██╔══██╗   ██║   ██╔══╝   ██╔██╗        ║
║    ╚████╔╝ ╚██████╔╝██║  ██║   ██║   ███████╗██╔╝ ██╗       ║
║     ╚═══╝   ╚═════╝ ╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝       ║
║                                                               ║
║              Advanced AI System Controller v2.0              ║
║           For Windows | Voice + Gesture Control              ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
""")

# Check dependencies
print("[BOOT] Checking dependencies...")
missing = []
for pkg, name in [
    ("customtkinter", "customtkinter"),
    ("numpy", "numpy"),
    ("cv2", "opencv-python"),
    ("mediapipe", "mediapipe"),
    ("sounddevice", "sounddevice"),
    ("webrtcvad", "webrtcvad-wheels"),
]:
    try:
        __import__(pkg)
    except ImportError:
        missing.append(name)

if missing:
    print(f"\n[ERROR] Missing packages: {', '.join(missing)}")
    print(f"\nRun: pip install -r requirements.txt\n")
    sys.exit(1)

# Optional but recommended
optional_warnings = []
try:
    import whisper
except ImportError:
    optional_warnings.append("openai-whisper (speech-to-text)")

try:
    import ollama
except ImportError:
    optional_warnings.append("ollama (language model)")

if optional_warnings:
    print(f"\n[WARN] Optional but recommended: {', '.join(optional_warnings)}")
    print("       See README.md for setup instructions.\n")

print("[BOOT] Dependencies OK. Initializing Vortex...\n")

# ─────────────────────────────────────────────────────────────────────────────
# Boot sequence
# ─────────────────────────────────────────────────────────────────────────────

from core.memory import VortexMemory
from core.voice import VoiceEngine
from core.system_ctrl import SystemController
from core.vision import VisionCore
from ui.window import VortexWindow


def main():
    # 1. Memory
    print("[BOOT] Loading persistent memory...")
    memory = VortexMemory()

    # 2. System controller
    print("[BOOT] Initializing system controller...")
    sysctl = SystemController()

    # 3. Vision
    print("[BOOT] Preparing vision core...")
    vision = VisionCore()

    # 4. Voice engine (starts background threads for VAD, transcription, LLM, TTS)
    print("[BOOT] Starting voice engine...")
    voice = VoiceEngine(memory)

    # 5. GUI window (blocks until closed)
    print("[BOOT] Launching mission control dashboard...\n")
    app = VortexWindow(memory=memory, voice=voice, sysctl=sysctl, vision=vision)

    # Wire callbacks
    voice.on_command = app.handle_voice_command

    # Start listening (background threads)
    voice.start_listening()

    print("[VORTEX] All systems online. Ready to work with you, sir.\n")

    # Run GUI (blocking)
    app.run()

    # Cleanup on exit
    print("\n[SHUTDOWN] Powering down Vortex...")
    voice.stop_listening()
    memory.save()
    print("[SHUTDOWN] See you next time, sir.")


if __name__ == "__main__":
    main()
