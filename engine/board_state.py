from dataclasses import dataclass
import json


@dataclass
class BoardState:
    fen: str = ""

    def raw(self) -> dict:
        return {"fen": self.fen}
