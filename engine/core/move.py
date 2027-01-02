from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .square import Square


@dataclass
class Move:
    frm: Square = None
    to: Square = None

    def __repr__(self):
        return f"{self.frm.id}{self.to.id}"
