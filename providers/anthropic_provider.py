import os
from anthropic import Anthropic

def stream_anthropic(messages):
    client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    
    # Anthropic requiere el mismo formato de mensajes de texto
    with client.messages.stream(
        model="claude-3-5-sonnet-latest",
        max_tokens=1024,
        messages=messages
    ) as stream:
        for text in stream.text_stream:
            yield text