import json

from websockets.asyncio.server import ServerConnection, serve
from websockets.exceptions import ConnectionClosed

from engine.core import BoardState


class GameServer:
    def __init__(self, host="localhost", port=8080):
        self.host = host
        self.port = port
        self.clients: set[ServerConnection] = set()
        self.get_snapshot = None
        self.on_play = None
        self.on_pause = None
        self.on_reset = None

    def serve(self):
        return serve(
            self.new_connection_handler,
            self.host,
            self.port,
        )

    async def new_connection_handler(self, websocket: ServerConnection):
        print("Connected:", websocket.id)

        try:
            async for message in websocket:
                data = json.loads(message)

                match data.get("type"):
                    case "hello" if self.get_snapshot:
                        self.clients.add(websocket)
                        await websocket.send(self.state_message(*self.get_snapshot()))

                    case _ if websocket not in self.clients:
                        continue

                    case "start_game" if self.on_play:
                        self.on_play()

                    case "pause_game" if self.on_pause:
                        self.on_pause()

                    case "reset" if self.on_reset:
                        self.on_reset()

                    case _:
                        pass
        finally:
            self.clients.discard(websocket)

    @staticmethod
    def state_message(board_state: BoardState, white_score: int, black_score: int):
        return json.dumps(
            {
                "type": "state_update",
                "state": board_state.raw(),
                "scores": [white_score, black_score],
            }
        )

    async def update(self, board_state: BoardState, white_score: int, black_score: int):
        message = self.state_message(board_state, white_score, black_score)
        for client in self.clients.copy():
            try:
                await client.send(message)
            except ConnectionClosed:
                self.clients.discard(client)
