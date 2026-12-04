# Truth Checker — the source-checking agent

The checker answers one question per claim: *what kind of truth
could this have, and does the evidence support it?*

It never answers "is astrology true?" That question has no
computable form. These do:

## Claim types

| Type | Test | Pass looks like |
|---|---|---|
| **ASTRO** — astronomical | Recompute with L2; compare | "Moon in m16 at T" → longitude in sector |
| **TEXT** — textual | Open cited source at locus; compare verbatim | Shams ch.2 judgment matches transcription |
| **RULE** — tradition-internal | Record only; check internal consistency | AND-gate logic consistent within system |
| **LINK** — cross-system | Check both sides + transmission evidence | "nakshatra→manazil" needs dated source chain |
| **HIST** — historical | Primary/secondary scholarship, dated | Picatrix authorship → Fierro, not blog |

## Pipeline (per incoming MD)

```
inbox/<file>.md
  → 1. PRESERVE original verbatim (date, author, Arshad note)
  → 2. EXTRACT claims (numbered, quoted, locus required)
  → 3. CLASSIFY each claim (ASTRO / TEXT / RULE / LINK / HIST)
  → 4. VERIFY
       ASTRO → engine recompute (tolerance stated)
       TEXT  → source opened; page/chapter recorded
       RULE  → consistency vs system's own axioms
       LINK  → both endpoints + chain evidence
       HIST  → scholarship tier (primary > peer-reviewed > secondary)
  → 5. TIER each claim (VERIFIED/PARTIAL/CONFLICT/UNVERIFIED/REFUTED)
  → 6. REGISTER conflicts (C<n> in-system, X<n> cross-system)
  → 7. EMIT data.json fields only for VERIFIED/PARTIAL;
       UNVERIFIED stays in claims.md, never in data
  → 8. REPORT: what passed, what failed, what is still missing
```

## Deterministic gates (code, not opinion) — `engine/checker.py`

- `check_mansion(longitude, claimed_n, system)` — sector math.
- `check_abjad(values, expected_total)` — checksum (e.g. 5995).
- `check_ingress(...)` — boundary crossing time vs ephemeris.
- `check_hours(...)` — planetary-hour arithmetic (period-7 proof).
- `validate_dataset(path)` — schema: every field has provenance+tier;
  no VERIFIED without source; nulls allowed, inventions rejected.

Agent judgement sits *above* these gates (reading sources, weighing
scholarship). Gates sit *below* (arithmetic that cannot be argued
with). A claim needs both where both apply.

## Tier definitions (exact)

- **VERIFIED** — ASTRO recomputed within tolerance, or TEXT matched
  at primary locus. Source recorded.
- **PARTIAL** — secondary transcription, variant traditions, or
  primary check pending. Displayed with flag.
- **CONFLICT** — two sources disagree. Both kept; `C<n>` entry
  explains; viz shows both.
- **UNVERIFIED** — no locus, no recompute possible yet. Lives in
  claims.md only.
- **REFUTED** — ASTRO only: computation contradicts claim beyond
  tolerance (e.g. star anchor degrees off at stated epoch).
  Never applied to RULE claims.

## Agent discipline (from AGENTS.md, binding)

1. Never claim a check passed without showing the recompute/locus.
2. Probe with one small computation before declaring a limit.
3. Structural assertions on every emitted dataset (counts, sums,
   sector coverage) that fail on transport damage.
4. Derive expected direction from data already printed before
   writing a test (no sign-error tests).
5. One system per ingestion round; no new rings until gates pass.
6. No infrastructure without an executor (no viz feature without
   data that feeds it).

## What the checker will refuse

- Fill a missing angel/incense/name from memory or another system.
- Merge two conflicting letter orders into one "correct" order.
- Promote a blog/secondary claim to VERIFIED without primary locus.
- Score a RULE claim true/false by ephemeris.
- Hide a CONFLICT to make the wheel look clean.
