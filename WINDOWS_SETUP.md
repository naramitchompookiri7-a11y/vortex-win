# VORTEX — Windows First-Run Checklist

Follow these steps in order. This will take ~15 minutes total.

## ✅ Step 1: Install Python (if not already done)

1. Go to https://www.python.org/downloads/
2. Download **Python 3.10** or **3.11** (64-bit)
3. Run the installer
4. **IMPORTANT:** Check the box "Add Python to PATH"
5. Click "Install Now"
6. Wait for installation to complete
7. Open Command Prompt and verify:

```cmd
python --version
pip --version
```

Both should show version numbers. If not, restart Command Prompt or your PC.

---

## ✅ Step 2: Clone or Download Vortex

**Option A — Git (if you have it):**
```cmd
git clone https://github.com/yourusername/vortex-win
cd vortex-win
```

**Option B — Download ZIP:**
1. Go to the GitHub repo
2. Click "Code" → "Download ZIP"
3. Extract to `C:\Users\YourName\vortex-win` (or anywhere)
4. Open Command Prompt, `cd` to that folder:

```cmd
cd C:\Users\YourName\vortex-win
```

---

## ✅ Step 3: Install Python Dependencies

```cmd
pip install -r requirements.txt
```

**This takes 2–3 minutes.** You'll see lots of text scrolling. It's normal.

**If `webrtcvad-wheels` fails:**
```cmd
pip install webrtcvad-wheels --no-cache-dir --force-reinstall
```

---

## ✅ Step 4: Install FFmpeg

This is needed for Whisper (speech-to-text).

**Option A — Windows Package Manager (easiest, Windows 10/11):**
```cmd
winget install ffmpeg
```

Then restart Command Prompt and verify:
```cmd
ffmpeg -version
```

**Option B — Manual:**
1. Download from https://ffmpeg.org/download.html
   - Click "Windows builds by BtbN"
   - Download the latest "full" version (e.g., `ffmpeg-master-latest-win64-gpl.zip`)
2. Extract to `C:\ffmpeg\`
3. Open Windows Settings → Environment variables
   - Click "New" under System variables
   - Variable name: `PATH`
   - Value: `C:\ffmpeg\bin`
4. Click OK, restart Command Prompt
5. Verify: `ffmpeg -version`

---

## ✅ Step 5: Install Ollama (for the LLM)

1. Download from https://ollama.com/download
2. Run the installer
3. Let it install (it will restart your PC or ask for permissions)
4. **Restart Command Prompt**
5. Download the Llama 3.2 model:

```cmd
ollama pull llama3.2
```

This downloads ~5 GB. Takes 2–10 minutes depending on your internet.

**You'll see:**
```
pulling manifest
pulling 5f3c7f5...
...
[==================================================] 100%
```

When done, you're set! The model is cached locally.

---

## ✅ Step 6: Test Everything Before Running Vortex

In Command Prompt:

```cmd
# Test Python
python --version

# Test pip packages
python -c "import customtkinter; print('customtkinter OK')"
python -c "import cv2; print('opencv OK')"
python -c "import mediapipe; print('mediapipe OK')"

# Test FFmpeg
ffmpeg -version

# Test Ollama
ollama list
```

All should show "OK" or version numbers. If any fail, scroll back and fix that step.

---

## ✅ Step 7: Launch Vortex!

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
...
[VORTEX] All systems online. Ready to work with you, sir.
```

A window opens. **That's Vortex!**

---

## 🎤 First Voice Test

With the Vortex window open:

1. **Speak clearly:** "Vortex, are you there?"
2. Vortex will respond: "Online and operational, sir. What do you need?"
3. Try: "Vortex, what time is it?"

If nothing happens:
- Check the "VOICE STATUS" in the right sidebar
- Make sure your mic is plugged in
- Check Windows Sound settings (Settings → Sound → Volume)
- Open Task Manager and close any other audio apps (Zoom, Discord, etc.)

---

## ✋ First Hand Gesture Test (Optional)

1. Click **"⚡ Vision Core"** button in left sidebar
2. Your webcam opens in a new window
3. Hold up an open hand (fingers spread)
4. Your hand should have a cyan skeleton drawn on it
5. Move your hand around — your cursor should follow your index finger
6. Press **Q** to close the camera window

If camera doesn't open:
- Another app is using your webcam (close Discord, Zoom, etc.)
- Windows will ask for camera permission — click Allow
- Check if your webcam works in Windows Camera app

---

## 🎙️ Cool Commands to Try

```
"Vortex, open Chrome"
"Vortex, search machine learning"
"Vortex, what's the weather?"
"Vortex, tell me a joke"
"Vortex, open task manager"
"Vortex, sleep"                    [PC goes to sleep]
"Vortex, are you there?"           [Wake it from sleep]
```

---

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'X'"
```cmd
pip install customtkinter numpy opencv-python mediapipe sounddevice webrtcvad-wheels
```

### "Ollama not running"
- Start Ollama from Windows Start menu, or:
```cmd
ollama serve
```
- Leave it running in a separate Command Prompt window
- Vortex will work with or without it (falls back to rule-based brain)

### "FFmpeg not found"
```cmd
pip install ffmpeg-python
# AND verify Windows PATH has C:\ffmpeg\bin
```

### "Whisper slow on first run"
Normal! First run downloads the model (~1.4 GB). After that, instant.

### Microphone or camera issues
- Settings → Privacy & Security → Microphone / Camera
- Make sure the toggle is ON
- Make sure Vortex is listed as allowed

---

## 📍 Where Vortex Saves Your Data

```
C:\Users\YourName\AppData\Roaming\Vortex\
  ├── memory.json              (all conversations)
  └── session.log              (timestamp activity log)
```

This is your persistent memory. Check it out!

---

## 🎯 You're Done!

Vortex is now running. Say "Vortex, are you there?" and start giving commands.

**Enjoy, sir. You now have a fully-functional AI system controller with voice and hand gesture control, running completely offline on your Windows PC.**

If something breaks, check the tips in README.md or the command log in the Vortex window.

---

*"I'm here when you need me."*
