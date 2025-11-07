from gtts import gTTS
from playsound3 import playsound

audio = 'audio.mp3'
language = 'pt-br'

sp = gTTS(
    text = input('Digite ao que quer tranformar em áudio: \n'),
    lang = language
)

sp.save(audio)
playsound(audio)