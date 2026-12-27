import json
from itertools import batched
from pathlib import Path
from board_state import BoardState
from square import Square
from move import Move
from piece import PieceTypes
from color import Color


def algebraic_to_index(alg: str):
    assert len(alg) == 2
    file = ord(alg[0]) - 97
    rank = int(alg[1]) - 1
    return rank * 8 + file


class Board:
    def __init__(self):
        # board = [[Square(Piece) * 8] * 8]
        self.board = [
            [
                Square(f"{file}{rank}", (rank - 1) * 8 + col)
                for col, file in enumerate("abcdefgh")
            ]
            for rank in range(8, 0, -1)
        ]
        self.color = None
        self.castle_status = None
        self.en_passant_target = None
        self.halfmoves = None
        self.fullmoves = None

    def load_from_fen(self, fen: str):
        # rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
        pos, color, castle_status, en_passant_target, halfmoves, fullmoves = fen.split()
        self.color = Color(color)
        self.castle_status = castle_status
        self.en_passant_target = en_passant_target
        self.halfmoves = halfmoves
        self.fullmoves = fullmoves

        for r, row in enumerate(pos.split("/")):
            c = 0

            for char in row:
                if char.isdigit():
                    c += int(char)
                    continue

                color = Color.WHITE if char.isupper() else Color.BLACK
                self.board[r][c].piece = PieceTypes[char.lower()](color)
                c += 1

    def fen(self) -> str:
        rows = []

        for row in self.board:
            compressed = ""
            empty = 0

            for square in row:
                if square.piece is None:
                    empty += 1
                    continue

                if empty:
                    compressed += str(empty)
                    empty = 0

                compressed += square.piece.fen()

            if empty:
                compressed += str(empty)

            rows.append(compressed)

        return (
            f"{'/'.join(rows)} {self.color} {self.castle_status} "
            f"{self.en_passant_target} {self.halfmoves} {self.fullmoves}"
        )

    def get_state(self) -> BoardState:
        return BoardState(self.fen())

    def _sq(self, index: int) -> Square:
        return self.board[7 - index // 8][index % 8]

    def get_all_pseudo_legal_moves(self, color: Color) -> list[Move]:
        filtered_squares = [
            square
            for row in self.board
            for square in row
            if square.piece and square.piece.color == color
        ]

        # print("filtered_squares: ", filtered_squares, len(filtered_squares))

        moves = []
        for square in filtered_squares:
            for index in square.get_all_pseudo_legal_move_to_indexes():
                if not 0 <= index < 64:
                    continue
                move = Move(square, self._sq(index))
                if not self._is_valid_pl_move(move):
                    continue

                moves.append(move)

        return moves

    def _is_valid_pl_move(self, move: Move) -> bool:
        piece = move.frm.piece
        target = move.to.piece

        if not piece:
            return False

        if target and target.color == piece.color:
            return False

        if piece.symbol != "n" and not self._is_path_clear(move):
            return False

        return True

    def _is_path_clear(self, move: Move) -> bool:
        r1, f1 = divmod(move.frm.index, 8)
        r2, f2 = divmod(move.to.index, 8)

        dr, df = r2 - r1, f2 - f1

        # normalize direction to -1, 0, or 1
        step_r = (dr > 0) - (dr < 0)
        step_f = (df > 0) - (df < 0)

        distance = max(abs(dr), abs(df))

        for n in range(1, distance):
            r = r1 + step_r * n
            f = f1 + step_f * n

            if self._sq(r * 8 + f).piece:
                return False

        return True

    def do_move_blindly(self, move: Move):
        move.to.piece = move.frm.piece
        move.frm.piece = None

        self.color = self.color.opposite()

    def save_state(self):
        board_state: BoardState = self.get_state()

        path = Path(__file__).resolve().parent.parent / "shared" / "board_state.json"

        with path.open("w") as f:
            json.dump(board_state.raw(), f, indent=4)
