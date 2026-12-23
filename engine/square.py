from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from piece import Piece


class Square:
    def __init__(self, id, index):
        self.id: str = id
        self.index: int = index
        self.piece: Piece = None
