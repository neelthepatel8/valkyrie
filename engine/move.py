from dataclasses import dataclass
from square import Square


@dataclass
class Move:
    frm: Square = None
    to: Square = None
