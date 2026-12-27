from abc import ABC, abstractmethod
from move import Move


class Piece(ABC):
    symbol: str
    offsets: list = []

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

    def can_move(self, move: Move) -> bool:
        return super().can_move()

    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return super().get_all_pseudo_legal_moves()


class Rook(Piece):
    symbol = "r"

    def can_move(self, move: Move) -> bool:
        return super().can_move()

    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return super().get_all_pseudo_legal_moves()


class Queen(Piece):
    symbol = "q"

    def can_move(self, move: Move) -> bool:
        return super().can_move()

    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return super().get_all_pseudo_legal_moves()


class King(Piece):
    symbol = "k"

    def can_move(self, move: Move) -> bool:
        return super().can_move()

    def get_all_pseudo_legal_moves(self) -> list[Move]:
        return super().get_all_pseudo_legal_moves()


PieceTypes = {cls.symbol: cls for cls in (Pawn, Knight, Bishop, Rook, Queen, King)}
