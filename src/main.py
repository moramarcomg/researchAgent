import os
from dotenv import load_dotenv
from anthropic import Anthropic

# Cargar variables de entorno
load_dotenv()

# Inicializar cliente de Anthropic
API_KEY = os.getenv("ANTHROPIC_API_KEY")
if not API_KEY:
    raise ValueError("ANTHROPIC_API_KEY no esta configurada. Crea un archivo .env con tu API key.")

client = Anthropic()


def simple_chat(message: str) -> str:
    """
    Primera conexion funcional con Claude API
    
    Args:
        message: Mensaje a enviar a Claude
    
    Returns:
        Respuesta de Claude
    """
    try:
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=[
                {"role": "user", "content": message}
            ]
        )
        return response.content[0].text
    except Exception as e:
        return f"Error: {str(e)}"


def test_connection():
    """Prueba basica de conexion"""
    print("\nResearch Agent - Testing Claude API Connection")
    print("-" * 50)
    
    test_message = "Eres un asistente de IA? Responde brevemente."
    print(f"\nEnviando: {test_message}")
    
    response = simple_chat(test_message)
    print(f"\nRespuesta:\n{response}")
    print("\n" + "-" * 50)
    print("Conexion exitosa!")


if __name__ == "__main__":
    test_connection()