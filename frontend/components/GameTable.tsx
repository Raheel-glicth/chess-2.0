"use client";

import { Game } from "@/lib/types";

type GameTableProps = {
  games: Game[];
  activeGameId: string | null;
  onAnalyze: (game: Game) => Promise<void>;
};

export function GameTable({ games, activeGameId, onAnalyze }: GameTableProps) {
  return (
    <section className="rounded-2xl border border-gold/30 bg-black/35 p-5 shadow-velvet backdrop-blur-sm">
      <h2 className="mb-3 font-serif text-xl text-parchment">Imported Games</h2>
      <div className="overflow-x-auto">
        <table className="w-full text-left text-sm text-parchment/80">
          <thead>
            <tr className="border-b border-gold/20 text-xs uppercase tracking-[0.16em] text-gold/85">
              <th className="px-2 py-2">Players</th>
              <th className="px-2 py-2">Opening</th>
              <th className="px-2 py-2">Result</th>
              <th className="px-2 py-2">Date</th>
              <th className="px-2 py-2">Action</th>
            </tr>
          </thead>
          <tbody>
            {games.length === 0 && (
              <tr>
                <td colSpan={5} className="px-2 py-5 text-parchment/55">
                  No games yet. Import PGN to begin analysis.
                </td>
              </tr>
            )}
            {games.map((game) => (
              <tr key={game.id} className="border-b border-white/5">
                <td className="px-2 py-3">{game.white} vs {game.black}</td>
                <td className="px-2 py-3">{game.opening}</td>
                <td className="px-2 py-3">{game.result}</td>
                <td className="px-2 py-3">{new Date(game.created_at).toLocaleDateString()}</td>
                <td className="px-2 py-3">
                  <button
                    type="button"
                    onClick={() => onAnalyze(game)}
                    disabled={activeGameId === game.id}
                    className="rounded-full border border-gold/40 px-3 py-1 text-xs uppercase tracking-[0.12em] text-gold transition hover:bg-gold/15 disabled:cursor-not-allowed disabled:opacity-50"
                  >
                    {activeGameId === game.id ? "Analyzing..." : "Analyze"}
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}

