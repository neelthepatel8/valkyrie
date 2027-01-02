import json
from dataclasses import dataclass
from pathlib import Path

SHARED_STATE = Path(__file__).resolve().parents[2] / "shared" / "board_state.json"


@dataclass
class BoardState:
    fen: str = ""

    def raw(self) -> dict:
        return {"fen": self.fen}

    def save(self, path: Path = SHARED_STATE) -> None:
        path.write_text(json.dumps(self.raw(), indent=4), encoding="utf-8")
