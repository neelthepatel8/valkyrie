from engine.core import Board, Color


class Evaluator:
    def evaluate(self, board: Board) -> tuple[int, int]:
        white, black = 0, 0
        for row in board.board:
            for square in row:
                if square.piece is None:
                    continue

                value = square.piece.get_value(square.index)
                white += value if square.piece.color == Color.WHITE else 0
                black += value if square.piece.color == Color.BLACK else 0

        return white, black
