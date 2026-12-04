# Systems Registry — bird-eye inventory

Every stream gets a row. Empty means *not yet taught*, not *unimportant*.
Accuracy tier is per-claim (see ARCHITECTURE §4); the row summarises
the system's current evidence state in Birdye, not its worth.

Status key: **MIGRATED** (data in repo, gates pass) · **REGISTERED**
(slot created, awaiting Arshad MD) · **TEACHING** (MD received, in checker)

| # | System (slug) | Core divisions | Zodiac / frame | Status | Evidence note |
|---|---|---|---|---|---|
| 1 | Islamic lunar mansions (`islamic-manazil`) | 28 manazil, huruf, planetary hours, jinn kings | Tropical (medieval conv.); sidereal toggle | **MIGRATED** | 28 mansions verified; Shams/Usul/Jawahir absorbed; C1–C30 open; angels/incenses partial |
| 2 | Vedic / Jyotisha (`vedic-jyotisha`) | 27 nakshatras (+Abhijit), 12 rashi, dasha, divisional charts | Sidereal (ayanamsa — which one is a conflict to record) | REGISTERED | Awaiting MD. Known LINK to #1 via Sindhind — needs dated chain, not assertion |
| 3 | Western medieval natal — Zoller (`western-medieval-zoller`) | 12 signs, dignities, houses, lots, firdaria, profections, directions | Tropical; Alcabitius + Whole Sign | **MIGRATED** (round 1, 2026-12-04) | 3,512 rules indexed; computable definitions in data.json; faces PARTIAL (Figure 5D missing); WZ-C1..C5 open |
| 3b | Western Hellenistic — Valens (`western-hellenistic-valens`) | 12 signs, terms, lots, distributions, zodiacal releasing | Tropical; whole-sign places | **MIGRATED** (round 2, 2026-12-04) | Full text in inbox/; minor periods = Zoller 7/7; X6 Libra terms, X7 Venus years open |
| 3c | Western Renaissance — Cardan (`western-renaissance-cardan`) | 243 aphorisms, 9 chapters | Tropical; aphorism corpus | **MIGRATED** (round 3, 2026-12-04) | Full text in inbox/; index contiguous; no numeric tables — presupposes Zoller/Valens definitions |
| 3d | Arabic — Albohali (`arabic-albohali`) | 50 chapters + Masha'allah appendix | Tropical; natal judgments | **MIGRATED** (round 4, 2026-12-04) | Full text in inbox/; hyleg/alcochoden/years implemented — primary source behind Zoller §10 |
| 3e | Greek — Ptolemy (`greek-ptolemy`) | 61 chapters, 3 term tables | Tropical; Tetrabiblos | **MIGRATED** (round 5, 2026-12-04) | Full text in inbox/; Egyptian terms = Zoller 12/12, totals = major years; X8/X9 conflicts vs later systems |
| 4 | Chinese (`chinese-xiu-bazi`) | 28 xiu, BaZi pillars, Zi Wei Dou Shu | Sidereal-ish / calendrical (to be pinned by MD) | REGISTERED | Awaiting MD. Xiu↔manazil↔nakshatra is the classic LINK test case |
| 5 | Egyptian decans (`egyptian-decans`) | 36 decans, decan faces | Sidereal (star-based, epoch-critical) | REGISTERED | Awaiting MD. Epoch/precession handling is the whole game here |
| 6 | Babylonian (`babylonian`) | 12-sign zodiac origin, GU text stars | — (historical layer) | REGISTERED | HIST claims mostly; feeds transmission timeline |
| 7 | Persian / Pahlavi (`persian-pahlavi`) | Electional chain (Dorotheus→Masha'allah→Sahl→Abenragel) | Tropical | REGISTERED | Partially in #1 transmission notes; needs own MD to promote |
| 8 | Hebrew / Sepher ha-Levanah (`hebrew-levanah`) | Liber Lunae mansions + angels | — | REGISTERED | Named in #1 SOURCES as highest-value angel source (Sloane MS 3826) |
| 9 | Mayan calendrical (`mayan-calendar`) | Tzolkin/Haab'/Long Count (non-positional) | Calendrical, not ecliptic | REGISTERED | Test of non-positional handling: must not be forced onto degree wheel |
| 10 | Modern psychological / Uranian (`modern-uranian`) | Midpoints, hypotheticals, harmonics | Tropical | REGISTERED | Hypothetical planets = RULE claims; ephemeris must not "verify" them |

## Interconnection hypotheses (UNVERIFIED until taught + checked)

These are *questions* for the checker, not facts in data:

- X1: 28-fold lunar divisions (manazil / nakshatras-28 / xiu) — common
  origin, borrowing, or convergence? Needs dated transmission evidence.
- X2: Sindhind (Brahmagupta) → Baghdad → Cordoba → Latin Picatrix chain
  (already in #1 notes; needs primary loci per hop).
- X3: Tropical vs sidereal divergence (~24° today) — same names,
  different sky. Every cross-system edge must state frame + epoch.
- X4: Planetary hours (Chaldean order) shared across Islamic, Hebrew,
  Latin systems — RULE consistency check, not sky truth.

## Adding a system

1. Arshad drops MD in `inbox/`.
2. Checker pipeline runs (docs/TRUTH-CHECKER.md).
3. `systems/<slug>/` created with claims.md + data.json + edges.json.
4. Row above updated; `data/systems.json` updated; tests added.
5. Viz ring/graph nodes appear only for VERIFIED/PARTIAL data.

Machine-readable version: `data/systems.json` (viz reads that, not this file).
