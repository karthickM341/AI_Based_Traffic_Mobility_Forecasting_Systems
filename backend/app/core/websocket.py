from typing import List

from fastapi import WebSocket
from fastapi import WebSocketDisconnect


class ConnectionManager:

    def __init__(self):

        self.active_connections: List[WebSocket] = []

    # =====================================================
    # Connect
    # =====================================================

    async def connect(
        self,
        websocket: WebSocket,
    ):

        await websocket.accept()

        self.active_connections.append(
            websocket
        )

    # =====================================================
    # Disconnect
    # =====================================================

    def disconnect(
        self,
        websocket: WebSocket,
    ):

        if websocket in self.active_connections:

            self.active_connections.remove(
                websocket
            )

    # =====================================================
    # Send Message
    # =====================================================

    async def send_message(
        self,
        message: str,
        websocket: WebSocket,
    ):

        await websocket.send_text(message)

    # =====================================================
    # Broadcast Message
    # =====================================================

    async def broadcast(
        self,
        message: str,
    ):

        disconnected = []

        for connection in self.active_connections:

            try:

                await connection.send_text(
                    message
                )

            except Exception:

                disconnected.append(
                    connection
                )

        for connection in disconnected:

            self.disconnect(
                connection
            )


manager = ConnectionManager()