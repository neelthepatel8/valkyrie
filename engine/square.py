from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from piece import Piece


class Square:
    def __init__(self, id: str = None, index: int = None):
        self.id: str = id
        self.index: int = index
        self.piece: Piece = None

        if index and id is not None:
            self.id = self._index_to_id(index)
        elif id and index is not None:
            self.index = self._id_to_index(id)

    def _id_to_index(self, id: str) -> int:
        return (int(id[1]) - 1) * 8 + ord(id[0]) - ord("a")

    def _index_to_id(self, index: int) -> str:
        return f"{chr(ord('a') + index % 8)}{index // 8 + 1}"

    def get_all_pseudo_legal_moves(self):
        return [self.offset + self.index for offset in self.piece.offsets]
