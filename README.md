# 🌌 Gallactus.ai

Your Cosmic AI Companion — a Streamlit chat app powered by [Groq](https://groq.com)
(Llama 3.3 / Llama 4 Scout), with support for text, image, voice, and multi-chat history.

## Features

- 💬 Chat interface with conversation history (multiple saved chats)
- 🖼 Image upload + vision Q&A (Llama 4 Scout)
- 🎤 Voice input via microphone (speech-to-text)
- 🎥🎵 Video/audio preview in the sidebar
- 🌌 Custom cosmic-themed dark UI

## Project Structure

```
gallactus-ai/
├── app.py              # Main Streamlit app
├── requirements.txt    # Python dependencies
├── packages.txt         # System-level dependencies (for Streamlit Cloud)
├── .env.example         # Template for your local API key
├── .gitignore
└── README.md
```

## Setup (Local)

1. **Clone the repo and enter the folder**
   ```bash
   git clone <your-repo-url>
   cd gallactus-ai
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   > Voice input needs `PyAudio`, which depends on the system library `portaudio`.
   > - macOS: `brew install portaudio`
   > - Linux: `sudo apt-get install portaudio19-dev`
   > - Windows: usually installs fine via pip

4. **Add your Groq API key**
   Copy `.env.example` to `.env` and fill in your key:
   ```bash
   cp .env.example .env
   ```
   ```
   GROQ_API_KEY=your_actual_key_here
   ```
   Get a free key at [console.groq.com](https://console.groq.com).

5. **Run the app**
   ```bash
   streamlit run app.py
   ```

## Deploy on Streamlit Community Cloud

1. Push this folder to a GitHub repo.
2. Go to [share.streamlit.io](https://share.streamlit.io) → **New app** → select your repo and `app.py`.
3. **Do not** rely on `.env` in the cloud — instead go to
   **App → Settings → Secrets** and add:
   ```
   GROQ_API_KEY = "your_actual_key_here"
   ```
4. `packages.txt` is already included, so Streamlit Cloud will install `portaudio19-dev`
   automatically for the voice feature.
5. Click **Deploy** (or **Reboot app** if redeploying).

## Troubleshooting

| Symptom | Likely Cause | Fix |
|---|---|---|
| App crashes immediately on load | Missing `GROQ_API_KEY` | Add it to Secrets (cloud) or `.env` (local) |
| Build fails / dependency error | Stray/unrelated packages in `requirements.txt` | Use the trimmed `requirements.txt` in this repo |
| Mic recording errors or app crashes on voice input | Missing `portaudio` system lib | Ensure `packages.txt` is present (cloud) or install portaudio locally |
| "Could not recognize speech" | No internet, unclear audio, or Google Speech API hiccup | Retry; check mic permissions |

## Tech Stack

- [Streamlit](https://streamlit.io) — UI framework
- [Groq](https://groq.com) — LLM inference (Llama 3.3 70B, Llama 4 Scout)
- [SpeechRecognition](https://pypi.org/project/SpeechRecognition/) + [streamlit-mic-recorder](https://pypi.org/project/streamlit-mic-recorder/) — voice input

## License

Add your preferred license here (e.g. MIT).
