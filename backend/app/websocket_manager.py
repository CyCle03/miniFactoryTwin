import asyncio
import logging

from fastapi import WebSocket

from .models import MachineState

logger = logging.getLogger(__name__)


class WebSocketManager:
    def __init__(self) -> None:
        self._connections: set[WebSocket] = set()
        self._lock = asyncio.Lock()

    async def connect(self, websocket: WebSocket) -> None:
        await websocket.accept()
        async with self._lock:
            self._connections.add(websocket)
        logger.info("Dashboard connected (clients=%d)", len(self._connections))

    async def disconnect(self, websocket: WebSocket) -> None:
        async with self._lock:
            self._connections.discard(websocket)
        logger.info("Dashboard disconnected (clients=%d)", len(self._connections))

    async def broadcast(self, state: MachineState) -> None:
        payload = state.model_dump_json()
        async with self._lock:
            connections = list(self._connections)

        async def _send_one(connection: WebSocket) -> WebSocket | None:
            try:
                await asyncio.wait_for(connection.send_text(payload), timeout=1.0)
                return None
            except Exception:
                return connection

        if not connections:
            return
        results = await asyncio.gather(*(_send_one(c) for c in connections))
        stale = [c for c in results if c is not None]

        if stale:
            async with self._lock:
                for connection in stale:
                    self._connections.discard(connection)
            logger.debug("Removed %d stale WebSocket client(s)", len(stale))

