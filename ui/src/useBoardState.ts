import { useEffect, useState } from "react";
import data from "@shared/board_state.json";

type BoardState = {
  fen: string;
};

export function useBoardState() {
  const [boardState, setBoardState] = useState<BoardState>(data);

  useEffect(() => {
    const ws = new WebSocket("ws://localhost:8080");
    const moveSound = new Audio("/public/move-piece.mp3");

    moveSound.volume = 0.5;

    ws.onmessage = (event) => {
      const message = JSON.parse(event.data);

      if (message.type === "state_update") {
        setBoardState(message.state);
        console.log(message.state);

        moveSound.currentTime = 0;
        moveSound.play().catch(() => {});
      }
    };

    return () => ws.close();
  }, []);

  return boardState;
}
