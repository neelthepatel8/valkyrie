export type Scores = [white: number, black: number];

export interface ScoreState {
  current: Scores;
  previous: Scores | null;
}

export interface StateUpdate {
  type: "state_update";
  state: { fen: string };
  scores: Scores;
}
