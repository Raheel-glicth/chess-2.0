export type Game = {
  id: string;
  user_id: string;
  white: string;
  black: string;
  result: string;
  eco: string;
  opening: string;
  created_at: string;
};

export type GameImportResponse = {
  imported: number;
  games: Game[];
};

export type MoveAnalysis = {
  ply: number;
  san: string;
  fen: string;
  eval_before: number;
  eval_after: number;
  cp_loss: number;
  classification: string;
  phase: string;
};

export type AnalysisSummary = {
  game_id: string;
  accuracy: number;
  blunders: number;
  mistakes: number;
  inaccuracies: number;
  opening_score: number;
  middlegame_score: number;
  endgame_score: number;
  weakness_profile: string;
  generated_at: string;
};

export type AnalysisResponse = {
  summary: AnalysisSummary;
  moves: MoveAnalysis[];
};

export type Puzzle = {
  id: string;
  source_game_id: string;
  fen: string;
  side_to_move: string;
  best_move: string;
  theme: string;
  difficulty: string;
  status: string;
  created_at: string;
};

export type CoachingInsight = {
  id: string;
  user_id: string;
  summary: string;
  training_plan: string;
  created_at: string;
};

export type WeeklyPoint = {
  week: string;
  accuracy: number;
};

export type UserAnalytics = {
  games_analyzed: number;
  average_accuracy: number;
  average_blunders: number;
  weakest_phase: string;
  trend: WeeklyPoint[];
};

