from websockets.asyncio.server import serve, ServerConnection
from board_state import BoardState
import json


class UI:
    def __init__(self, host="localhost", port=8080):
        self.host = host
        self.port = port
        self.ws: ServerConnection = None

    async def setup(self):
        self.server = await serve(
            self.new_connection_handler,
            self.host,
            self.port,
        )

    async def run(self):
        await self.server.serve_forever()

    async def new_connection_handler(self, websocket: ServerConnection):
        self.ws = websocket
        print("new websocket connection successful from: ", websocket.id)

        async for message in self.ws:
            print(message)

    async def update(self, board_state: BoardState):
        if not self.ws:
            print(
                "UI is not connected to a frontend yet, please connect a new websocket connection. "
            )
            return

        await self.ws.send(
            json.dumps({"type": "state_update", "state": board_state.raw()})
        )
