import random
from board import Board
from move import Move


class Valkyrie:
    def best_move(self, board: Board, color: str) -> Move:
        # make a list of all pseudo-legal moves
        pseudo_legal_moves = []
        for row in board.board:
            for square in row:
                if not square.piece or square.piece.color != color:
                    continue
                pseudo_legal_moves.extend(square.piece.get_all_pseudo_legal_moves())

        # check if move is valid with board in context:
        valid_pseudo_legal_moves = []
        for move in pseudo_legal_moves:
            if not board.is_valid_pl_move(move):
                continue
            valid_pseudo_legal_moves.append(move)

        # return a random move from this
        return random.choice(valid_pseudo_legal_moves)
