import json
import asyncio
from itertools import batched
from pathlib import Path
from board_state import BoardState
from UI import UI


def sb(x: int, i: int) -> int:
    return 1 << i | x


def gb(x: int, i: int) -> bool:
    return x & 1 << i


def get_indices(x: int) -> list[int]:
    indices = []

    for i in range(64):
        if gb(x, i):
            indices.append(i)

    return indices


def algebraic_to_index(alg: str):
    assert len(alg) == 2
    file = ord(alg[0]) - 97
    rank = int(alg[1]) - 1
    return rank * 8 + file


class Board:
    def __init__(self):
        self.white_pawns = 0
        self.white_knights = 0
        self.white_bishops = 0
        self.white_rooks = 0
        self.white_queens = 0
        self.white_kings = 0

        self.black_pawns = 0
        self.black_knights = 0
        self.black_bishops = 0
        self.black_rooks = 0
        self.black_queens = 0
        self.black_kings = 0

        self.turn = "w"
        self.castle_status = ""
        self.en_passant_target = ""
        self.halfmoves = 0
        self.fullmoves = 0

        self.black_pieces = 0
        self.white_pieces = 0

    def load_from_fen(self, fen: str):
        # rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
        pos, color, castle_status, en_passant_target, halfmoves, fullmoves = fen.split()
        self.turn = color
        self.castle_status = castle_status
        self.en_passant_target = en_passant_target
        self.halfmoves = halfmoves
        self.fullmoves = fullmoves

        i = 0
        for row in reversed(pos.split("/")):
            for piece in row:
                # populate color lookup tables
                if piece.islower():
                    self.black_pieces = sb(self.black_pieces, i)
                elif piece.isalpha():
                    self.white_pieces = sb(self.white_pieces, i)

                # populate piece lookup tables
                match piece:
                    case "r":
                        self.black_rooks = sb(self.black_rooks, i)
                    case "n":
                        self.black_knights = sb(self.black_knights, i)
                    case "b":
                        self.black_bishops = sb(self.black_bishops, i)
                    case "q":
                        self.black_queens = sb(self.black_queens, i)
                    case "k":
                        self.black_kings = sb(self.black_kings, i)
                    case "p":
                        self.black_pawns = sb(self.black_pawns, i)
                    case "R":
                        self.white_rooks = sb(self.white_rooks, i)
                    case "N":
                        self.white_knights = sb(self.white_knights, i)
                    case "B":
                        self.white_bishops = sb(self.white_bishops, i)
                    case "Q":
                        self.white_queens = sb(self.white_queens, i)
                    case "K":
                        self.white_kings = sb(self.white_kings, i)
                    case "P":
                        self.white_pawns = sb(self.white_pawns, i)
                    case _:
                        i += int(piece) - 1
                i += 1

    def fen(self) -> str:
        # rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
        fen = list("x" * 64)
        for i in get_indices(self.black_rooks):
            fen[i] = "r"
        for i in get_indices(self.black_knights):
            fen[i] = "n"
        for i in get_indices(self.black_bishops):
            fen[i] = "b"
        for i in get_indices(self.black_queens):
            fen[i] = "q"
        for i in get_indices(self.black_kings):
            fen[i] = "k"
        for i in get_indices(self.black_pawns):
            fen[i] = "p"

        for i in get_indices(self.white_rooks):
            fen[i] = "R"
        for i in get_indices(self.white_knights):
            fen[i] = "N"
        for i in get_indices(self.white_bishops):
            fen[i] = "B"
        for i in get_indices(self.white_queens):
            fen[i] = "Q"
        for i in get_indices(self.white_kings):
            fen[i] = "K"
        for i in get_indices(self.white_pawns):
            fen[i] = "P"

        rows = [list(chunk) for chunk in batched(fen, 8)]
        compressed_rows = []

        for row in rows:
            x_counter = 0
            compressed = ""

            for letter in row:
                if letter == "x":
                    x_counter += 1
                else:
                    if x_counter:
                        compressed += str(x_counter)
                        x_counter = 0

                    compressed += letter

            if x_counter:
                compressed += str(x_counter)

            compressed_rows.append(compressed)

        fen = "/".join(reversed(compressed_rows))

        fen += " " + self.turn
        fen += " " + self.castle_status
        fen += " " + self.en_passant_target
        fen += " " + self.halfmoves
        fen += " " + self.fullmoves

        return fen

    def get_state(self) -> BoardState:
        return BoardState(self.fen())

    def move(from_sq: str, to_sq: str):
        from_index = algebraic_to_index(from_sq)
        to_index = algebraic_to_index(to_sq)
        print(from_index, to_index)

    def save_state(self):
        board_state: BoardState = self.get_state()

        path = Path(__file__).resolve().parent.parent / "shared" / "board_state.json"

        with path.open("w") as f:
            json.dump(board_state.raw(), f, indent=4)


async def main():
    ui = UI()
    await ui.start()

    board = Board()
    original_fen = "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RRRQKBNR b KQkq e3 0 1"
    board.load_from_fen(original_fen)
    new_fen = board.fen()
    assert new_fen == original_fen, (
        "\n original: " + original_fen + "\n new: " + new_fen
    )

    ui.update(board.get_state())


if __name__ == "__main__":
    asyncio.run(main())
