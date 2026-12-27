from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from square import Square

from dataclasses import dataclass


@dataclass
class Move:
    frm: Square = None
    to: Square = None

    def __repr__(self):
        return f"{self.frm.id}{self.to.id}"
