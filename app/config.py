# app/config.py

import os
from pathlib import Path
from dotenv import load_dotenv

# Carrega dados do arquivo .env
BASE_PATH = Path(__file__).resolve().parents[2]
load_dotenv(dotenv_path=BASE_PATH / ".env")

class Settings:
    """Configurações do sistema."""
    MONGO_CONN: str = os.getenv("MONGO_URL", "")
    MONGO_NAME: str = os.getenv("MONGO_DB", "chatdb")

    if not MONGO_CONN:
        print("A variável de ambiente 'MONGO_URL' não está configurada.")

settings = Settings()
