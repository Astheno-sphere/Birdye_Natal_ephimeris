# Western medieval natal — Zoller course corpus

Second migrated system (round 1, 2026-12-04). Source: Arshad-supplied
MD, preserved verbatim locally in `inbox/` (not pushed — course
material; git carries derived definitions with rule-ID citations).

- `data.json` — computable definitions: signs, rulers, exaltations,
  Dorothean triplicities, Egyptian terms, Chaldean faces (PARTIAL),
  dignity points, orbs, joys, house topics, planetary years,
  firdaria, profections, lots. Every block cites rule IDs.
- `claims.md` — chapter map + checker report (3,512 rules indexed).
- `edges.json` — cross-system links (Arabic parts, Chaldean order,
  exaltation conflict X5, firdaria~dasha unverified).

Engine: `engine/medieval.py` (dignities, almuten, sect, lots,
firdaria, profections) + Alcabitius houses in `engine/natal.py`.
Gates: `tests/test_medieval.py`.
