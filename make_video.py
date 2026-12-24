import asyncio
import edge_tts
from PIL import Image, ImageDraw
from moviepy import ImageClip, AudioFileClip

TEXT = "Welcome to my first AI generated video, built completely on GitHub!"
VOICE = "en-US-AriaNeural"

async def create_voice():
    communicate = edge_tts.Communicate(TEXT, VOICE)
    await communicate.save("voice.mp3")

def create_video():
    asyncio.run(create_voice())
    
    img = Image.new("RGB", (1080, 1920), color=(20, 25, 40))
    draw = ImageDraw.Draw(img)
    draw.text((100, 900), TEXT, fill=(255, 255, 255))
    img.save("frame.png")
    
    audio = AudioFileClip("voice.mp3")
    video = ImageClip("frame.png").with_duration(audio.duration).with_audio(audio)
    video.write_videofile("output.mp4", fps=24, codec="libx264", audio_codec="aac")

if __name__ == "__main__":
    create_video()
