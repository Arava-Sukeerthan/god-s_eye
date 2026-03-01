from playsound import playsound
from gtts import gTTS
import os

def voice(myText):
    language = 'en'

    output = gTTS(text=myText, lang=language, slow=False)
    filename = "temp_voice.mp3"

    output.save(filename)
    playsound(filename)
    os.remove(filename)
