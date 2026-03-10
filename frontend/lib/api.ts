import {
  AnalysisResponse,
  CoachingInsight,
  Game,
  GameImportResponse,
  Puzzle,
  UserAnalytics
} from "@/lib/types";

const baseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000/api/v1";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${baseUrl}${path}`, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers || {})
    },
    cache: "no-store"
  });
  if (!response.ok) {
    const detail = await response.text();
    throw new Error(detail || "Request failed");
  }
  return (await response.json()) as T;
}

export function importPgn(userId: string, displayName: string, pgnText: string): Promise<GameImportResponse> {
  return request<GameImportResponse>("/games/import", {
    method: "POST",
    body: JSON.stringify({ user_id: userId, display_name: displayName, pgn_text: pgnText })
  });
}

export function getGames(userId: string): Promise<Game[]> {
  return request<Game[]>(`/games/${userId}`);
}

export function runAnalysis(gameId: string, userId: string): Promise<AnalysisResponse> {
  return request<AnalysisResponse>(`/analysis/${gameId}/run?user_id=${encodeURIComponent(userId)}`, {
    method: "POST"
  });
}

export function getPuzzles(userId: string): Promise<Puzzle[]> {
  return request<Puzzle[]>(`/puzzles/${userId}`);
}

export function getInsights(userId: string): Promise<CoachingInsight[]> {
  return request<CoachingInsight[]>(`/insights/${userId}`);
}

export function refreshInsight(userId: string): Promise<CoachingInsight> {
  return request<CoachingInsight>(`/insights/${userId}/refresh`, { method: "POST" });
}

export function getAnalytics(userId: string): Promise<UserAnalytics> {
  return request<UserAnalytics>(`/analytics/${userId}`);
}

