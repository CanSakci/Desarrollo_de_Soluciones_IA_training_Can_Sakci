import os
from dotenv import load_dotenv
from core.conversation import ConversationManager
from core.chatbot import FallbackChatbot

# Cargar las API Keys del archivo .env
load_dotenv()

def main():
    print("==================================================")
    print("  Chatbot Inteligente con Sistema de Fallback  ")
    print("  Escribe '/salir' para terminar el programa.     ")
    print("==================================================")

    conversation = ConversationManager()
    chatbot = FallbackChatbot(conversation)

    while True:
        user_input = input("\nTú: ").strip()

        if not user_input:
            continue

        if user_input.lower() == '/salir':
            print("\n¡Hasta luego! Cerrando sesión de manera limpia.")
            break

        # Guardar la pregunta del usuario en el historial
        conversation.add_message("user", user_input)

        print("Asistente: ", end="", flush=True)
        
        full_response = ""
        # Consumir el generador en streaming
        for chunk in chatbot.get_streaming_response():
            print(chunk, end="", flush=True)
            full_response += chunk
        print() # Salto de línea al terminar el texto

        # Guardar la respuesta final acumulada en el historial
        conversation.add_message("assistant", full_response)

if __name__ == "__main__":
    main()