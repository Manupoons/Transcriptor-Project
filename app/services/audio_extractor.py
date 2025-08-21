from moviepy.video.io.VideoFileClip import VideoFileClip
from pathlib import Path

def extract_audio(video_path: Path, audio_path: Path):
	from moviepy.video.io.VideoFileClip import VideoFileClip
	with VideoFileClip(str(video_path)) as video:
		if video.audio is None:
			raise ValueError("No audio stream found in video.")
		video.audio.write_audiofile(str(audio_path))
