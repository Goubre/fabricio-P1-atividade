# app/database.py

from typing import Optional
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from bson import ObjectId
from datetime import datetime, timezone
from app.config import settings

_db_client: Optional[AsyncIOMotorClient] = None

def get_db() -> AsyncIOMotorDatabase:
    """
    Retorna a conexão com o MongoDB.

    Abre uma nova conexão se ainda não houver.
    """
    global _db_client
    if _db_client is None:
        if not settings.MONGO_CONN:
            raise RuntimeError("Defina a variável MONGO_URL no arquivo .env.")
        _db_client = AsyncIOMotorClient(settings.MONGO_CONN)
    return _db_client[settings.MONGO_NAME]

def serialize_doc(doc: dict) -> dict:
    """
    Converte documento do MongoDB para JSON.

    Transforma ObjectId em string e datetime para ISO 8601.
    """
    d = dict(doc)
    if "_id" in d and isinstance(d["_id"], ObjectId):
        d["_id"] = str(d["_id"])
    if "created_at" in d and isinstance(d["created_at"], datetime):
        d["created_at"] = d["created_at"].isoformat()
    return d
