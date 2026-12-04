# Western medieval natal (Zoller) — claims index + checker report

Round 1 ingestion, 2026-12-04. Source preserved verbatim locally at
`inbox/western--zoller-medieval-natal.md` (1.4 MB, 8,436 lines,
sha256 386cfbe5…). **The full corpus is NOT pushed to GitHub** —
it is course material; git carries derived definitions, tables and
rule-ID citations only. Push the full text only on Arshad's explicit
rights confirmation.

Source self-description (§1.1): project-provided Markdown RAG
reference (27-10-2026) restructured from the Zoller course corpus;
rule identifiers retained; "no fresh astronomical calculations";
historical teachings, "not empirical medical, scientific, social,
or legal evidence." Checker treats it accordingly: TEXT claims are
verified against the MD's own tables/examples; ASTRO claims are
recomputed; RULE claims recorded, never scored by ephemeris.

## Census (computed, not estimated)

- 3,512 unique rule IDs, 20 prefixes: PLA 475, LIFE 300, HOU 274,
  SPIR 217, RANK 213, DIR 210, DEL 197, FIN 170, MED 163, ZOD 159,
  TRAN 143, ALM 141, RET 139, MAR 126, TIME 118, LOT 101, PROF 86,
  CHILD 34, BAS 27, PRED 221.
- 24 chapters (§1–§24), 295 subsections, 16 SOURCE_TABLEs,
  5 PROJECT_CONVENTIONs (§3.1).

## Chapter map → Birdye layer

| Ch | Topic | Engine status |
|---|---|---|
| §3 | Calculation contract (Swiss, tropical, Alcabitius) | **Implemented** (engine/medieval.py) |
| §6 | Zodiac, dignities, terms, decans | **Implemented** (data.json + dignities) |
| §7 | Houses, local determination | Topics + Alcabitius/Whole-Sign in engine; judgment RULEs indexed |
| §8 | Planets, aspects, orbs, joys | Orbs/moiety + joys implemented; natures RULE-indexed |
| §9 | Delineation method | RULE — workflow recorded, not automated |
| §10 | Hyleg/Alcocoden/years | Years table implemented; hyleg procedure RULE-indexed (method-specific) |
| §11–13 | Rank, profession, finances | RULE-indexed (significator procedures) |
| §14 | Almutem Figuris | Scoring implemented (almuten of degree); 5-place procedure RULE |
| §15 | Lots | **Implemented** (Fortune/Spirit/Faith/Hyleg formulas + worked example gate) |
| §16 | Triplicity time division | Triplicity order implemented |
| §17–20 | Transits, progressions, profections, firdaria, returns, directions | Profections + firdaria **implemented**; returns/directions indexed (directions need RA/OA engine — next round) |
| §21–24 | Marriage, children, medical, spiritual | RULE-indexed; medical/spiritual never scored as empirical |

## Checker verdicts (this round)

- **VERIFIED (TEXT, table in source):** sign element/mode/gender
  (ZOD-0042), domicile rulers (ZOD-0055), exaltation signs+degrees
  (ZOD-0077), Dorothean triplicities (ZOD-0098), Egyptian terms
  (ZOD-0111, each sign sums 30°), dignity points 5/4/3/2/1
  (HOU-0171 et al., cross-checked by worked almutens DEL-0057,
  DEL-0179), planetary years (LIFE-0189), orbs (PLA-0033..39),
  joys (PLA-0463..69), house topics (HOU-0057..76), firdaria
  sequences (TIME-0101..05, sums 75), lots formulas
  (LOT-0019/20/27/28/30/31 + worked example LOT-0015 recomputed).
- **PARTIAL:** Chaldean faces — Figure 5D absent; sequence
  reconstructed, matches 6/6 worked examples in text. Promote on
  Figure 5D. Novenaria/duodecimae tables present (ZOD-0140/0145)
  — encoded as rules, not yet engine functions.
- **CONFLICTS:** WZ-C1..C5 in data.json (exaltation degree vs sign;
  decan table missing; Alcabitius vs Placidus default; Bonatti
  terminology; Usul exaltation variants cross-system X5).
- **UNVERIFIED / indexed only:** all delineation/prediction RULEs
  (3,512 IDs). They remain searchable in the preserved MD by ID;
  Birdye does not re-assert them as facts.
- **REFUTED:** none. No ASTRO claim in the extracted set failed
  recompute. (Fortune example: 342°39′ + (341°17′−304°46′) =
  19°10′ Aries ✓.)

## What Arshad should check

1. Figure 5D decan table — supply it to promote faces to VERIFIED.
2. Rights call: push full MD to git, or keep definitions-only?
3. Default houses for Birdye natal: Alcabitius (Zoller) going
   forward, Placidus kept as labelled alternative?
