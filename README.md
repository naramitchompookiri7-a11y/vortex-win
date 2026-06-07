# ◈ VORTEX — Windows AI System Controller

> *"Online and operational, sir."*

A fully-functional AI desktop companion with **voice commands** and **hand gesture control** — everything works offline on your Windows PC. No cloud APIs, no API keys, completely local.

---

## 🚀 Quick Start (5 minutes)

### Prerequisites
- **Windows 10/11** (64-bit)
- **Python 3.10+** ([python.org](https://www.python.org/downloads/))
- **Microphone** (for voice)
- **Webcam** (optional, for hand gestures)

### 1. Install Python + Dependencies

```cmd
# Open Command Prompt or PowerShell as Administrator

# Clone or download this project
git clone https://github.com/yourusername/vortex-win
cd vortex-win

# Install Python packages
pip install -r requirements.txt
```

**If pip install fails on `webrtcvad-wheels`:**
```cmd
pip install webrtcvad-wheels --no-cache-dir
```

### 2. Install Ollama (for LLM)

Download from **https://ollama.com/download** → run the installer → restart Command Prompt.

Then:
```cmd
ollama pull llama3.2
```

This downloads the Llama 3.2 model (~5 GB). First time takes 2–5 min.

### 3. Install FFmpeg (for Whisper)

**Option A — Windows Package Manager (easiest):**
```cmd
winget install ffmpeg
```

**Option B — Manual:**
1. Download from https://ffmpeg.org/download.html
2. Extract to `C:\ffmpeg\`
3. Add `C:\ffmpeg\bin` to your Windows PATH environment variable

Verify:
```cmd
ffmpeg -version
```

### 4. Launch Vortex

```cmd
python main.py
```

You should see:
```
╔════════════════════════════════════════════════╗
║         VORTEX SYSTEM CONTROLLER v2.0         ║
║      For Windows | Voice + Gesture Control    ║
╚════════════════════════════════════════════════╝

[BOOT] Checking dependencies...
[BOOT] Dependencies OK. Initializing Vortex...
[BOOT] Loading persistent memory...
[BOOT] Initializing system controller...
[BOOT] Preparing vision core...
[BOOT] Starting voice engine...
[BOOT] Launching mission control dashboard...

[VORTEX] All systems online. Ready to work with you, sir.
```

The Vortex dashboard opens. **You're ready to go!**

---

## 🎙️ Voice Commands

**Say "Vortex" first, then your command:**

### Wake Words + Commands
```
"Vortex, are you there?"          — Status check
"Vortex, open Chrome"            — Launch app
"Vortex, search machine learning" — Google search
"Vortex, shut down"              — Schedule shutdown
"Vortex, what time is it?"       — Time readout
"Vortex, save note buy milk"     — Save note
"Vortex, show my notes"          — Recall notes
```

### Just talk (after wake word)
```
"Vortex, what's the weather?"
"Vortex, tell me a joke"
"Vortex, open task manager"
"Vortex, navigate to reddit.com"
```

**Tips:**
- Speak clearly and at normal volume
- The mic will **stop listening while Vortex speaks** (to avoid feedback)
- If Vortex doesn't respond, check the command log in the dashboard

---

## ✋ Hand Gesture Control

Click **"⚡ Vision Core"** button in the dashboard to activate:

| Gesture | What Happens |
|---------|-------------|
| **Open hand** (fingers spread) | Cyan skeleton appears, your index finger moves the cursor |
| **Fist** (closed hand) | Orange skeleton, grabs and drags the Vortex window or other windows |
| **Horizontal swipe** | Minimizes the active window |

**Press Q in the camera window to close Vision Core.**

---

## 🧠 Persistent Memory

Everything you say to Vortex is saved forever:

```
C:\Users\YourName\AppData\Roaming\Vortex\
  ├── memory.json     — conversation history, notes, stats
  └── session.log     — timestamped activity log
```

Vortex remembers across reboots. The more you use it, the more context it has about you.

---

## 🖥️ Dashboard Guide

| Zone | What It Shows |
|------|--------------|
| **Left sidebar** | Pulsing core, CPU/RAM meters, quick-action buttons |
| **Center** | Real-time chat log (cyan = Vortex, orange = you) |
| **Right sidebar** | System stats, memory records, voice/vision status |

**Type commands** in the text box at the bottom and press **Enter** or click **SEND**.

---

## 🔧 System Commands (voice or text)

| Command | Effect |
|---------|--------|
| `shutdown` | Shutdown in 5 seconds |
| `restart` | Restart in 5 seconds |
| `sleep` | Sleep mode (wake with clap or voice) |
| `cancel shutdown` | Abort pending shutdown |
| `open [app]` | Launch app (notepad, chrome, discord, etc.) |
| `search [query]` | Google search in default browser |
| `go to [url]` | Navigate to website |
| `news` | Google News |
| `weather` | Weather.com |
| `youtube [query]` | YouTube search |

---

## 🎯 Quick-Action Buttons

In the left sidebar:
- **⚡ Vision Core** — Activate hand tracking
- **🌐 Web Search** — Opens search dialog
- **📋 News** — Opens Google News
- **💤 Sleep PC** — Puts PC to sleep

---

## 👂 Troubleshooting

### "Microphone not detected"
- Check if your mic is plugged in and enabled in Windows Settings
- Test in Windows Sound settings (Settings → Sound → Input)
- Vortex will start anyway but won't listen for voice

### "Whisper not found" (STT disabled)
- Run: `pip install openai-whisper`
- Also verify FFmpeg is installed: `ffmpeg -version`

### "Ollama not running" (LLM disabled)
- Start Ollama from Windows Start menu
- Or open Command Prompt and run: `ollama serve`
- Vortex falls back to rule-based brain if Ollama is unavailable

### "Vision Core won't open" (camera error)
- Check if your webcam is in use by another app (Zoom, Discord, etc.)
- Close that app first
- Windows may ask for camera permission — click Allow

### Mic keeps listening while Vortex is speaking (feedback loop)
- The system is designed to mute the mic during TTS
- If this isn't working, close other audio apps (Discord, Spotify)
- Adjust mic input level in Windows Sound settings

### Commands aren't recognized
- **Say "Vortex" first** — it needs the wake word
- Speak slowly and clearly
- Check the Command Log in the dashboard to see what was transcribed
- If transcription is wrong, Vortex will still try to understand it

---

## 🛠️ Customization

Edit these files to change behavior:

| What | Where |
|------|-------|
| Wake words | `core/voice.py` — `WAKE_WORDS` list |
| Personality prompt | `core/voice.py` — `SYSTEM_PROMPT` |
| Voice speed | `core/voice.py` — `pyttsx3` rate property |
| App shortcuts | `core/system_ctrl.py` — `APP_MAP` dict |
| UI colors | `ui/window.py` — color constants at top |
| LLM temperature | `core/voice.py` — `options={"temperature": ...}` |

---

## 📊 Architecture

```
main.py (entry point)
│
├─ core/memory.py          ← Persistent storage (AppData/Roaming/Vortex)
├─ core/voice.py           ← VAD → Whisper → Ollama → TTS pipeline
├─ core/vision.py          ← MediaPipe + OpenCV hand tracking
├─ core/system_ctrl.py     ← Windows OS integration
├─ core/brain.py           ← Command router & personality
│
├─ ui/window.py            ← CustomTkinter dashboard (GUI)
│
└─ resources/
   └─ (future: icons, sounds, etc.)
```

**Voice Pipeline:**
```
Microphone
  ↓ [webrtcvad — silence detection]
  ↓ [openai-whisper — speech-to-text]
  ↓ [ollama llama3.2 — language model response]
  ↓ [pyttsx3 SAPI5 — text-to-speech]
  ↓
Speaker
```

All stages are **fully offline** and **local**.

---

## 🎓 Windows Defender / Antivirus Notes

The first time you run Vortex, Windows Defender might flag it. This is normal for unsigned Python executables.

**To allow Vortex:**
1. Windows will show a notification
2. Click "More info" → "Run anyway"

Or whitelist the folder:
- Settings → Virus & threat protection → Manage settings → Exclusions → Add exclusions
- Add your `vortex-win` folder

---

## 📝 Example Session

```
YOU:    "Vortex, are you there?"
VORTEX: "Online and operational, sir. What do you need?"

YOU:    "Open Chrome and search for the weather in New York"
VORTEX: "Opening Chrome and searching for the weather in New York."
        [Chrome opens, Google search results for "weather new york" appear]

YOU:    "What time is it?"
VORTEX: "It's 03:45 PM, sir."

YOU:    "Shut down in 2 minutes"
VORTEX: "System will shut down in 120 seconds, sir."
        [A countdown starts on your taskbar]

YOU:    "Cancel that"
VORTEX: "Shutdown cancelled, sir."

YOU:    [clap twice]
VORTEX: [Dashboard pops to foreground]
        "⚡ Wake trigger received."
```

---

## 🚀 Advanced Features

### Hand Gesture Drag
With Vision Core active:
1. Hold up an open hand (fingers spread) — cursor moves
2. Make a fist — window locks to your hand
3. Move your hand — window follows
4. Open hand — release

### Save Notes
```
YOU:    "Vortex, save note remember to call mom tomorrow"
VORTEX: "Noted and stored permanently: 'remember to call mom tomorrow'"
        [Saved in memory.json forever]

YOU:    "Vortex, show my notes"
VORTEX: "Your saved notes:
         • buy groceries
         • remember to call mom tomorrow
         • fix the kitchen sink"
```

### System Stats
```
YOU:    "Vortex, stats"
VORTEX: "System stats: Sessions: 12  Commands: 43  Voice wakes: 8  Clap wakes: 5"
```

---

## 📦 Dependencies Overview

| Package | Purpose | Installed By |
|---------|---------|--------------|
| `customtkinter` | Dark GUI framework | pip |
| `numpy` | Numeric arrays (audio) | pip |
| `opencv-python` | Camera feed + hand landmarks | pip |
| `mediapipe` | Hand detection ML | pip |
| `sounddevice` | Microphone I/O | pip |
| `webrtcvad-wheels` | Voice activity detection | pip |
| `openai-whisper` | Speech-to-text (STT) | pip |
| `ollama` | Python client for llama3.2 | pip |
| `pyttsx3` | Text-to-speech (TTS) | pip |
| `psutil` | CPU/RAM monitoring | pip |
| `pyautogui` | Mouse/keyboard control | pip |
| **Ollama** | Llama 3.2 LLM server | https://ollama.com |
| **FFmpeg** | Audio encoding for Whisper | winget or manual |

---

## 💡 Tips & Tricks

1. **Cold start:** First run of Whisper + Ollama will be slow (model loading). Subsequent runs are instant.

2. **Mic auto-drain:** Vortex automatically stops listening while TTS plays to prevent self-triggering.

3. **Graceful degradation:** If Ollama isn't running, Vortex falls back to a rule-based brain that still handles most commands.

4. **Persistent memory:** Check `%APPDATA%\Vortex\memory.json` to see everything Vortex remembers about you.

5. **Always-on:** Run Vortex in the background. Clap twice to wake it instantly.

---

## 🔐 Privacy

**Vortex is 100% local and offline:**
- Your voice is never sent to the cloud
- Your memory is stored only on your PC (`AppData/Roaming/Vortex/`)
- No telemetry, no tracking, no ads
- Ollama (LLM) runs locally on your machine

---

## 📚 Further Reading

- **MediaPipe Hand Tracking:** https://google.github.io/mediapipe/solutions/hands
- **OpenAI Whisper:** https://github.com/openai/whisper
- **Ollama:** https://ollama.ai
- **CustomTkinter:** https://github.com/TomSchimansky/CustomTkinter

---

## 🤝 Credits

- **Vision inspiration:** @huwprosser's JARVIS-MLX
- **Voice pipeline:** OpenAI Whisper + Meta Llama 3
- **Hand tracking:** Google MediaPipe
- **GUI framework:** CustomTkinter

---

*Built for you, sir. Vortex is yours and only yours.*

**Ready to work?** Run `python main.py` and say "Vortex, are you there?"

