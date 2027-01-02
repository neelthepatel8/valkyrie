import json

from websockets.asyncio.server import ServerConnection, serve

from engine.core import BoardState


class GameServer:
    def __init__(self, host="localhost", port=8080):
        self.host = host
        self.port = port
        self.ws: ServerConnection | None = None
        self.on_play = None

    def serve(self):
        return serve(
            self.new_connection_handler,
            self.host,
            self.port,
        )

    async def new_connection_handler(self, websocket: ServerConnection):
        self.ws = websocket
        print("Connected:", websocket.id)

        try:
            async for message in websocket:
                data = json.loads(message)

                if data.get("type") == "start_game" and self.on_play:
                    self.on_play()
        finally:
            if self.ws is websocket:
                self.ws = None

    async def update(self, board_state: BoardState, white_score: int, black_score: int):
        if not self.ws:
            print(
                "UI is not connected to a frontend yet, please connect a new websocket connection. "
            )
            return

        await self.ws.send(
            json.dumps(
                {
                    "type": "state_update",
                    "state": board_state.raw(),
                    "scores": [white_score, black_score],
                }
            )
        )
