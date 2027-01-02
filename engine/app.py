import asyncio

from engine.core import Board, Color
from engine.server import GameServer
from engine.strategy import Evaluator, Valkyrie

START_FEN = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
COLORS = {
    "w": Color.WHITE,
    "white": Color.WHITE,
    "b": Color.BLACK,
    "black": Color.BLACK,
}


def starting_board() -> Board:
    board = Board()
    board.load_from_fen(START_FEN)
    return board


async def main():
    ui = GameServer()
    async with ui.serve():
        await run_session(ui)


async def run_session(ui: GameServer):
    board = starting_board()
    engine = Valkyrie()
    evaluator = Evaluator()
    game_task = None
    playing = False
    wake_game = asyncio.Event()
    reset_pending = False

    def wake_worker():
        nonlocal game_task
        if game_task is None or game_task.done():
            game_task = asyncio.create_task(play_game_against_itself())
        else:
            wake_game.set()

    def start_game():
        nonlocal playing
        if not playing:
            playing = True
            wake_worker()

    def pause_game():
        nonlocal playing
        playing = False
        wake_game.set()

    def reset_game():
        nonlocal board, reset_pending
        pause_game()
        board = starting_board()
        reset_pending = True
        wake_worker()

    async def play_game_against_itself():
        nonlocal reset_pending
        while playing or reset_pending:
            wake_game.clear()

            if reset_pending:
                reset_pending = False
                await send_state()
                continue

            move = engine.best_move(board, board.color)
            board.do_move_blindly(move)
            await send_state()
            try:
                await asyncio.wait_for(wake_game.wait(), timeout=0.75)
            except TimeoutError:
                pass

    def snapshot():
        return board.get_state(), *evaluator.evaluate(board)

    async def send_state():
        await ui.update(*snapshot())

    ui.get_snapshot = snapshot
    ui.on_play = start_game
    ui.on_pause = pause_game
    ui.on_reset = reset_game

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
                continue

            case ["pause"]:
                pause_game()
                continue

            case ["reset"]:
                reset_game()
                continue

            case ["exit"]:
                print("engine> bye")
                break
        await send_state()

    if game_task is not None:
        game_task.cancel()
        await asyncio.gather(game_task, return_exceptions=True)
