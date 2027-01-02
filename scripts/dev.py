"""Run the local Vite and engine servers from the repository root."""

import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
UI = ROOT / "ui"
VITE = UI / "node_modules/.bin/vite"


def listeners(port):
    result = subprocess.run(
        ["lsof", "-nP", "-t", f"-iTCP:{port}", "-sTCP:LISTEN"],
        capture_output=True, text=True,
    )
    if result.returncode and (result.returncode != 1 or result.stderr):
        sys.exit(f"Cannot check port {port}: {result.stderr}")
    return {int(pid) for pid in result.stdout.split()}


def check_owner(pid, port):
    cwd = subprocess.check_output(
        ["lsof", "-a", "-p", str(pid), "-d", "cwd", "-Fn"], text=True
    ).splitlines()
    command = subprocess.check_output(
        ["ps", "-p", str(pid), "-o", "command="], text=True
    ).strip()
    executable, _, args = command.partition(" ")
    if port == 8080:
        matches = (
            f"n{ROOT}" in cwd
            and re.fullmatch(r"python[0-9.]*", Path(executable).name, re.I)
            and args in ("-m engine", "-u -m engine")
        )
    else:
        matches = (
            f"n{UI}" in cwd
            and Path(executable).name == "node"
            and args.split(" --", 1)[0] in (str(VITE), str(VITE.resolve()))
        )
    if not matches:
        sys.exit(f"Port {port} belongs to another process (PID {pid}). Leaving it alone.")


def restart_existing(ports):
    # Validate both ports before stopping either service.
    running = [(pid, port) for port in ports for pid in listeners(port)]
    for pid, port in running:
        check_owner(pid, port)
    for pid, port in running:
        if pid in listeners(port):
            print(f"Restarting Valkyrie on port {port}", flush=True)
            try:
                os.kill(pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
    for pid, port in running:
        deadline = time.monotonic() + 5
        while pid in listeners(port):
            if time.monotonic() > deadline:
                sys.exit(f"Timed out waiting for port {port}")
            time.sleep(0.1)


def sources():
    files = {}
    for directory, folders, names in os.walk(ROOT / "engine"):
        folders[:] = [d for d in folders if not d.startswith(".") and d != "__pycache__"]
        for name in names:
            if name.endswith(".py"):
                path = Path(directory) / name
                try:
                    files[path] = path.stat().st_mtime_ns
                except FileNotFoundError:
                    pass
    return files


def stop(child):
    if child and child.poll() is None:
        child.terminate()
        try:
            child.wait(timeout=3)
        except subprocess.TimeoutExpired:
            child.kill()
            child.wait()


def main():
    engine = ui = None
    ports = {"both": [8080, 5173], "engine": [8080], "ui": [5173]}[sys.argv[1]]
    if 5173 in ports and not VITE.exists():
        sys.exit("Run make install-ui first")
    restart_existing(ports)
    previous = None
    try:
        if 5173 in ports:
            ui = subprocess.Popen(
                ["node", str(VITE), "--strictPort", "--port", "5173"],
                cwd=UI, stdin=subprocess.DEVNULL,
            )
        while True:
            if ui and ui.poll() is not None:
                return 0 if ui.returncode in (-signal.SIGTERM, 143) else ui.returncode
            if 8080 in ports:
                if engine and engine.poll() is not None:
                    if engine.returncode <= 0:
                        return 0
                    print("Engine failed. Waiting for a Python edit to retry.", flush=True)
                    engine = None
                current = sources()
                if current != previous:
                    if previous is not None:
                        print("Reloading engine...", flush=True)
                    stop(engine)
                    previous = current
                    engine = subprocess.Popen(
                        [sys.executable, "-u", "-m", "engine"], cwd=ROOT,
                        # Keep the engine prompt open when launched without a terminal.
                        stdin=None if sys.stdin.isatty() else subprocess.PIPE,
                    )
            time.sleep(0.35)
    finally:
        stop(engine)
        stop(ui)


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        pass
