import os

from dotenv import load_dotenv

load_dotenv()  # Загружаем переменные из .env (если файл есть)

APP_NAME = os.getenv("APP_NAME", "fastapi-service")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
