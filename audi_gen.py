from openai import OpenAI
from password import key_openai

client = OpenAI(
    api_key=key_openai
)
response = client.audio.speech.create(
    model='tts-1',
    voice='echo',
    input='My name is Ramon Dino, I am olympia!',

)

response.write_to_file('meu_audio.mp3')