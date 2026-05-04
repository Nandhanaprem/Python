from gtts import gTTS
import os

speech=gTTS(text="Hello Developers",lang="en")
speech.save("test_audio.mp3")
os.system("start test_audio.mp3")

