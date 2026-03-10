"use client";

import { UserAnalytics } from "@/lib/types";

type DashboardCardsProps = {
  analytics: UserAnalytics | null;
};

function Card({ title, value, subtitle }: { title: string; value: string; subtitle: string }) {
  return (
    <article className="rounded-2xl border border-gold/25 bg-gradient-to-b from-white/5 to-transparent p-4">
      <p className="text-xs uppercase tracking-[0.2em] text-gold/80">{title}</p>
      <p className="mt-2 font-serif text-3xl text-parchment">{value}</p>
      <p className="mt-1 text-xs text-parchment/60">{subtitle}</p>
    </article>
  );
}

export function DashboardCards({ analytics }: DashboardCardsProps) {
  if (!analytics) {
    return (
      <section className="rounded-2xl border border-gold/30 bg-black/35 p-5 shadow-velvet backdrop-blur-sm">
        <h2 className="font-serif text-xl text-parchment">Performance Ledger</h2>
        <p className="mt-2 text-sm text-parchment/70">
          Run analysis on at least one game to unlock metrics.
        </p>
      </section>
    );
  }

  const recentTrend =
    analytics.trend.length > 0 ? analytics.trend[analytics.trend.length - 1].accuracy.toFixed(1) : "0.0";

  return (
    <section className="rounded-2xl border border-gold/30 bg-black/35 p-5 shadow-velvet backdrop-blur-sm">
      <h2 className="mb-4 font-serif text-xl text-parchment">Performance Ledger</h2>
      <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">
        <Card
          title="Games Analyzed"
          value={String(analytics.games_analyzed)}
          subtitle="Total engine-reviewed games"
        />
        <Card
          title="Average Accuracy"
          value={`${analytics.average_accuracy.toFixed(1)}%`}
          subtitle={`Weekly latest: ${recentTrend}%`}
        />
        <Card
          title="Blunders / Game"
          value={analytics.average_blunders.toFixed(2)}
          subtitle="Average severe mistakes"
        />
        <Card
          title="Weakest Phase"
          value={analytics.weakest_phase}
          subtitle="Primary training priority"
        />
      </div>
    </section>
  );
}

