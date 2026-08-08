from google import genai

from app.config import GEMINI_API_KEY


if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY não encontrada no arquivo .env"
    )


client = genai.Client(api_key=GEMINI_API_KEY)


response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Responda apenas: Conexão com o Gemini funcionando!"
)


print(response.text)