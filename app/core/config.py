import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


class Settings:
    PROJECT_NAME: str = "chatbot"
    OPENROUTER_API_KEY: str = os.getenv("OPENROUTER_API_KEY")
    OPENROUTER_API_URL: str = os.getenv("OPENROUTER_API_URL")

settings = Settings()

client = OpenAI(
    api_key=settings.OPENROUTER_API_KEY,
    base_url=settings.OPENROUTER_API_URL
)
