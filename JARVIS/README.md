# JARVIS — Personal AI Voice Assistant

<div align="center">

**A Windows voice assistant built with Python**

Listen • Understand • Respond • Automate

</div>

---

## 📖 Overview

JARVIS is a personal AI assistant for Windows that listens through a microphone, recognizes spoken commands, responds with text-to-speech, controls system applications and folders, and reports hardware information.

General questions are answered by a local Ollama model, while common actions are handled directly by dedicated Python modules.

---

## ✨ Features

### 🗣️ Voice and Language

- English, Hindi, and Marathi speech recognition
- Windows text-to-speech output
- Runtime language switching
- Continuous voice-command loop

### 💻 Windows Control

- Open Calculator, Chrome, and Notepad
- Open Downloads, Documents, Desktop, Pictures, Music, and Videos
- Search Google
- Take timestamped screenshots
- Lock the Windows computer

### 📊 System Information

- Current time and date
- Battery level
- CPU usage
- RAM usage
- C drive free space
- Local IP address
- Computer hostname
- Internet connectivity

### 🧠 AI and Memory

- General responses through local Ollama
- Local JSON-based name memory
- Marathi, Hindi, and English AI instructions

---

## 🧰 Tech Stack

| Area | Technology |
|---|---|
| Language | Python |
| Speech Recognition | SpeechRecognition with Google recognition |
| Text-to-Speech | pyttsx3 |
| Local AI | Ollama, Llama 3.2 |
| System Monitoring | psutil |
| Screenshots | PyAutoGUI |
| Windows Integration | subprocess and os |

---

## 📋 Requirements

- Windows
- Python 3.10 or newer
- Microphone
- Internet access for speech recognition
- Google Chrome
- [Ollama](https://ollama.com/)
- Ollama model: `llama3.2`

---

## 🚀 Installation

### 1. Open the project directory

```powershell
cd C:\JARVIS
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the environment

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
pip install SpeechRecognition pyttsx3 requests psutil pyautogui PyAudio
```

PyAudio may require Microsoft C++ Build Tools or a compatible precompiled wheel.

### 5. Download the Ollama model

```powershell
ollama pull llama3.2
```

---

## ▶️ Running JARVIS

Start Ollama:

```powershell
ollama serve
```

Start JARVIS in a separate terminal:

```powershell
python main.py
```

JARVIS will announce that it is online and begin listening.

---

## 🎙️ Voice Commands

### Applications

| Command | Action |
|---|---|
| `Open Calculator` | Launch Calculator |
| `Open Chrome` | Launch Google Chrome |
| `Open Notepad` | Launch Notepad |

### Folders

| Command | Action |
|---|---|
| `Open Downloads` | Open Downloads |
| `Open Documents` | Open Documents |
| `Open Desktop` | Open Desktop |
| `Open Pictures` | Open Pictures |
| `Open Music` | Open Music |
| `Open Videos` | Open Videos |

### System and Information

| Command | Action |
|---|---|
| `What time is it?` | Report current time |
| `What is today's date?` | Report current date |
| `What is my battery level?` | Report battery percentage |
| `What is my CPU usage?` | Report CPU usage |
| `How much RAM is being used?` | Report RAM usage |
| `What is my storage?` | Report C drive free space |
| `What is my IP address?` | Report local IP address |
| `What is my computer name?` | Report computer hostname |
| `Check internet connection` | Test connectivity |
| `Take a screenshot` | Capture the screen |
| `Lock computer` | Lock Windows |

### Search

| Command | Action |
|---|---|
| `Search for Python tutorials` | Open a Google search |

### Language

| Command | Language |
|---|---|
| `English mode` | English |
| `Hindi mode` | Hindi |
| `Marathi mode` | Marathi |
| `Which language` | Report the active language |

### Memory

| Command | Action |
|---|---|
| `Remember that my name is Sam` | Store a name |
| `What is my name?` | Recall the stored name |

### Exit

Use `Stop`, `Exit`, `Quit`, or `Goodbye` to close JARVIS.

---

## 🌐 Language Support

| Language | Speech Recognition | Text-to-Speech |
|---|---|---|
| English | `en-IN` | Windows English voice |
| Hindi | `hi-IN` | Windows Hindi voice |
| Marathi | `mr-IN` | Windows Marathi voice |

JARVIS uses the best matching installed Windows voice. If no matching voice is available, it uses the default Windows voice.

---

## 📁 Project Structure

```text
JARVIS/
├── main.py
├── brain/
│   ├── ollama_brain.py
│   └── ai_brain.py
├── commands/
│   ├── applications.py
│   ├── browser.py
│   ├── command_interpreter.py
│   ├── file_control.py
│   ├── network_info.py
│   ├── screen_control.py
│   ├── system.py
│   ├── system_control.py
│   └── system_info.py
├── memory/
│   ├── memory.py
│   ├── memory_data.json
│   └── voice_memory.py
└── voice/
    ├── listen.py
    ├── speak.py
    ├── tts.py
    └── wake_word.py
```

---

## 🔄 How It Works

```text
Microphone
    │
    ▼
Speech Recognition
    │
    ▼
Command Interpreter
    │
    ├── Known command ──► System action
    │
    └── Unknown command ─► Local Ollama model
                              │
                              ▼
                         Text response
                              │
                              ▼
                         Text-to-Speech
```

---

## 📸 Screenshots

Screenshots are saved automatically under:

```text
%USERPROFILE%\Pictures\JARVIS
```

File names use the format:

```text
screenshot_YYYYMMDD_HHMMSS.png
```

---

## 🧠 Memory Storage

Memory is stored locally in JSON format:

```text
memory/memory_data.json
```

No external database or cloud account is required for name memory.

---

## 🔧 Troubleshooting

### Ollama is unavailable

Start the Ollama server and verify the installed model:

```powershell
ollama serve
ollama list
ollama pull llama3.2
```

The local Ollama API must be available at `http://localhost:11434`.

### Speech recognition is unavailable

1. Enable the microphone in Windows.
2. Select the microphone as the default input device.
3. Check internet connectivity.
4. Increase the microphone volume.
5. Reduce background noise.

### PyAudio installation fails

Try a package manager installation:

```powershell
pip install pipwin
pipwin install pyaudio
```

Microsoft C++ Build Tools may also be required.

---

## ⚠️ Current Limitations

- Google speech recognition requires internet access.
- Ollama must be running for general AI responses.
- Storage reporting assumes the C drive.
- Chrome must be installed for Chrome commands.
- Voice quality depends on the voices installed in Windows.
- Reminder modules imported by `main.py` are not currently present in the project directory.
- Memory recall is implemented in modules but is not fully integrated into the main command loop.

---

## ⚡ Disclaimer

JARVIS can open applications, control folders, lock Windows, and change system state. Review commands carefully before running the assistant.