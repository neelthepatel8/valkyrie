from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from piece import Piece


from move import Move


class Square:
    def __init__(self, id: str = None, index: int = None):
        self.id: str = id
        self.index: int = index
        self.piece: Piece = None

        if index is not None and id is None:
            self.id = self._index_to_id(index)
        elif id is not None and index is None:
            self.index = self._id_to_index(id)

    def _id_to_index(self, id: str) -> int:
        return (int(id[1]) - 1) * 8 + ord(id[0]) - ord("a")

    def _index_to_id(self, index: int) -> str:
        return f"{chr(ord('a') + index % 8)}{index // 8 + 1}"

    def get_all_pseudo_legal_move_to_indexes(self):
        return [self.index + offset for offset in self.piece.offsets]

    def __repr__(self):
        return f"{self.id}"
