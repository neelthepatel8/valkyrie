from abc import ABC, abstractmethod
from move import Move
from color import Color


class Piece(ABC):
    symbol: str
    offsets: list = []
    color: Color

    def __init__(self, color: str):
        self.color = color

    def fen(self) -> str:
        return self.symbol.upper() if self.color == "w" else self.symbol

    @abstractmethod
    def can_move(self, move: Move) -> bool: ...

    @abstractmethod
    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return []


class Pawn(Piece):
    symbol = "p"

    def __init__(self, color: str):
        super().__init__(color)
        d = 1 if color == "w" else -1

        self.offsets = [
            (d, 0),
            (2 * d, 0),
            (d, -1),
            (d, 1),
        ]

    def can_move(self, move: Move) -> bool:
        return super().can_move()

    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return super().get_all_pseudo_legal_moves()


class Knight(Piece):
    symbol = "n"

    offsets = [
        (2, 1),
        (2, -1),
        (-2, 1),
        (-2, -1),
        (1, 2),
        (1, -2),
        (-1, 2),
        (-1, -2),
    ]

    def can_move(self, move: Move) -> bool:
        return super().can_move()

    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return super().get_all_pseudo_legal_moves()


class Bishop(Piece):
    symbol = "b"
    offsets = [
        (dr * n, df * n)
        for dr, df in [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        for n in range(1, 8)
    ]

    def can_move(self, move: Move) -> bool:
        return super().can_move()

    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return super().get_all_pseudo_legal_moves()


class Rook(Piece):
    symbol = "r"
    offsets = [
        (dr * n, df * n)
        for dr, df in [(1, 0), (-1, 0), (0, 1), (0, -1)]
        for n in range(1, 8)
    ]

    def can_move(self, move: Move) -> bool:
        return super().can_move()

    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return super().get_all_pseudo_legal_moves()


class Queen(Piece):
    symbol = "q"
    offsets = Bishop.offsets + Rook.offsets

    def can_move(self, move: Move) -> bool:
        return super().can_move()

    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return super().get_all_pseudo_legal_moves()


class King(Piece):
    symbol = "k"
    offsets = [
        (dr, df) for dr in range(-1, 2) for df in range(-1, 2) if (dr, df) != (0, 0)
    ]

    def can_move(self, move: Move) -> bool:
        return super().can_move()

    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return super().get_all_pseudo_legal_moves()


PieceTypes = {cls.symbol: cls for cls in (Pawn, Knight, Bishop, Rook, Queen, King)}
