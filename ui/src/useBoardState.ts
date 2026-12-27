import { useEffect, useState } from "react";
import data from "@shared/board_state.json";

type BoardState = {
  fen: string;
};

export function useBoardState() {
  const [boardState, setBoardState] = useState<BoardState>(data);

  useEffect(() => {
    const ws = new WebSocket("ws://localhost:8080");

    ws.onopen = () => console.log("WebSocket connected");
    ws.onerror = (error) => console.error("WebSocket error", error);
    ws.onclose = () => console.log("WebSocket disconnected");

    ws.onmessage = (event) => {
      console.log("Received:", event.data);

      const message = JSON.parse(event.data);

      if (message.type === "state_update") {
        setBoardState(message.state);
      }
    };

    return () => ws.close();
  }, []);

  return boardState;
}
