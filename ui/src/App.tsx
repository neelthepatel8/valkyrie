import React from "react";
import data from "@shared/board_state.json";
import {
  Chessboard,
  type ChessboardOptions,
  type PieceDataType,
} from "react-chessboard";

type BoardState = {
  fen: string;
};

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
  piece,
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

export default function App() {
  const boardState = data as BoardState;
  const chessboardOptions: ChessboardOptions = {
    position: boardState.fen,
    darkSquareStyle: { backgroundColor: "#739552" },
    lightSquareStyle: { backgroundColor: "#EBECD0" },
    boardStyle: { borderRadius: "5px" },
    squareRenderer: customSquareRenderer,
  };

  return (
    <div
      style={{
        display: "grid",
        placeItems: "center",
        height: "100dvh",
        width: "100%",
        backgroundColor: "#302E2B",
      }}
    >
      <div style={{ width: "min(90vw, 90dvh)" }}>
        <Chessboard options={chessboardOptions} />
      </div>
    </div>
  );
}
