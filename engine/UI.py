from websockets.asyncio.server import serve, ServerConnection
from board_state import BoardState


class UI:
    def __init__(self, host="localhost", port=8080):
        self.host = host
        self.port = port
        self.ws: ServerConnection = None

    async def start(self):
        self.server = await serve(
            self.new_connection_handler,
            self.host,
            self.port,
        )

        await self.server.serve_forever()

    async def new_connection_handler(self, websocket: ServerConnection):
        self.ws = websocket
        print("new websocket connection successful from: ", websocket.id)

        async for message in self.ws:
            print(message)

    async def update(self, board_state: BoardState):
        if not self.ws:
            print("UI has not been connected to yet, please run UI.start() first.")
            return

        await self.ws.send({"type": "state_update", "state": board_state.raw()})
