# Islamic lunar mansions — first migrated system

Migrated 2026-12-04 from the moon-mansions project
(`~/workspace/moon-mansions/`, built 2026-10-31 → 2026-11-11).
This folder is the worked example every other system must match.

## Contents

- `mansions.json` — canonical dataset v0.1 (132 KB): 28 mansions,
  boundaries (360/28 = 12°51′25.714″), anchor stars, Ibn 'Arabi
  letters/divine names (abjad checksum 5995), Buni letters/judgments
  (Shams ch.2, verified), Usul sections/angels/numbers, Picatrix
  purposes + Agrippa images, rules R1–R6, conflicts C1–C30,
  methods M1–M3, transmission chain.

## Verification state (honest)

- **VERIFIED:** 28 Buni letters + judgments (Shams ch.2);
  counterpart n+14; Usul four sections ×7; luminous/dark sets
  (two different 14s — C22, kept separate); planetary-hour
  arithmetic (period-7, worked example Molde 2026-11-11);
  ephemeris (Swiss, arcsecond).
- **PARTIAL:** Ibn 'Arabi sequence (secondary transcription,
  primary Futuhat check pending); star IDs m9/m21/m23 variants.
- **MISSING (null, never invented):** per-mansion angels/khuddam
  (section angels only), muqatta'at mapping, incenses m5–m28,
  99-names mapping, Biruni primary, anwa' corpus.
- **CONFLICTS:** C1–C30 in dataset `meta.conflicts` — displayed,
  not resolved by fiat.

## Checker gates for this system

- 28 sectors tile 360° exactly; abjad sums to 5995 (both orders).
- `engine.mansions.mansion_of(longitude)` matches dataset boundaries.
- Live Moon classification (tropical M1 default).

Next extraction targets (from SOURCES.md): Liber Lunae angels
(Sloane MS 3826), Picatrix Bk II incenses/materials, Biruni Tafhim.
