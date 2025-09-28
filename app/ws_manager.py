# app/ws_manager.py

from typing import Dict, Set
from fastapi import WebSocket, WebSocketDisconnect

class SocketManager:
    """
    Controla conexões WebSocket agrupadas por salas.
    """
    def __init__(self):
        self.salas: Dict[str, Set[WebSocket]] = {}

    async def adicionar_conexao(self, sala: str, socket: WebSocket):
        """Aceita uma conexão WebSocket e adiciona na sala correspondente."""
        await socket.accept()
        self.salas.setdefault(sala, set()).add(socket)

    def remover_conexao(self, sala: str, socket: WebSocket):
        """Remove uma conexão da sala quando ela é desconectada."""
        conexoes = self.salas.get(sala)
        if conexoes and socket in conexoes:
            conexoes.remove(socket)
            if not conexoes:
                self.salas.pop(sala, None)

    async def enviar_para_todos(self, sala: str, dados: dict):
        """
        Envia um payload JSON para todos os sockets de uma sala.

        Remove sockets que desconectaram inesperadamente.
        """
        for socket in list(self.salas.get(sala, [])):
            try:
                await socket.send_json(dados)
            except Exception:
                self.remover_conexao(sala, socket)

gerenciador = SocketManager()
