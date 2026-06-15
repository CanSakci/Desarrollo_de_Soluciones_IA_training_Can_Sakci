from providers.openai_provider import stream_openai
from providers.anthropic_provider import stream_anthropic
from providers.gemini_provider import stream_gemini

class FallbackChatbot:
    def __init__(self, conversation_manager):
        self.conversation = conversation_manager

    def get_streaming_response(self):
        messages = self.conversation.get_history()

        # ---- INTENTO 1: OPENAI ----
        try:
            print("\n[Sistema] Conectando con OpenAI...", flush=True)
            stream = stream_openai(messages)
            # Validar si el stream se inicia correctamente consumiendo el primer chunk
            first_chunk = next(stream)
            yield first_chunk
            for chunk in stream:
                yield chunk
            return  # Si todo sale bien, salimos de la función
        except Exception as e:
            print(f"\n[Fallback] OpenAI falló. Error: {e}")

        # ---- INTENTO 2: ANTHROPIC CLAUDE ----
        try:
            print("[Sistema] Cambiando a Anthropic Claude...", flush=True)
            stream = stream_anthropic(messages)
            first_chunk = next(stream)
            yield first_chunk
            for chunk in stream:
                yield chunk
            return
        except Exception as e:
            print(f"\n[Fallback] Anthropic falló. Error: {e}")

        # ---- INTENTO 3: GOOGLE GEMINI ----
        try:
            print("[Sistema] Cambiando a Google Gemini...", flush=True)
            stream = stream_gemini(messages)
            first_chunk = next(stream)
            yield first_chunk
            for chunk in stream:
                yield chunk
            return
        except Exception as e:
            print(f"\n[Fallback] Google Gemini falló. Error: {e}")

        # ---- RESPUESTA PRECONFIGURADA (SI TODO FALLA) ----
        yield "\n[Respuesta del Sistema] Lo siento, todos los proveedores de IA se encuentran caídos en este momento. Por favor, intenta de nuevo más tarde."