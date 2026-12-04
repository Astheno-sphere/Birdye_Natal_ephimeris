# Western Renaissance (Cardan) — claims index + checker report

Round 3 ingestion, 2026-12-04. Full text pushed verbatim to
`inbox/western--cardan-seven-segments.md` (198 KB, 1,725 lines,
sha256 e8c6c532…). No images or tables in source.

Source: Girolamo Cardano (1501–1576), Latin aphorisms; Henry Coley
English translation (1675); Valerie N. Livina edition (2006) with
editorial commentary appended to aphorisms; DOCX → Project Markdown
(27-10-2026). Provenance chain as recorded in MD §1.1 — **PARTIAL**:
not verified against the Latin/Coley/Livina originals; MD itself
states its recorded hashes are not verified checksums of the DOCX.

## Census (computed)

243 aphorisms, 9 chapters, numbering contiguous in every chapter:
ch1 General 23, ch2 Nativities 99, ch3 Revolutions 19,
ch4 Decumbitures 44, ch5 Elections 16, ch6 Eclipses 14,
ch7 Weather 12, ch8 Husbandry 8, ch9 General accidents 8.

## Checker verdicts

- **TEXT (indexed):** all 243 aphorisms indexed in data.json
  (chapter, number, heading gist, line in full text). Bodies mix
  Coley translation + Livina commentary (WC-C2) — gists from
  headings only, bodies stay in full text.
- **RULE:** aphorisms are judgment rules (natal, medical,
  elections, mundane). Recorded, never scored as empirical.
  Medical (decumbiture) aphorisms carry the same standing caution
  as Zoller §23.
- **ASTRO/computable:** none new. Source contains no numeric
  tables or formulas; it presupposes dignities, directions,
  revolutions — all already engine-defined via Zoller/Valens.
  No engine code added; nothing invented to fill the gap.
- **CONFLICTS:** WC-C1 title vs nine chapters (source-retained);
  WC-C2 commentary boundary.
- **REFUTED:** none.

## Cross-system position

Cardan (Renaissance Latin) sits downstream of the medieval corpus:
aphorisms cite dignities/directions by name without redefining
them — a consumer of the Zoller/Valens definition layer, useful
as a RULE test corpus once delineation automation exists.
