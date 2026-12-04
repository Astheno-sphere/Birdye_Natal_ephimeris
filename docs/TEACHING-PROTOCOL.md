# Teaching Protocol — how Arshad's MDs become Birdye data

Arshad teaches. Nordlys refines. Neither overwrites the other.

## Arshad's side (30 seconds per MD)

Drop a file in `inbox/` named `<system>--<source>.md`, e.g.
`vedic--nakshatra-basics.md`. Include where possible:
- the system and source (book/article/teacher + date)
- the claims in your words (copy/paste is fine — provenance noted)
- page/chapter loci if you have them (checker fills gaps, slowly)
- what you want checked vs what you assert as the tradition's rule

No formatting burden. Messy is fine; unsourced is flagged, not rejected.

## Nordlys's side (per MD, one round)

1. Preserve original in `inbox/` (never edited, never deleted).
2. Refined copy in `systems/<slug>/claims.md` — structure, headings,
   claim numbering. Wording changes shown as edits, not silent.
3. Checker pipeline (docs/TRUTH-CHECKER.md) → tier per claim.
4. `data.json` emitted for VERIFIED/PARTIAL only; conflicts → C/X registry.
5. `edges.json` proposed for cross-system links (Arshad approves
   EQUIVALENT claims; DERIVED needs dated chain).
6. Tests added (sector counts, checksums, known-sky cases).
7. Report back: passed / failed / missing / next extraction target.
   One P0 named. No new viz ring until gates pass.

## Approvals that stay Arshad's

- Anything public under his name (posts, releases).
- EQUIVALENT edges between systems (interpretive identity claims).
- Promoting a PARTIAL (secondary) claim to VERIFIED without primary.
- Choosing defaults (tropical-first vs sidereal-first, ayanamsa).

Everything else (branches, checker runs, data emission, tests,
pushes to branches) runs autonomously per standing instruction
2026-11-13. Runtime approval cards still need his tap — a timed-out
card means the push did not happen, and Nordlys says so plainly.

## First teaching round (suggested order)

1. Vedic nakshatra basics (unlocks X1 three-way 28-fold comparison)
2. Chinese xiu list (completes X1)
3. Western house systems + aspects (natal mode)
4. Egyptian decans (epoch/precession stress test)

Islamic manazil is already migrated as the worked example —
`systems/islamic-manazil/` shows the target shape for every system.
