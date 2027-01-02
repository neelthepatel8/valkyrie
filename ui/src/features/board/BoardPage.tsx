import React, { useState } from "react";
import { Button } from "@/components/Button/Button";
import { EvaluationBar } from "./EvaluationBar";
import {
  Chessboard,
  type ChessboardOptions,
  type PieceDataType,
} from "react-chessboard";
import { useBoardState } from "./useBoardState";
import "./BoardPage.css";

type SquareRendererArgs = {
  piece: PieceDataType | null;
  square: string;
  children?: React.ReactNode;
};

const squareToIndex = (square: string) => {
  console.assert(
    square.length === 2,
    "Algebraic Square input to this function must be of length 2 but got: ",
    square.length,
    " for ",
    square,
  );

  const file = square.charCodeAt(0) - 97;
  const rank = parseInt(square.charAt(1), 10) - 1;

  return rank * 8 + file;
};

const customSquareRenderer = ({
  square,
  children,
}: SquareRendererArgs): React.JSX.Element => {
  return (
    <div
      style={{
        width: "100%",
        height: "100%",
        position: "relative",
      }}
    >
      {children}

      <span
        className="square-index"
        style={{
          position: "absolute",
          top: 2,
          right: 2,
          fontSize: "0.5rem",
        }}
      >
        {squareToIndex(square)}
      </span>
    </div>
  );
};

export function BoardPage() {
  const { boardState, scoreState, play } = useBoardState();
  const [showIndices, setShowIndices] = useState(true);
  const chessboardOptions: ChessboardOptions = {
    position: boardState.fen,
    darkSquareStyle: { backgroundColor: "#739552" },
    lightSquareStyle: { backgroundColor: "#EBECD0" },
    boardStyle: { borderRadius: "5px" },
    squareRenderer: customSquareRenderer,
  };

  return (
    <main className="board-page">
      <div className="board-panel" data-show-indices={showIndices}>
        <EvaluationBar {...scoreState} />
        <Chessboard options={chessboardOptions} />
        <div className="board-controls">
          <Button variant="play" fullWidth onClick={play}>
            ▶ Play Game
          </Button>
          <label>
            <input
              type="checkbox"
              checked={showIndices}
              onChange={(event) => setShowIndices(event.target.checked)}
            />
            Square indices
          </label>
        </div>
      </div>
    </main>
  );
}
