import os

from dotenv import load_dotenv


load_dotenv()


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

GEMINI_MODEL = "gemini-3.1-flash-lite"

GEMINI_EMBEDDING_MODEL = "models/gemini-embedding-001"