import asyncio

from engine.core import Board, Color
from engine.server import GameServer
from engine.strategy import Evaluator, Valkyrie

START_FEN = "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RRRQKBNR b KQkq e3 0 1"

COLORS = {
    "w": Color.WHITE,
    "white": Color.WHITE,
    "b": Color.BLACK,
    "black": Color.BLACK,
}


async def play_game_against_itself(
    ui: GameServer, engine: Valkyrie, board: Board, evaluator: Evaluator
):
    while True:
        move = engine.best_move(board, board.color)
        board.do_move_blindly(move)

        w_score, b_score = evaluator.evaluate(board)

        await ui.update(board.get_state(), w_score, b_score)
        await asyncio.sleep(0.5)


async def main():
    ui = GameServer()
    async with ui.serve():
        await run_session(ui)


async def run_session(ui: GameServer):
    board = Board()
    board.load_from_fen(START_FEN)

    engine = Valkyrie()
    evaluator = Evaluator()
    game_task = None

    def start_game():
        nonlocal game_task

        if game_task is None or game_task.done():
            game_task = asyncio.create_task(
                play_game_against_itself(ui, engine, board, evaluator)
            )

    ui.on_play = start_game

    while True:
        try:
            command = await asyncio.to_thread(input, "engine> ")
        except EOFError:
            break

        match command.split():
            case ["fen"]:
                print("engine> ", board.fen())

            case ["move", from_sq, to_sq]:
                print(f"engine> moving from {from_sq} to {to_sq}")

            case ["generate", color]:
                _color = COLORS.get(color.lower())

                if _color is None:
                    print("Invalid color. Expected white (w) or black (b).")
                    continue

                move = engine.best_move(board, _color)
                print(f"engine> next best move for {_color} is {move}")

            case ["generate"]:
                print("Usage: generate <white|black>")

            case ["game"]:
                print("Started Valkyrie vs Valkyrie, check UI!")
                start_game()

            case ["exit"]:
                print("engine> bye")
                break
        await ui.update(board.get_state(), *evaluator.evaluate(board))

    if game_task is not None:
        game_task.cancel()
        await asyncio.gather(game_task, return_exceptions=True)
