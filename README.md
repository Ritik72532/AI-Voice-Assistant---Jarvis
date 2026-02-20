# 🚀 AI Voice Assistant – Jarvis

## 📌 Overview

Jarvis is a Python-based AI voice assistant capable of executing commands, fetching news, playing music, and answering questions using a free local Large Language Model (LLM).

---

## ✨ Features

- 🎙 Voice recognition using SpeechRecognition  
- 🗣 Text-to-speech using pyttsx3  
- 🌐 Open websites (Google, YouTube)  
- 🎵 Play music from custom library  
- 📰 Fetch latest news using NewsAPI  
- 🤖 AI responses using a local LLM (GPT-2 / Transformers)  

---

## 🛠 Tech Stack

- Python  
- SpeechRecognition  
- pyttsx3  
- HuggingFace Transformers  
- NewsAPI  
- python-dotenv  

---

### 🔎 File Description

- **main.py** → Contains the complete assistant workflow (wake word detection, command handling, AI integration).  
- **musicLibrary.py** → Dictionary-based music mapping for voice-triggered playback.  
- **requirements.txt** → Lists all necessary Python packages.  
- **.gitignore** → Prevents sensitive or unnecessary files from being pushed.  
- **.env** → Stores API keys securely (ignored from GitHub).  
