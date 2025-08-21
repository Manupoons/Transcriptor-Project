from fastapi import FastAPI, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path
import shutil

from fastapi import Request
from app.services.audio_extractor import extract_audio
from app.services.transcriber import transcribe_audio

app = FastAPI()

UPLOAD_DIR = Path("app/uploads")
TRANSCRIPT_DIR = Path("app/transcripts")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
TRANSCRIPT_DIR.mkdir(parents=True, exist_ok=True)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

templates = Jinja2Templates(directory="app/templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
	return templates.TemplateResponse("index.html", {"request": request})

@app.post("/upload")
async def upload_video(file: UploadFile = File(...)):
	filename = file.filename or "uploaded_video"
	video_path = UPLOAD_DIR / filename

	with open(video_path, "wb") as buffer:
		shutil.copyfileobj(file.file, buffer)

	audio_path = TRANSCRIPT_DIR / f"{video_path.stem}.wav"
	extract_audio(video_path, audio_path)
	transcript = transcribe_audio(audio_path)

	transcript_path = TRANSCRIPT_DIR / f"{video_path.stem}.txt"
	with open(transcript_path, "w", encoding="utf-8") as f:
		f.write(transcript)

	return {
		"message": "Transcription complete",
		"transcript_file": str(transcript_path)
	}
