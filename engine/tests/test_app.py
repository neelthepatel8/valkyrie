import asyncio
import unittest
from unittest.mock import patch

from engine.app import START_FEN, run_session, starting_board
from engine.server import GameServer
from engine.strategy import Evaluator


class SessionTests(unittest.IsolatedAsyncioTestCase):
    async def test_pause_during_update_resume_and_reset(self):
        ui = GameServer()
        sending = asyncio.Event()
        finish_send = asyncio.Event()
        updates = asyncio.Queue()

        async def update(state, white, black):
            sending.set()
            await finish_send.wait()
            updates.put_nowait((state.fen, (white, black)))

        async def commands(*args):
            state, white, black = ui.get_snapshot()
            initial = (state.fen, (white, black))
            self.assertEqual(initial, (START_FEN, Evaluator().evaluate(starting_board())))
            ui.on_play()
            await asyncio.wait_for(sending.wait(), 1)
            ui.on_pause()
            ui.on_pause()
            finish_send.set()
            first, _ = await asyncio.wait_for(updates.get(), 1)
            self.assertEqual(first.split()[1], "w")
            self.assertEqual(ui.get_snapshot()[0].fen, first)
            with self.assertRaises(TimeoutError):
                await asyncio.wait_for(updates.get(), 0.6)

            ui.on_play()
            ui.on_play()
            second, _ = await asyncio.wait_for(updates.get(), 1)
            self.assertEqual(second.split()[1], "b")
            self.assertNotEqual(second, START_FEN)

            ui.on_reset()
            self.assertEqual(await asyncio.wait_for(updates.get(), 1), initial)
            with self.assertRaises(TimeoutError):
                await asyncio.wait_for(updates.get(), 0.6)
            return "exit"

        ui.update = update
        with patch("engine.app.asyncio.to_thread", commands):
            await run_session(ui)
