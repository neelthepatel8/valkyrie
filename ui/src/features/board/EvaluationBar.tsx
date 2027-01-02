import type { ScoreState } from "./types";

export function EvaluationBar({ current, previous }: ScoreState) {
  const [white, black] = current;

  const whitePercent = 50 + 45 * Math.tanh((white - black) / 4);

  const signed = (n: number) => (n > 0 ? `+${n}` : `${n}`);

  return (
    <div
      style={{
        position: "relative",
        backgroundColor: "#262626",
        borderRadius: "5px",
        overflow: "hidden",
        textAlign: "center",
        fontWeight: 600,
      }}
    >
      <div
        style={{
          position: "absolute",
          bottom: 0,
          width: "100%",
          height: `${whitePercent}%`,
          backgroundColor: "#FFFFFF",
          transition: "height 0.3s ease",
        }}
      />

      <div
        style={{
          position: "absolute",
          top: 8,
          width: "100%",
          color: "#FFFFFF",
          backgroundColor: "#262626",
        }}
      >
        {black}
        <div style={{ fontSize: "0.75rem" }}>
          {previous ? signed(black - previous[1]) : "—"}
        </div>
      </div>

      <div
        style={{
          position: "absolute",
          bottom: 8,
          width: "100%",
          color: "#262626",
          backgroundColor: "#FFFFFF",
        }}
      >
        {white}
        <div style={{ fontSize: "0.75rem" }}>
          {previous ? signed(white - previous[0]) : "—"}
        </div>
      </div>
    </div>
  );
}
