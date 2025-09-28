# app/models.py

from pydantic import BaseModel, Field, BeforeValidator
from typing import Optional, Annotated
from datetime import datetime

# Representa o ObjectId como string
PyObjId = Annotated[str, BeforeValidator(str)]

class MsgInput(BaseModel):
    """
    Estrutura para validação de mensagens recebidas.
    """
    user: str = Field(..., max_length=50)
    text: str = Field(..., max_length=1000, min_length=1)

class MsgOutput(BaseModel):
    """
    Estrutura para serialização de mensagens enviadas.
    """
    id: PyObjId = Field(..., alias="_id")
    room: str
    user: str
    text: str
    created_at: datetime

    class Config:
        populate_by_name = True
