# Transcriptor-Project

Small web app that turns a video into a text transcript. Upload a video, the audio is extracted and transcribed locally with [OpenAI Whisper](https://github.com/openai/whisper) — no external API or API key needed, so the content never leaves your machine.

## How it works

1. The browser uploads a video to `POST /upload` (FastAPI).
2. `moviepy` extracts the audio track to a `.wav` file.
3. Whisper (`base` model) transcribes the audio.
4. The transcript is saved as a `.txt` file in `app/transcripts/`.

```
app/
├── main.py                     # FastAPI app and routes
├── services/
│   ├── audio_extractor.py      # video -> wav (moviepy)
│   └── transcriber.py          # wav -> text (Whisper)
├── templates/index.html        # upload page
└── static/style.css
```

## Stack

Python · FastAPI · Uvicorn · MoviePy · OpenAI Whisper · HTML/CSS/JS

## Run it

Requires Python 3.9+ and [ffmpeg](https://ffmpeg.org/) installed on your system (Whisper needs it).

```bash
git clone https://github.com/Manupoons/Transcriptor-Project.git
cd Transcriptor-Project
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000, choose a video and click **Upload & Transcribe**. The first run downloads the Whisper model.

## Known limitations

- Uses the small `base` Whisper model: fast, but accuracy drops with noise, accents or technical vocabulary. A larger model can be set in `app/services/transcriber.py`.
- The transcript is only written to disk (`app/transcripts/`); the link shown in the page is not served yet, and there is no in-page download.
- Processing is synchronous, so long videos block the request.

## Ideas for next steps

- Serve/download the transcript from the UI and show it inline.
- Run transcription in a background task with progress feedback.
- Language selection and timestamped output (subtitles / `.srt`).
