"use client";

import { useMemo, useState } from "react";
import { Chess } from "chess.js";
import { Chessboard } from "react-chessboard";

import { Puzzle } from "@/lib/types";

type PuzzleStudioProps = {
  puzzles: Puzzle[];
};

export function PuzzleStudio({ puzzles }: PuzzleStudioProps) {
  const [index, setIndex] = useState(0);
  const [candidateMove, setCandidateMove] = useState("");
  const [result, setResult] = useState<"idle" | "correct" | "incorrect">("idle");

  const puzzle = puzzles[index] || null;
  const board = useMemo(() => {
    const chess = new Chess();
    if (puzzle) {
      chess.load(puzzle.fen);
    }
    return chess;
  }, [puzzle]);

  function checkMove() {
    if (!puzzle) {
      return;
    }
    setResult(candidateMove.trim().toLowerCase() === puzzle.best_move.toLowerCase() ? "correct" : "incorrect");
  }

  return (
    <section className="rounded-2xl border border-gold/30 bg-black/35 p-5 shadow-velvet backdrop-blur-sm">
      <div className="mb-4 flex items-center justify-between">
        <h2 className="font-serif text-xl text-parchment">Puzzle Atelier</h2>
        {puzzle && (
          <div className="text-xs uppercase tracking-[0.14em] text-gold/85">
            {index + 1} / {puzzles.length} • {puzzle.theme}
          </div>
        )}
      </div>

      {!puzzle && (
        <p className="text-sm text-parchment/70">
          Personalized puzzles will appear once you analyze games with mistakes or blunders.
        </p>
      )}

      {puzzle && (
        <div className="grid gap-4 lg:grid-cols-[1fr_260px]">
          <Chessboard
            options={{
              position: board.fen(),
              darkSquareStyle: { backgroundColor: "#5b3a28" },
              lightSquareStyle: { backgroundColor: "#eadfc4" },
              allowDrawingArrows: true
            }}
          />
          <div className="space-y-3">
            <div className="rounded-xl border border-parchment/15 bg-black/35 p-3">
              <p className="text-xs uppercase tracking-[0.16em] text-gold/80">Challenge</p>
              <p className="mt-2 text-sm text-parchment/85">
                Find the best move for {puzzle.side_to_move === "w" ? "White" : "Black"}.
              </p>
              <p className="mt-1 text-xs text-parchment/60">
                Enter UCI move format, for example: <span className="font-mono">e2e4</span>
              </p>
            </div>
            <input
              value={candidateMove}
              onChange={(event) => setCandidateMove(event.target.value)}
              className="w-full rounded-lg border border-parchment/25 bg-black/45 px-3 py-2 font-mono text-sm text-parchment outline-none focus:border-gold/60"
              placeholder="Best move..."
            />
            <button
              type="button"
              onClick={checkMove}
              className="w-full rounded-full bg-gradient-to-r from-[#a97a3d] to-[#d4b174] px-4 py-2 text-sm font-semibold text-black transition hover:brightness-105"
            >
              Check Move
            </button>
            {result === "correct" && <p className="text-sm text-emerald-300">Correct. Strong tactical vision.</p>}
            {result === "incorrect" && (
              <p className="text-sm text-rose-300">Not best. Engine move: {puzzle.best_move}</p>
            )}
            <div className="flex gap-2">
              <button
                type="button"
                disabled={index <= 0}
                onClick={() => {
                  setIndex((current) => Math.max(0, current - 1));
                  setCandidateMove("");
                  setResult("idle");
                }}
                className="flex-1 rounded-full border border-gold/40 px-3 py-2 text-xs uppercase tracking-[0.16em] text-gold disabled:opacity-40"
              >
                Prev
              </button>
              <button
                type="button"
                disabled={index >= puzzles.length - 1}
                onClick={() => {
                  setIndex((current) => Math.min(puzzles.length - 1, current + 1));
                  setCandidateMove("");
                  setResult("idle");
                }}
                className="flex-1 rounded-full border border-gold/40 px-3 py-2 text-xs uppercase tracking-[0.16em] text-gold disabled:opacity-40"
              >
                Next
              </button>
            </div>
          </div>
        </div>
      )}
    </section>
  );
}
