# AI Meeting Assistant

AI Meeting Assistant transcribes YouTube videos or local audio/video files and turns meetings into transcripts, summaries, action items, decisions, open questions, and an interactive RAG-powered chat.

## Features

- YouTube URL and local file support
- English transcription with local OpenAI Whisper
- Hinglish transcription with the Sarvam API
- AI-generated meeting title and summary
- Action item, decision, and open-question extraction
- RAG chat grounded in the meeting transcript
- Streamlit web interface and interactive CLI

## Tech Stack

- Python
- Streamlit
- OpenAI Whisper
- Mistral AI and LangChain
- ChromaDB
- Hugging Face Sentence Transformers
- yt-dlp and PyDub
- FFmpeg
- Sarvam Speech-to-Text API

## Project Structure

```text
AI-Meeting-Assistant/
├── app.py
├── main.py
├── test.py
├── Requirements.txt
├── core/
│   ├── extractor.py
│   ├── rag_engine.py
│   ├── summarizer.py
│   ├── transcriber.py
│   └── vector_store.py
└── utils/
    └── audio_processor.py
```

## Prerequisites

- Python 3.10 or newer
- FFmpeg available on `PATH`
- A Mistral API key
- A Sarvam API key for Hinglish transcription

## Installation

```bash
git clone https://github.com/prakhar-patel/AI-Meeting-Assistant.git
cd AI-Meeting-Assistant
python -m venv .venv
```

Activate the virtual environment:

```bash
# Linux/macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r Requirements.txt
```

## Environment Variables

Create `.env` in the project root:

```env
MISTRAL_API_KEY=your_mistral_api_key
SARVAM_API_KEY=your_sarvam_api_key
WHISPER_MODEL=small
SARVAM_STT_MODEL=saaras:v2.5
```

| Variable | Required | Default |
|---|---|---|
| `MISTRAL_API_KEY` | Yes | — |
| `SARVAM_API_KEY` | For Hinglish | — |
| `WHISPER_MODEL` | No | `small` |
| `SARVAM_STT_MODEL` | No | `saaras:v2.5` |

## Run the Web App

```bash
streamlit run app.py
```

## Run the CLI

```bash
python main.py
```

## Processing Pipeline

1. Download YouTube audio or convert a local media file to WAV.
2. Convert audio to mono 16 kHz and split it into chunks.
3. Transcribe with Whisper or Sarvam.
4. Generate a title and summary with Mistral.
5. Extract action items, decisions, and open questions.
6. Build a ChromaDB vector store and answer transcript questions with RAG.

## License

No license is currently specified.
