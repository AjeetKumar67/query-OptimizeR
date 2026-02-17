# from pydantic import BaseSettings
from pydantic_settings import BaseSettings

from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    GEMINI_API_KEY: str
    APP_ENV: str = "development"

settings = Settings()
