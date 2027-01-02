import { useEffect, useRef, useState } from "react";
import type { ScoreState, StateUpdate } from "./types";

export function useBoardState() {
  const [game, setGame] = useState<{
    boardState: StateUpdate["state"];
    scoreState: ScoreState;
  } | null>(null);
  const socket = useRef<WebSocket | null>(null);

  useEffect(() => {
    const moveSound = new Audio("/move-piece.mp3");
    let retry: number | undefined;

    function connect() {
      const ws = new WebSocket("ws://localhost:8080");
      socket.current = ws;
      let lastFen: string | undefined;

      ws.onopen = () => {
        if (socket.current === ws) ws.send(JSON.stringify({ type: "hello" }));
      };

      ws.onmessage = (event) => {
        if (socket.current !== ws) return;
        const message: StateUpdate = JSON.parse(event.data);
        if (message.type !== "state_update") return;

        setGame((prev) => ({
          boardState: message.state,
          scoreState: {
            current: message.scores,
            previous: prev?.scoreState.current ?? null,
          },
        }));

        if (lastFen && lastFen !== message.state.fen) {
          moveSound.currentTime = 0;
          moveSound.play().catch(() => {});
        }
        lastFen = message.state.fen;
      };

      ws.onclose = () => {
        if (socket.current !== ws) return;
        socket.current = null;
        setGame(null);
        retry = window.setTimeout(connect, 1000);
      };
    }

    connect();
    return () => {
      window.clearTimeout(retry);
      socket.current?.close();
      socket.current = null;
    };
  }, []);

  const play = () => {
    if (socket.current?.readyState === WebSocket.OPEN) {
      socket.current.send(JSON.stringify({ type: "start_game" }));
    }
  };

  const pause = () => {
    if (socket.current?.readyState === WebSocket.OPEN) {
      socket.current.send(JSON.stringify({ type: "pause_game" }));
    }
  };

  const reset = () => {
    if (socket.current?.readyState === WebSocket.OPEN) {
      socket.current.send(JSON.stringify({ type: "reset" }));
    }
  };

  return { game, play, pause, reset };
}
