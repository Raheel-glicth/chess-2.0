"use client";

type UploadPanelProps = {
  pgnText: string;
  setPgnText: (value: string) => void;
  importing: boolean;
  onImport: () => Promise<void>;
};

const starterPgn = `[Event "Training Match"]
[Site "Online"]
[Date "2026.03.01"]
[Round "-"]
[White "You"]
[Black "Opponent"]
[Result "1-0"]
[ECO "C50"]
[Opening "Italian Game"]

1. e4 e5 2. Nf3 Nc6 3. Bc4 Bc5 4. c3 Nf6 5. d3 d6 6. O-O O-O 7. Re1 a6 8. Bb3 Ba7
9. h3 h6 10. Nbd2 Re8 11. Nf1 Be6 12. Bc2 d5 13. exd5 Bxd5 14. Ng3 Qd7 15. Be3
Bxe3 16. Rxe3 Rad8 17. Qe2 Qd6 18. Nf5 Qd7 19. g4 Re6 20. Re1 Rde8 21. N3h4 Nh7
22. f4 exf4 23. Rxe6 Rxe6 24. Qf2 g5 25. Nf3 Nf8 26. Rxe6 Qxe6 27. Bb3 Bxb3
28. axb3 Ng6 29. Nxh6+ Kg7 30. Nf5+ Kf6 31. Qc5 Nce5 32. N3d4 Qd7 33. Qa7 c5
34. Qb6+ Nc6 35. Qxc5 Nxd4 36. cxd4 f3 37. d5 Nf4 38. Qd4+ Kg6 39. Qg7# 1-0`;

export function UploadPanel({ pgnText, setPgnText, importing, onImport }: UploadPanelProps) {
  return (
    <section className="rounded-2xl border border-gold/30 bg-black/35 p-5 shadow-velvet backdrop-blur-sm">
      <div className="mb-4 flex items-center justify-between gap-3">
        <h2 className="font-serif text-xl text-parchment">Import PGN Archive</h2>
        <button
          type="button"
          onClick={() => setPgnText(starterPgn)}
          className="rounded-full border border-gold/40 px-3 py-1 text-xs uppercase tracking-[0.18em] text-gold transition hover:bg-gold/15"
        >
          Load Sample
        </button>
      </div>
      <textarea
        value={pgnText}
        onChange={(event) => setPgnText(event.target.value)}
        className="h-52 w-full rounded-xl border border-parchment/20 bg-black/40 p-4 font-mono text-sm text-parchment/90 outline-none transition focus:border-gold/65"
        placeholder="Paste one or more PGN games..."
      />
      <div className="mt-4 flex justify-end">
        <button
          type="button"
          onClick={onImport}
          disabled={importing}
          className="rounded-full bg-gradient-to-r from-[#a97a3d] to-[#d4b174] px-5 py-2 text-sm font-semibold text-black transition hover:brightness-105 disabled:cursor-not-allowed disabled:opacity-55"
        >
          {importing ? "Importing..." : "Import Games"}
        </button>
      </div>
    </section>
  );
}

