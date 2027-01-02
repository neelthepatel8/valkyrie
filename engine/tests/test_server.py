import asyncio
import json
import unittest

from websockets.asyncio.client import connect

from engine.core import BoardState
from engine.server import GameServer


class ServerTests(unittest.IsolatedAsyncioTestCase):
    async def test_play_and_state_update(self):
        server = GameServer(host="127.0.0.1", port=0)
        started = asyncio.Event()
        server.on_play = started.set
        async with server.serve() as listener:
            port = listener.sockets[0].getsockname()[1]
            async with connect(f"ws://127.0.0.1:{port}") as client:
                await client.send(json.dumps({"type": "start_game"}))
                await asyncio.wait_for(started.wait(), timeout=2)
                state = BoardState("8/8/8/8/8/8/8/8 w - - 0 1")
                await server.update(state, 12, 10)
                response = await asyncio.wait_for(client.recv(), timeout=2)
                self.assertEqual(json.loads(response), {
                    "type": "state_update",
                    "state": state.raw(),
                    "scores": [12, 10],
                })
