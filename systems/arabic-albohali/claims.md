# Arabic (Albohali) — claims index + checker report

Round 4 ingestion, 2026-12-04. Full text pushed verbatim to
`inbox/arabic--albohali-judgments-of-nativities.md` (277 KB,
2,826 lines, sha256 b20dc8f1…). No images/tables in source.

Source: Abu Ali al-Khayyat (9th c.), Heller Latin 1546, Holden
English, Project Markdown 27-10-2026. 50 chapters + Masha'allah
Book of Nativities appendix (separately attributed in source).
Provenance PARTIAL; checksum discrepancy AA-C1 recorded in source.

## Why this round matters

This is the **primary Abu Ali text behind Zoller §10** (Bonatti's
handling of Abu Ali, LIFE-0157..0250). Birdye now holds both the
source procedure and the medieval reception — comparable line by
line instead of trusting the chain.

## Checker verdicts

- **VERIFIED (procedure extracted + implemented):** hyleg order by
  sect with eligibility (angle/succedent, gender sign/quarter for
  luminaries, dignity-lord aspect required) ch.2; alcochoden =
  aspecting dignity lord, most dignities + closest, with Sun/Moon
  self-exceptions ch.3; years tiers by house class + conversions
  (oriental/peregrine/retrograde/combust, nodes ±¼) ch.3;
  addition/subtraction of lesser years by aspect ch.4. Engine:
  `engine/longevity.py`, gates `tests/test_longevity.py`.
- **PARTIAL / labelled borrowing (AA-C2):** Albohali gives tiers
  without numbers; engine supplies values from Zoller/Valens
  years tables. Aspect = Ptolemaic within moiety (Zoller orbs);
  oriental/combust conventions labelled in code.
- **Indexed RULE:** ch.5–50 topic judgments + Masha'allah appendix
  (rearing/weaning procedure §4.1 is itself an ordered triplicity-
  lord decision chain — candidate for next engine step).
- **REFUTED:** none. Zoller §10 summary vs Albohali ch.2–4:
  consistent on order/eligibility/tiers in spot comparison;
  full line-by-line diff owed (recorded as next checker task).
