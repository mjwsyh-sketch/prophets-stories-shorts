import asyncio
import subprocess
from pathlib import Path
import edge_tts

STORY_TEXT = (
    "خلق الله سيدنا آدم عليه السلام بيديه، وأسجد له الملائكة تكريماً وتشريفاً، "
    "وأسكنه الجنة هو وزوجه، ثم علمه الأسماء كلها ليبين فضله وعلمه."
)

VOICE = "ar-SA-HamedNeural"
AUDIO_FILE = "story_voice.mp3"
VIDEO_FILE = "output_short.mp4"


async def generate_voice(text: str, output_path: str) -> None:
    communicate = edge_tts.Communicate(text=text, voice=VOICE)
    await communicate.save(output_path)


def create_video(audio_path: str, output_path: str) -> None:
    cmd = [
        "ffmpeg",
        "-y",
        "-f", "lavfi",
        "-i", "color=c=0x101820:s=1080x1920:r=30",
        "-i", audio_path,
        "-c:v", "libx264",
        "-tune", "stillimage",
        "-c:a", "aac",
        "-b:a", "192k",
        "-pix_fmt", "yuv420p",
        "-shortest",
        output_path,
    ]
    subprocess.run(cmd, check=True)


async def main() -> None:
    await generate_voice(STORY_TEXT, AUDIO_FILE)
    if Path(AUDIO_FILE).exists():
        create_video(AUDIO_FILE, VIDEO_FILE)
        print("تم إنشاء الفيديو بنجاح:", VIDEO_FILE)


if __name__ == "__main__":
    asyncio.run(main())
