# Birdye Natal Ephemeris — multi-stream astrology engine

Bird-eye view of every astrological system on one verified sky.

Most astrology software picks one tradition and hides the others.
Birdye does the opposite: one ephemeris, many systems, every claim
source-checked, every disagreement kept visible.

**Status (2026-12-04):** architecture scaffold + working ephemeris core.
Six systems + correspondence weave migrated: Islamic lunar mansions (28 manazil), Western
medieval natal (Zoller corpus, round 1 — dignities, terms, lots,
firdaria computable; 3,512 rules indexed), Western Hellenistic
(Valens Anthologies, round 2 — distributions + zodiacal releasing),
Western Renaissance (Cardan aphorisms, round 3 — 243 indexed),
Arabic Albohali (round 4 — hyleg/alcochoden longevity engine), and
Greek Ptolemy (round 5 — three term tables recomputed).
Full teaching texts live in `inbox/` on git. Remaining systems are
registered empty slots awaiting Arshad's teaching MDs.

## What runs today

```bash
python -m engine.cli now          # live sky: Moon, Sun, mansion, hours
python -m engine.cli natal --date 1990-01-01 --time 12:00 --tz Europe/Oslo --lat 62.74 --lon 7.16
python -m pytest tests/ -q        # ephemeris + mansion + checker gates
```

Verified live 2026-12-04 11:36 UTC: Moon 201.1128°, Sun 252.3238°,
tropical mansion 16. Swiss Ephemeris 2.10.03 via pyswisseph.

## How to teach it

Drop your system MDs in `inbox/` (one file per system or source).
Nordlys refines each into `systems/<slug>/` with:
extracted claims → truth-check → structured data → bird-eye edges.
See `docs/TEACHING-PROTOCOL.md`. Your words are never silently edited;
refinements are separate files with provenance.

## Layout

| Path | What |
|---|---|
| `ARCHITECTURE.md` | High-level system architecture (start here) |
| `docs/TRUTH-CHECKER.md` | The checker agent: claim types, tiers, gates |
| `docs/SYSTEMS-REGISTRY.md` | Every stream, accuracy tier, status |
| `docs/EPHEMERIS-LABS.md` | Open-source ephemeris + timekeeping labs |
| `docs/BIRD-EYE-VIZ.md` | Visualisation spec: wheels, graph, timeline |
| `docs/TEACHING-PROTOCOL.md` | How MDs become verified data |
| `data/systems.json` | Machine-readable registry (single source for viz) |
| `systems/islamic-manazil/` | First migrated system (28 mansions, verified) |
| `engine/` | Python core: ephemeris, timekeeping, mansions, hours, natal, checker |
| `tests/` | Gates that fail loudly on wrong sky or invented data |
| `inbox/` | Your MDs land here |

## Rules (inherited from the moon-mansions project, non-negotiable)

1. No field filled from memory or inference. `null` stays `null`.
2. Every correspondence carries its source (book, chapter, page).
3. Disagreements are recorded conflicts (C1, C2, …), never smoothed.
4. Astronomical facts are computed, not quoted. If the ephemeris
   disagrees with a text, both are shown and the gap is measured.
5. Provenance is visible: VERIFIED / PARTIAL / UNVERIFIED / MISSING
   are different treatments, never mixed silently.

## Repo note

GitHub repo: `Astheno-sphere/Birdye_Natal_ephimeris` (spelling as created).
Inside the repo, "ephemeris" is spelled correctly.
