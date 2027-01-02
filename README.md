# valkyrie
Valkyrie is my chess engine, this repo is a full rewrite of it.

## Local development

Run `make install` once, then `make run` and open http://localhost:5173.
Use Ctrl+C to stop both services. To run just one, use `make run-ui` or
`make run-engine`.

Vite handles UI hot updates. Saving Python files under `engine/` restarts
the engine on port 8080. The browser reconnects automatically and the game
returns to the starting position. If a Python edit breaks startup, save a
fix to retry.

Rerunning `make run` restarts this checkout's servers. The launcher uses
`lsof` and `ps` to check the ports and stops with an error if another
project is using either one.

<img width="916" height="809" alt="Screenshot 2026-12-17 at 16 20 57" src="https://github.com/user-attachments/assets/387da78f-5484-43f8-950a-8e6603a9009a" />

