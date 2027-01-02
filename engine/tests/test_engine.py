import json
import tempfile
import unittest
from pathlib import Path

from engine.core import Board, Color, Move
from engine.core.board_state import SHARED_STATE
from engine.strategy import Evaluator, Valkyrie


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.board = Board()
        self.fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
        self.board.load_from_fen(self.fen)

    def test_board_and_strategy(self):
        self.assertEqual(self.board.fen(), self.fen)
        white, black = Evaluator().evaluate(self.board)
        self.assertEqual(white, black)
        move = Valkyrie().best_move(self.board, Color.WHITE)
        self.assertIsInstance(move, Move)
        self.board.do_move_blindly(move)
        self.assertEqual(self.board.color, Color.BLACK)

    def test_shared_snapshot(self):
        root = Path(__file__).resolve().parents[2]
        self.assertEqual(SHARED_STATE, root / "shared" / "board_state.json")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "state.json"
            self.board.get_state().save(path)
            self.assertEqual(json.loads(path.read_text()), {"fen": self.fen})
