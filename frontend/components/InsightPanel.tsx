"use client";

import { CoachingInsight } from "@/lib/types";

type InsightPanelProps = {
  insight: CoachingInsight | null;
  refreshing: boolean;
  onRefresh: () => Promise<void>;
};

export function InsightPanel({ insight, refreshing, onRefresh }: InsightPanelProps) {
  return (
    <section className="rounded-2xl border border-gold/30 bg-black/35 p-5 shadow-velvet backdrop-blur-sm">
      <div className="mb-4 flex items-center justify-between gap-3">
        <h2 className="font-serif text-xl text-parchment">AI Coaching</h2>
        <button
          type="button"
          onClick={onRefresh}
          disabled={refreshing}
          className="rounded-full border border-gold/45 px-3 py-1 text-xs uppercase tracking-[0.16em] text-gold transition hover:bg-gold/15 disabled:cursor-not-allowed disabled:opacity-50"
        >
          {refreshing ? "Refreshing..." : "Refresh"}
        </button>
      </div>
      {!insight && (
        <p className="text-sm text-parchment/70">
          Generate insight after running analysis. The coach summarizes recurring weaknesses and a weekly plan.
        </p>
      )}
      {insight && (
        <div className="space-y-4 text-sm text-parchment/85">
          <p className="leading-relaxed">{insight.summary}</p>
          <div className="rounded-xl border border-parchment/10 bg-black/35 p-3">
            <p className="mb-2 text-xs uppercase tracking-[0.16em] text-gold/85">Training Plan</p>
            {insight.training_plan.split("\n").map((line) => (
              <p key={line} className="mb-1 last:mb-0">
                {line}
              </p>
            ))}
          </div>
        </div>
      )}
    </section>
  );
}

