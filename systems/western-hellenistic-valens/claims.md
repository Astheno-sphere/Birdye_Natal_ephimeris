# Western Hellenistic (Valens) — claims index + checker report

Round 2 ingestion, 2026-12-04. Full text pushed verbatim to
`inbox/western--valens-anthologies-riley.md` (1.5 MB, 12,660 lines,
sha256 d362ffd8…) per Arshad's full-text instruction. Figures are
127 FIG text records in the source (no image files exist in the MD);
20 TABLE_RECORDS.

Source: Vettius Valens, Anthologies (2nd c. CE), Riley translation,
Griscti annotations inline. Books 1–10 mapped to chapters §1–§10
plus front matter §0 with scope/limitations and restored words list.

## Checker verdicts (this round)

- **VERIFIED cross-system:** minor periods Table 4.1 (Saturn 30,
  Jupiter 12, Mars 15, Venus 8, Mercury 20, Sun 19, Moon 25) =
  Zoller minor years LIFE-0189, 7/7. Terms §1.3 = Zoller Egyptian
  terms in 11/12 signs (parsed from full text, spans tile 30°).
- **VERIFIED (recomputed):** distribution days 17P/6 (§4.3.1,
  Saturn 85); fourths total 32y3m (§4.1); zodiacal releasing
  Table 4.2 groups 1 (180 months) and 3 (240 months with loosing
  of the bond to Sagittarius) reproduce exactly in engine.
- **CONFLICTS:** X6 Libra terms (Valens Mercury 5/Jupiter 8/Mars 4
  vs Zoller 8/7/2); X7 Venus major years 84 (§4.6 arithmetic,
  annotation flags usual 82) vs Zoller 82; VH-C1 lot-formula
  editor convention (§0.2.1) recorded as convention, not universal.
- **Indexed, not yet engine:** length-of-life/apheta procedures
  (§3, §7 rising times need oblique ascensions — next engine step),
  critical periods (§5), transits/contacts (§6), tables (§8),
  advanced methods (§9), 5th-c. addition (§10). All searchable by
  section in the pushed full text.
- **REFUTED:** none.

## Engine

`engine/hellenistic.py`: distribution_days, zodiacal_releasing
(L1/L2 with loosing of bond), subperiods_of. Gates:
`tests/test_hellenistic.py`. Language note: Python stays the engine
(Swiss bindings); Rust permitted by Arshad for future perf-critical
sweeps (directions, L3/L4 releasing) — not needed yet.
