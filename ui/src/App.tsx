import { Chessboard, type ChessboardOptions } from 'react-chessboard';


export default function App() {
  const chessboardOptions: ChessboardOptions = {
    position: "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
    darkSquareStyle: { backgroundColor: '#739552' },
    lightSquareStyle: { backgroundColor: '#EBECD0' },
    boardStyle: { borderRadius: '5px' },
  };

  return (
    <div
      style={{
        display: 'grid',
        placeItems: 'center',
        height: '100dvh',
        width: '100%',
        backgroundColor: '#302E2B',
      }}
    >
      <div style={{ width: 'min(90vw, 90dvh)' }}>
        <Chessboard options={chessboardOptions} />
      </div>
    </div>
  );
}