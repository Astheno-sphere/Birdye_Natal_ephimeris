# Birdye — High-Level System Architecture

One sky. Many systems. Every claim checked.

## 1. The problem

Astrological traditions disagree on fundamentals: tropical vs sidereal
zodiac, 28 mansions vs 27 nakshatras, equal houses vs Placidus,
geocentric vs topocentric Moon. Software that hides this produces
confident nonsense. Birdye's job is to make the disagreement itself
computable and visible — a bird-eye map where each system is a layer
over the same ephemeris, and each inter-system claim ("mansion 1 =
nakshatra 1 = xiu 1") is an edge with evidence, not an assumption.

Some streams are astronomically accurate (they track the real sky).
Some are weak (symbolic, calendrical, or textually corrupted).
Birdye does not rank traditions by belief. It ranks *claims* by
checkability: can this be computed against the sky? Can this be
traced to a primary source? Those are different questions, and the
architecture keeps them separate.

## 2. Layers

```
┌─────────────────────────────────────────────────────────┐
│ L5  BIRD-EYE VIZ                                        │
│ concentric wheels · inter-system graph · timeline       │
│ reads only data/systems.json + engine output            │
├─────────────────────────────────────────────────────────┤
│ L4  SYSTEMS  (one folder per stream)                    │
│ islamic-manazil ✓ · vedic · western · chinese · …       │
│ each: claims.md → data.json → edges.json                │
├─────────────────────────────────────────────────────────┤
│ L3  TRUTH CHECKER  (agent + deterministic gates)        │
│ extract → classify → verify → tier → conflict registry  │
├─────────────────────────────────────────────────────────┤
│ L2  ENGINE  (pure computation, no tradition)            │
│ ephemeris · timekeeping · mansions · hours · natal      │
├─────────────────────────────────────────────────────────┤
│ L1  SKY + TIME  (open-source labs)                      │
│ Swiss Ephemeris · Skyfield/JPL DE · IERS ΔT · USNO/NIST │
└─────────────────────────────────────────────────────────┘
        ▲ Arshad's MDs enter at L4 via inbox/
        ▼ every L4 datum must pass L3 before L5 may draw it
```

**L1 — Sky + time.** The physical ground truth. Positions, time
scales (UTC/TT/TDB), ΔT, precession, nutation. Two independent
ephemerides cross-check each other; disagreement > tolerance fails
the build. See `docs/EPHEMERIS-LABS.md`.

**L2 — Engine.** Tradition-free astronomy: ecliptic longitude/latitude,
speed, ingress times, sunrise/sunset, planetary (unequal) hours,
ascendant/MC, house cusps (multiple systems, labelled), ayanamsa
conversion. No interpretation lives here. If L2 is wrong, everything
above is wrong — hence the test gates.

**L3 — Truth checker.** The agent Arshad asked for. It does not
"believe" or "debunk" astrology. It checks two things only:
(a) *astronomical claims* against L1/L2 computation;
(b) *textual claims* against cited primary sources.
Interpretive rules ("mansion 14 is good for love") are classified
as tradition-internal: recorded verbatim with source, never scored
true/false by the ephemeris. Output tiers: VERIFIED / PARTIAL /
CONFLICT / UNVERIFIED / REFUTED (astronomical only). See
`docs/TRUTH-CHECKER.md`.

**L4 — Systems.** Each stream is a self-contained module:
- `claims.md` — Arshad's teaching, refined (never silently edited;
  original kept in `inbox/` with date).
- `data.json` — structured correspondences, each field with
  `provenance` and `tier`.
- `edges.json` — claimed links to other systems (equivalence,
  derivation, conflict), each with evidence + strength.

**L5 — Bird-eye viz.** Three views over the same data:
1. *Wheels* — concentric rings (zodiac, mansions, nakshatras, xiu,
   decans…) sharing one degree scale; live Moon/Sun/planet pointers.
2. *Graph* — systems and concepts as nodes, edges coloured by tier;
   weak/unverified edges dashed, conflicts marked, never hidden.
3. *Timeline* — transmission history (who derived from whom, when),
   so "interconnectedness" has a time axis, not just a diagram.
See `docs/BIRD-EYE-VIZ.md`.

## 3. Data contracts

- **Degree is the universal key.** Every positional claim resolves
  to ecliptic longitude (tropical, J2000/true-of-date stated) or is
  flagged non-positional (calendrical, symbolic). No silent mixing.
- **Every datum carries:** `value`, `source` (work + locus),
  `tier`, `epoch` (for star-anchored claims), `notes` (conflicts).
- **Conflicts are first-class:** `C1…Cn` registry per system +
  `X1…Xn` cross-system registry. A conflict blocks promotion to
  VERIFIED but never blocks display — the viz shows it.
- **Nulls are honest:** missing angels, incenses, etc. stay `null`
  with a `missing` note naming the extraction target.

## 4. What "accurate vs weak" means here

| Tier | Meaning | Example |
|---|---|---|
| A — Sky-true | Computes correctly against L1 | Moon mansion by longitude |
| B — Text-true | Faithfully transcribed from primary source | Shams ch.2 judgments |
| C — Tradition-internal | Rule of the system; not sky-checkable | "Do nothing in m14" |
| D — Weak | Secondary, corrupted, or unsourced | Blog copy without locus |
| X — Refuted (sky) | Astronomical claim fails computation | Wrong star anchor |

A system can be B+C rich and A-poor (symbolic calendar) or A-rich
and textually thin. The registry (`docs/SYSTEMS-REGISTRY.md`) records
this per system so the bird-eye view never flattens them into equals.

## 5. Build order (functional first)

1. **Now (scaffold):** L1+L2 working (Swiss Ephemeris), L3 spec +
   deterministic gates, L4 first system (Islamic mansions, migrated
   verified), L5 spec. Tests green.
2. **Next (per Arshad MD):** ingest → checker → data.json → edges.
   One system at a time; viz grows ring by ring.
3. **Then:** Skyfield/JPL cross-check in CI, topocentric Moon mode,
   natal chart export (JSON + SVG wheel), graph view.
4. **Later:** live web wheel (Meeus low-precision fallback),
   epoch slider (precession rewind), electional AND-gate evaluator.

No viz ships on unverified data. No system is "done" until its
conflicts are listed. The engine is the product; the event/demo
is whatever the engine honestly supports.
