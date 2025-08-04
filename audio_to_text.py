from openai import OpenAI
from password import key_openai

client = OpenAI(
    api_key=key_openai
)
audio_file = open('meu_audio.mp3', 'rb') 

transcription = client.audio.transcriptions.create(
    model='whisper-1',
    file=audio_file,
)
print(transcription.text)