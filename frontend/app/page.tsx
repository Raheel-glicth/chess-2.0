"use client";

import { useCallback, useEffect, useMemo, useState } from "react";

import { DashboardCards } from "@/components/DashboardCards";
import { GameTable } from "@/components/GameTable";
import { InsightPanel } from "@/components/InsightPanel";
import { PuzzleStudio } from "@/components/PuzzleStudio";
import { UploadPanel } from "@/components/UploadPanel";
import { getAnalytics, getGames, getInsights, getPuzzles, importPgn, refreshInsight, runAnalysis } from "@/lib/api";
import { CoachingInsight, Game, Puzzle, UserAnalytics } from "@/lib/types";

export default function HomePage() {
  const [userId, setUserId] = useState("demo-player");
  const [displayName, setDisplayName] = useState("Club Member");
  const [pgnText, setPgnText] = useState("");
  const [games, setGames] = useState<Game[]>([]);
  const [puzzles, setPuzzles] = useState<Puzzle[]>([]);
  const [insight, setInsight] = useState<CoachingInsight | null>(null);
  const [analytics, setAnalytics] = useState<UserAnalytics | null>(null);
  const [importing, setImporting] = useState(false);
  const [analyzingGameId, setAnalyzingGameId] = useState<string | null>(null);
  const [refreshingInsight, setRefreshingInsight] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [notice, setNotice] = useState<string | null>(null);

  const loadDashboard = useCallback(async () => {
    const [loadedGames, loadedPuzzles, loadedInsights] = await Promise.all([
      getGames(userId),
      getPuzzles(userId),
      getInsights(userId)
    ]);
    setGames(loadedGames);
    setPuzzles(loadedPuzzles);
    setInsight(loadedInsights[0] ?? null);
    try {
      const loadedAnalytics = await getAnalytics(userId);
      setAnalytics(loadedAnalytics);
    } catch {
      setAnalytics(null);
    }
  }, [userId]);

  useEffect(() => {
    loadDashboard().catch(() => {
      setError("Unable to connect to backend API. Start FastAPI server on port 8000.");
    });
  }, [loadDashboard]);

  const handleImport = useCallback(async () => {
    if (!pgnText.trim()) {
      setError("Add PGN content before importing.");
      return;
    }
    setError(null);
    setNotice(null);
    setImporting(true);
    try {
      const imported = await importPgn(userId, displayName, pgnText);
      await loadDashboard();
      setNotice(`Imported ${imported.imported} game(s).`);
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Import failed");
    } finally {
      setImporting(false);
    }
  }, [displayName, loadDashboard, pgnText, userId]);

  const handleAnalyze = useCallback(
    async (game: Game) => {
      setError(null);
      setNotice(null);
      setAnalyzingGameId(game.id);
      try {
        await runAnalysis(game.id, userId);
        await loadDashboard();
        setNotice(`Analysis completed for ${game.white} vs ${game.black}.`);
      } catch (cause) {
        setError(cause instanceof Error ? cause.message : "Analysis failed");
      } finally {
        setAnalyzingGameId(null);
      }
    },
    [loadDashboard, userId]
  );

  const handleRefreshInsight = useCallback(async () => {
    setRefreshingInsight(true);
    setError(null);
    setNotice(null);
    try {
      const newInsight = await refreshInsight(userId);
      setInsight(newInsight);
      setNotice("AI coaching insight updated.");
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Insight refresh failed");
    } finally {
      setRefreshingInsight(false);
    }
  }, [userId]);

  const greeting = useMemo(() => {
    const hour = new Date().getHours();
    if (hour < 12) return "Good morning";
    if (hour < 18) return "Good afternoon";
    return "Good evening";
  }, []);

  return (
    <main className="club-shell relative min-h-screen px-4 pb-12 pt-8 text-parchment sm:px-8">
      <div className="mx-auto max-w-7xl space-y-5">
        <header className="rounded-2xl border border-gold/40 bg-gradient-to-r from-black/45 to-[#2a1a11]/45 p-6 shadow-velvet">
          <p className="text-xs uppercase tracking-[0.24em] text-gold/90">Private Chess Club</p>
          <h1 className="mt-2 text-3xl sm:text-4xl">{greeting}, {displayName}</h1>
          <p className="mt-2 max-w-3xl text-sm text-parchment/75">
            Upload PGN archives, run deep analysis, and train with personalized tactical puzzles.
          </p>
          <div className="mt-4 grid gap-3 sm:grid-cols-2">
            <label className="text-xs uppercase tracking-[0.14em] text-gold/80">
              User ID
              <input
                value={userId}
                onChange={(event) => setUserId(event.target.value)}
                className="mt-1 w-full rounded-lg border border-parchment/25 bg-black/50 px-3 py-2 text-sm uppercase tracking-[0.08em] text-parchment outline-none focus:border-gold/65"
              />
            </label>
            <label className="text-xs uppercase tracking-[0.14em] text-gold/80">
              Display Name
              <input
                value={displayName}
                onChange={(event) => setDisplayName(event.target.value)}
                className="mt-1 w-full rounded-lg border border-parchment/25 bg-black/50 px-3 py-2 text-sm text-parchment outline-none focus:border-gold/65"
              />
            </label>
          </div>
        </header>

        {error && (
          <div className="rounded-xl border border-rose-400/45 bg-rose-900/25 px-4 py-3 text-sm text-rose-200">
            {error}
          </div>
        )}
        {notice && (
          <div className="rounded-xl border border-emerald-400/45 bg-emerald-900/20 px-4 py-3 text-sm text-emerald-200">
            {notice}
          </div>
        )}

        <DashboardCards analytics={analytics} />
        <UploadPanel pgnText={pgnText} setPgnText={setPgnText} importing={importing} onImport={handleImport} />
        <GameTable games={games} activeGameId={analyzingGameId} onAnalyze={handleAnalyze} />
        <div className="grid gap-5 xl:grid-cols-2">
          <InsightPanel insight={insight} refreshing={refreshingInsight} onRefresh={handleRefreshInsight} />
          <PuzzleStudio puzzles={puzzles} />
        </div>
      </div>
    </main>
  );
}

