import asyncio
import json
import unittest
from unittest.mock import patch

from websockets.asyncio.client import connect

from engine.app import START_FEN, run_session, starting_board
from engine.server import GameServer
from engine.strategy import Evaluator


class ServerTests(unittest.IsolatedAsyncioTestCase):
    async def test_hello_and_reconnect_during_game(self):
        server = GameServer(host="127.0.0.1", port=0)

        async def receive(client):
            return json.loads(await asyncio.wait_for(client.recv(), 2))

        async def hello(client):
            await client.send(json.dumps({"type": "hello"}))
            return await receive(client)

        async def commands(*args):
            async with connect(url) as first:
                initial = await hello(first)
                self.assertEqual(initial, {
                    "type": "state_update",
                    "state": {"fen": START_FEN},
                    "scores": list(Evaluator().evaluate(starting_board())),
                })
                await first.send(json.dumps({"type": "start_game"}))
                moved = await receive(first)
                self.assertNotEqual(moved["state"], initial["state"])
                await first.send(json.dumps({"type": "pause_game"}))
                self.assertEqual(await hello(first), moved)

                async with connect(url) as second:
                    self.assertEqual(await hello(second), moved)
                    await second.send(json.dumps({"type": "reset"}))
                    self.assertEqual(await receive(second), initial)
                    self.assertEqual(await receive(first), initial)

            async with connect(url) as reconnected:
                self.assertEqual(await hello(reconnected), initial)
            return "exit"

        async with server.serve() as listener:
            port = listener.sockets[0].getsockname()[1]
            url = f"ws://127.0.0.1:{port}"
            with patch("engine.app.asyncio.to_thread", commands):
                await run_session(server)
