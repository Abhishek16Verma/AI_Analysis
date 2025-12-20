from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    APP_NAME = os.getenv("APP_NAME", "AI Platform")

settings = Settings()
print(f"{settings.APP_NAME} loaded successfully.")