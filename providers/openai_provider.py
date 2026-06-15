import os
from openai import OpenAI

def stream_openai(messages):
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    # Usamos la API Responses/Completions tradicional en modo streaming
    response = client.chat.completions.create(
        model="gpt-4o",  # Puedes cambiar al modelo que prefieras
        messages=messages,
        stream=True
    )
    for chunk in response:
        if chunk.choices and chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content