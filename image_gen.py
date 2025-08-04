import os
from openai import OpenAI
from password import key_openai

client = OpenAI(
    api_key = key_openai,
)

response = client.images.generate(
    model='dall-e-3',
    n=1,
    prompt='Crie uma imagem de um motor v8 no estilo old school 1970 na california, imagem estilo retro',
    quality='standard',
    size='1024x1024',
)

image_url = response.data[0].url
print(image_url)
