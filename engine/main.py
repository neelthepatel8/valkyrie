import asyncio
from board import Board
from UI import UI

START_FEN = "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RRRQKBNR b KQkq e3 0 1"


async def main():
    ui = UI()
    await ui.setup()

    board = Board()
    board.load_from_fen(START_FEN)

    # thread-1
    server_thread = asyncio.create_task(ui.run())

    while True:
        # thread-2
        command = await asyncio.to_thread(input, "engine> ")

        # whenever thread 2 returns we are here=
        match command.split():
            case ["fen"]:
                print("engine> ", board.fen())

        # need to be okay with the fact that this ONLY runs when a command is run
        await ui.update(board.get_state())


if __name__ == "__main__":
    asyncio.run(main())
