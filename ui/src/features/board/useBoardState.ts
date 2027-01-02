import { useEffect, useRef, useState } from "react";
import data from "@shared/board_state.json";
import type { ScoreState, StateUpdate } from "./types";

export function useBoardState() {
  const [boardState, setBoardState] = useState(data);
  const [scoreState, setScoreState] = useState<ScoreState>({
    current: [0, 0],
    previous: null,
  });
  const socket = useRef<WebSocket | null>(null);

  useEffect(() => {
    const ws = new WebSocket("ws://localhost:8080");
    const moveSound = new Audio("/move-piece.mp3");

    socket.current = ws;

    ws.onmessage = (event) => {
      const message: StateUpdate = JSON.parse(event.data);

      if (message.type === "state_update") {
        setBoardState(message.state);
        setScoreState((prev) => ({
          current: message.scores,
          previous: prev.current,
        }));

        moveSound.currentTime = 0;
        moveSound.play().catch(() => {});
      }
    };

    return () => {
      socket.current = null;
      ws.close();
    };
  }, []);

  const play = () => {
    if (socket.current?.readyState === WebSocket.OPEN) {
      socket.current.send(JSON.stringify({ type: "start_game" }));
    }
  };

  return { boardState, scoreState, play };
}
