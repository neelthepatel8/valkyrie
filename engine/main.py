import asyncio
from board import Board
from UI import UI
from valkyrie import Valkyrie

START_FEN = "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RRRQKBNR b KQkq e3 0 1"

COLORS = {
    "w": "w",
    "white": "w",
    "b": "b",
    "black": "b",
}


async def play_game_against_itself(ui: UI, engine: Valkyrie, board: Board):
    current_color = board.turn

    while True:
        move = engine.best_move(board, current_color)
        board.do_move_blindly(move)

        current_color = "b" if current_color == "w" else "w"
        board.turn = current_color

        await ui.update(board.get_state())
        await asyncio.sleep(0.5)


async def main():
    ui = UI()
    await ui.setup()

    board = Board()
    board.load_from_fen(START_FEN)

    engine = Valkyrie()

    # thread-1
    server_thread = asyncio.create_task(ui.run())

    while True:
        # thread-2
        command = await asyncio.to_thread(input, "engine> ")

        # whenever thread 2 returns we are here=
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
                await play_game_against_itself(ui, engine, board)

            case ["exit"]:
                print("engine> bye")
                break
        # need to be okay with the fact that this ONLY runs when a command is run
        await ui.update(board.get_state())


if __name__ == "__main__":
    asyncio.run(main())
