# Greek (Ptolemy) — claims index + checker report

Round 5 ingestion, 2026-12-04 ("go deep — interconnectedness
drill"). Full text pushed verbatim to
`inbox/greek--ptolemy-tetrabiblos-robbins.md` (297 KB, 1,045 lines,
sha256 4accdaa1…). Robbins 1940 via Skyscript/Houlding; 4 books,
61 chapters, 4 tables. Provenance PARTIAL per MD §0 (collation
vs printed Robbins unverified).

## Interconnectedness results (recomputed, not asserted)

1. **Egyptian terms: Ptolemy = Zoller 12/12.** The primary witness
   confirms Zoller's table including Libra. **X6 narrowed:**
   Valens' Libra (Mercury 5/Jupiter 8/Mars 4) is the lone deviant
   against Ptolemy+Zoller (8/7/2). All three kept.
2. **Term totals = major years.** Egyptian table sums Jupiter 79,
   Venus 82, Mercury 76, Mars 66, Saturn 57 — exactly the major
   years in Zoller LIFE-0189 / Valens §4.6 (except Valens Venus
   84, X7). Ptolemy's own table preserves the same totals by
   design. The years system and terms system are one arithmetic.
3. **Chaldaean terms:** day totals recompute to Robbins' stated
   78/72/69/75/66. Night reversal (editor note) yields 75/69,
   not Robbins' stated 66/78 — **PT-C1**, source-flagged, kept.
4. **Triplicities:** Ptolemy I.18 has two rulers per triangle;
   Dorothean (Zoller) adds participating rulers. Variant, X10.
5. **X8 Fortune formula conflict:** Ptolemy III.10 uses the day
   formula at night too; every later system here reverses.
   Engine labels `part_of_fortune_ptolemy` separately.
6. **X9 Prorogator order:** Ptolemy's middle step (planet with
   most dominations) vs Albohali's (ASC/PoF/syzygy points).
   Longevity engine currently implements Albohali; Ptolemaic
   variant recorded, implementation owed.
7. **Directions:** III.10 equinoctial-times method with worked
   example (46/58/70/64) — interpolation implemented + gated;
   full RA/OA direction engine is the next build (Rust candidate).

## Verdicts

- VERIFIED: three term tables tile 30°/sign, 360 total; totals
  above; exaltation signs I.19 = Zoller signs.
- PARTIAL: provenance/collation; IV.10 dual conclusions PT-C2.
- REFUTED: none (PT-C1 is a source-internal discrepancy, recorded).
