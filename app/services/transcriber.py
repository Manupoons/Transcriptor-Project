import whisper
from pathlib import Path
from typing import cast

model = whisper.load_model("base")


def transcribe_audio(audio_path: Path) -> str:
	result = model.transcribe(str(audio_path))
	return cast(str, result["text"])

