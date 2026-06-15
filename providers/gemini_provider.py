import os
from google import genai
from google.genai import types

def stream_gemini(messages):
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    
    # Adaptamos el historial plano al formato de contenidos que espera Google GenAI
    contents = []
    for m in messages:
        role = "user" if m["role"] == "user" else "model"
        contents.append(
            types.Content(
                role=role,
                parts=[types.Part.from_text(text=m["content"])]
            )
        )
    
    response = client.models.generate_content_stream(
        model='gemini-2.5-flash',
        contents=contents,
    )
    for chunk in response:
        if chunk.text:
            yield chunk.text