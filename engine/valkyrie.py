import random
from board import Board
from move import Move


class Valkyrie:
    def best_move(
        self,
        board: Board,
        color: str,
    ) -> Move:

        moves = board.get_all_pseudo_legal_moves(color)
        # for now return a random move from this
        return random.choice(moves)
