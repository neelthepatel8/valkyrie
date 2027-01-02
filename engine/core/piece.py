from abc import ABC, abstractmethod

from .color import Color
from .move import Move


class Piece(ABC):
    symbol: str
    offsets: list = []
    color: Color
    base_value: int

    def __init__(self, color: str):
        self.color = color

    def fen(self) -> str:
        return self.symbol.upper() if self.color == "w" else self.symbol

    @abstractmethod
    def get_value(self, index: int) -> int:
        return self.base_value

    @abstractmethod
    def can_move(self, move: Move) -> bool: ...

    @abstractmethod
    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return []


class Pawn(Piece):
    symbol = "p"
    base_value = 1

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

    def get_value(self, index: int) -> int:
        return super().get_value(index)


class Knight(Piece):
    symbol = "n"
    base_value = 3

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

    weights = [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0.8,
        0.8,
        0,
        0,
        0,
        0,
        0,
        0.8,
        1,
        1,
        0.8,
        0,
        0,
        0,
        0,
        0.8,
        1,
        1,
        0.8,
        0,
        0,
        0,
        0,
        0,
        0.8,
        0.8,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
    ]

    def can_move(self, move: Move) -> bool:
        return super().can_move()

    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return super().get_all_pseudo_legal_moves()

    def get_value(self, index: int) -> int:
        return super().get_value(index)


class Bishop(Piece):
    symbol = "b"
    base_value = 3

    offsets = [
        (dr * n, df * n)
        for dr, df in [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        for n in range(1, 8)
    ]

    def can_move(self, move: Move) -> bool:
        return super().can_move()

    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return super().get_all_pseudo_legal_moves()

    def get_value(self, index: int) -> int:
        return super().get_value(index)


class Rook(Piece):
    symbol = "r"
    base_value = 5

    offsets = [
        (dr * n, df * n)
        for dr, df in [(1, 0), (-1, 0), (0, 1), (0, -1)]
        for n in range(1, 8)
    ]

    def can_move(self, move: Move) -> bool:
        return super().can_move()

    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return super().get_all_pseudo_legal_moves()

    def get_value(self, index: int) -> int:
        return super().get_value(index)


class Queen(Piece):
    symbol = "q"
    base_value = 7

    offsets = Bishop.offsets + Rook.offsets

    def can_move(self, move: Move) -> bool:
        return super().can_move()

    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return super().get_all_pseudo_legal_moves()

    def get_value(self, index: int) -> int:
        return super().get_value(index)


class King(Piece):
    symbol = "k"
    base_value = 10

    offsets = [
        (dr, df) for dr in range(-1, 2) for df in range(-1, 2) if (dr, df) != (0, 0)
    ]

    def can_move(self, move: Move) -> bool:
        return super().can_move()

    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return super().get_all_pseudo_legal_moves()

    def get_value(self, index: int) -> int:
        return super().get_value(index)


PieceTypes = {cls.symbol: cls for cls in (Pawn, Knight, Bishop, Rook, Queen, King)}
