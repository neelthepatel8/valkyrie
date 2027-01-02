from __future__ import annotations

from enum import StrEnum


class Color(StrEnum):
    BLACK = "b"
    WHITE = "w"

    def opposite(self) -> Color:
        return Color.BLACK if self == Color.WHITE else Color.WHITE
