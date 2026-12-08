<p align="center"><img src="assets/logo.svg" alt="Birdye" width="160"/></p>

<h1 align="center">Birdye Natal Ephemeris</h1>
<p align="center"><b>Every astrological system on one verified sky — bird-eye view.</b></p>

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Swiss Ephemeris](https://img.shields.io/badge/ephemeris-Swiss_Ephemeris_(pyswisseph_2.10.3.2)-1a1a2e)
![Systems](https://img.shields.io/badge/systems-15_migrated_%2B_weave-6a4c93)
![Tests](https://img.shields.io/badge/tests-82_green_(2026--12--04)-2a9d8f)
![Status](https://img.shields.io/badge/status-research_instrument-e76f51)


Most astrology software picks one tradition and hides the others.
Birdye does the opposite: **one ephemeris, many systems, every claim
source-checked, every disagreement kept visible.** Each stream —
Islamic lunar mansions, Hellenistic, medieval, Renaissance, Hebrew,
Arabic, Latin, modern — is ingested from its primary texts, refined
into computable definitions, cross-checked against every other
stream by recomputation, and rendered on shared wheels where the
systems can be seen disagreeing on the same night.

**Status (2026-12-04):** 15 systems migrated + the correspondence
neural weave · 82 tests green · full teaching texts in `inbox/` ·
interactive maps in `viz/` (self-adjusting — see below).

---

## See it

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="viz/systems-tree-dark.svg" />
    <img src="viz/systems-tree-light.svg" alt="Birdye systems tree" width="900" />
  </picture>
</p>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="viz/architecture-dark.svg" />
    <img src="viz/architecture-light.svg" alt="Birdye engine architecture L1 to L5" width="900" />
  </picture>
</p>

| View | File | What it shows |
|---|---|---|
| **Systems & interconnectedness map** | [`viz/systems-map.html`](viz/systems-map.html) | Every system + every recorded edge between them. Red = conflict. Click a system for its edges. |
| **Systems tree** (Archify) | [`viz/systems-tree.html`](viz/systems-tree.html) | Birdye → era groups → systems, with status + open-conflict counts. |
| **Engine architecture** (Archify) | [`viz/architecture.html`](viz/architecture.html) | The L1→L5 pipeline: sky/time → engine → truth checker → systems → viz. |
| **Bird-eye wheels** | [`viz/bird-eye.html`](viz/bird-eye.html) | Concentric zodiac / manazil / decans / terms rings with live Moon+Sun pointers and ingress countdowns. |

The maps are **generated, not drawn**: `viz/build_systems_map.py`
reads `data/systems.json` + every `systems/*/edges.json` and rebuilds
all views. Add a system or an edge, re-run, and the map adjusts
itself. Diagram specs are [Archify](https://github.com/tt-a1i/archify)
JSON (`viz/*.archify.json`, Apache-2.0) — render them with
`node archify.mjs render <type> <spec.json> <out.html>`.

---

## Architecture

```
L1  Sky + Time        Swiss Ephemeris (pyswisseph) · Skyfield/JPL DE440s
                      cross-check (Moon 0.22″, Sun 0.03″, J2000) · IERS ΔT
L2  Engine            tradition-free computation: ephemeris, timekeeping,
                      mansions, planetary hours, natal, directions,
                      progressions, dignities, lots, releasing, longevity…
L3  Truth Checker     claim types ASTRO/TEXT/RULE/LINK/HIST · tiers
                      VERIFIED / PARTIAL / CONFLICT / UNVERIFIED / REFUTED ·
                      deterministic gates below agent judgement
L4  Systems           one folder per stream: claims.md (checker report) +
                      data.json (computable definitions) + edges.json
                      (interconnectedness, tiered, never smoothed)
L5  Bird-Eye Viz      concentric wheels · systems map · tree · timeline
```

Full spec: [`ARCHITECTURE.md`](ARCHITECTURE.md) ·
truth checker: [`docs/TRUTH-CHECKER.md`](docs/TRUTH-CHECKER.md) ·
viz spec: [`docs/BIRD-EYE-VIZ.md`](docs/BIRD-EYE-VIZ.md) ·
ephemeris labs: [`docs/EPHEMERIS-LABS.md`](docs/EPHEMERIS-LABS.md) ·
registry: [`docs/SYSTEMS-REGISTRY.md`](docs/SYSTEMS-REGISTRY.md).

**Core discipline:** no field is filled from memory or inference
(`null` stays `null`); every correspondence carries its source
(book/chapter/page); disagreements between sources are recorded as
conflicts (C<n> in-system, X<n> cross-system), never averaged away;
JSON is the single source of truth; all geometry is computed.

---

## The systems (15 migrated + weave)

| System | Primary text(s) | Computable today | Conflicts open |
|---|---|---|---|
| **Islamic lunar mansions** (manazil al-qamar) | *Shams al-Maʿārif*, *Uṣūl ʿIlm al-Ḥurūf*, *al-Jawāhir al-Lammaʿa* (Friend translations) | 28 mansions, abjad science, planetary hours | C1–C30 |
| **Greek — Ptolemy** | *Tetrabiblos* (Robbins 1940, Loeb) | 3 term tables, triplicities, Fortune, direction interpolation | PT-C1/C2, X8, X9, X10 |
| **Hellenistic — Valens** | *Anthologies* (Riley translation) | terms, minor periods, zodiacal releasing, distributions | X6, X7 |
| **Latin — Firmicus** | *Matheseos* (Bram translation) | terms, 36 decans | X13, X14 |
| **Arabic — Albohali** | *Judgments of Nativities* (Heller 1546 / Holden) | hyleg/alcochoden longevity engine | AA-C1/C2 |
| **Hebrew — Ibn Ezra** | *Collected Astrological Texts* (Sela / Epstein) | both bounds variants, 28 mansions (8th-orb table) | IE-C1, X12 |
| **Medieval — Bonatti** | *On Natal Astrology* + *146 Considerations* | hilaj variant, alcochoden Methods A/B | BN-C1/C2, X11 |
| **Medieval — Zoller** | *Medieval Natal Astrology* (course corpus, 3,512 rules) | dignities, terms, faces, lots, firdaria, profections | WZ-C1..C5 |
| **Renaissance — Cardano** | *Seven Segments* (Coley 1675 / Livina 2006) | 243 aphorisms indexed | WC-C1/C2 |
| **Renaissance — Lilly** | *Christian Astrology* Books 1–3 (1647) | dignity points, accidental fortitudes, Naibod measure | WL-C1/C2 |
| **Renaissance — Ramesey** | *Astrologia Restaurata* (1653) | Ptolemaic-terms variant engine | WR-C1 |
| **Modern — Morinus** | *Rules of Interpretation* (Astrologia Gallica) | determination hierarchy | MO-C1 |
| **Modern — George** | *Ancient Astrology in Theory and Practice* vols 1–2 | cross-check layer (releasing reproduced) | DG-C1 |
| **Modern — Obert** | *A Complete Working Guide of Traditional Natal Astrology* | cross-check layer (triplicities/almuten) | CO-C1 |
| **Modern — Brady** | *Predictive Astrology* | secondary progressions, solar arc | BB-C1 |
| **Correspondence weave** | *Planetary and Node Correspondences Operational Knowledgebase* | 4,686 records, 214 recurrence groups, authority graph | — |

Registered empty slots awaiting teaching texts: Vedic/Jyotisha,
Chinese (xiu/BaZi), Egyptian decans, Babylonian, Persian/Pahlavi,
Hebrew Levanah, Mayan calendrical, modern Uranian. Nothing in a
registered slot is invented — it stays empty until a primary text
arrives. Machine-readable registry: [`data/systems.json`](data/systems.json).

### Interconnectedness highlights (all recomputed, none smoothed)

- **Terms → years:** the Egyptian term table sums per planet to
  exactly the "major years" (79/82/76/66/57) — arithmetic source
  found in Ptolemy I.20–21. Valens' Venus 84 stands as conflict X7.
- **X6 narrowed:** Valens' Libra terms deviate from Ptolemy/Zoller
  (11/12 signs identical); all three witnesses kept.
- **X8 Fortune:** Ptolemy uses the day formula by night and day;
  the whole later tradition reverses at night. Both implemented.
- **X9/X11 longevity:** three witnesses (Ptolemy, Albohali, Bonatti)
  disagree on prorogator order and fitness — each gated separately.
- **Decan sequence:** Chaldean order attested by four witnesses
  (35/36 agreement; Firmicus' Leo 3rd decan is X14).
- **Neural weave:** 4,686 correspondence records across 8 authorities;
  strongest mechanical recurrence Sun–gold (6 authorities);
  strongest authority pair Lilly↔Ramesey (45 shared wordings).

---

## How to use the engine

```bash
# setup (Python 3.12)
python -m venv .venv && .venv/bin/pip install pyswisseph pytest skyfield

# live sky: Moon, Sun, mansion, planetary hours
python -m engine.cli now

# natal chart JSON (frame, ΔT and tz recorded; houses parameterised)
python -m engine.cli natal --date 1990-01-01 --time 12:00 \
    --tz Europe/Oslo --lat 62.74 --lon 7.16

# run the dataset gates
python -m engine.cli check
python -m pytest tests/ -q        # 82 gates green
```

Python API — every module is gated on worked examples from its
source text:

```python
from engine import medieval, hellenistic, longevity, directions
medieval.dignity_of("jupiter", 100.0, "diurnal")     # essential dignities
medieval.almuten_of_degree(100.0, "diurnal")         # 5/4/3/2/1 scoring
hellenistic.zodiacal_releasing("Leo", 30)            # Valens §4.4, loosing of bond
longevity.find_hyleg(chart, sect, syzygy, fortune, "new")  # Albohali ch.2
directions.direction_arc(0.0, 60.0, 30.8, "rising")  # Ptolemy III.10: 46
```

Engine modules: `ephemeris · timekeeping · mansions · planetary_hours ·
natal · checker · medieval · hellenistic · longevity · ptolemy ·
correspondences · lilly · ramesey · bonatti · ibn_ezra · firmicus ·
brady · morinus · directions · crosscheck`.

## How to teach it a new system

Drop a full text in `inbox/` (or push it to the repo directly).
Each round: original preserved verbatim → claims extracted →
truth-checked → computable definitions in `systems/<slug>/data.json`
→ edges to existing systems recomputed → tests gated on the source's
own worked examples → maps regenerated → pushed. Protocol:
[`docs/TEACHING-PROTOCOL.md`](docs/TEACHING-PROTOCOL.md). Authored
words are never silently edited; refinements are separate files
with provenance.

---

## References

**Ephemeris & time:** Swiss Ephemeris (Astrodienst, pyswisseph) ·
JPL DE440s via Skyfield · IERS ΔT · IANA tz database.
**Diagrams:** [Archify](https://github.com/tt-a1i/archify) (Apache-2.0).
**Primary texts:** as tabled above; full texts in [`inbox/`](inbox/).
**Per-system checker reports:** `systems/*/claims.md`.

## Layout

```
engine/     computation layer (tradition-free + per-tradition modules)
systems/    one folder per stream (README · claims.md · data.json · edges.json)
data/       systems.json registry (viz source of truth)
docs/       architecture, truth-checker, viz, labs, teaching protocol
inbox/      full teaching texts, verbatim
viz/        bird-eye wheels + self-adjusting maps (build_*.py generators)
tests/      gates — every number below is recomputed, not asserted
assets/     logo
```

*Birdye is a research instrument, not a horoscope service: it
measures what the texts say against what the sky does, and keeps
the two visibly separate.*

## Tools & framework

Five layers, each with one job; no layer may borrow another's authority.
Full rationale in [`ARCHITECTURE.md`](ARCHITECTURE.md).

| Layer / tool | Role |
|---|---|
| L1 Sky + time — Swiss Ephemeris (`pyswisseph==2.10.3.2`), Skyfield/JPL cross-check, IERS ΔT | Physical ground truth: positions, time scales (UTC/TT/TDB), ΔT, precession, nutation. Two independent ephemerides cross-check; disagreement beyond tolerance fails the build |
| L2 Engine (`engine/`) | Tradition-free computation: ecliptic longitude/latitude, speed, ingress times, sunrise/sunset, planetary hours, ascendant/MC, house cusps, ayanamsa conversion. No interpretation lives here |
| L3 Truth checker | Classifies every claim and verifies it: astronomical claims against L1/L2 computation, textual claims against cited primary sources. Tiers: VERIFIED / PARTIAL / CONFLICT / UNVERIFIED / REFUTED; conflicts kept in C/X registries, never smoothed over |
| L4 Systems (`systems/`, `inbox/`) | One folder per stream: teaching text in, `claims.md` → `data.json` → `edges.json` out, every field carrying provenance and tier. Nothing invented for empty slots |
| L5 Bird-eye viz (`viz/`) | Concentric wheels, inter-system graph and transmission timeline over the same data; reads only checked data, conflicts drawn, not hidden |
| Python ≥3.11, setuptools, pytest | Runtime and packaging (`pyproject.toml`); test gates recompute every number the README states |
| Skyfield + Astropy (optional `crosscheck` extra) | Independent ephemeris cross-check against Swiss Ephemeris |

## Keywords

ephemeris, Swiss Ephemeris, pyswisseph, astrology, natal chart, lunar mansions,
manazil al-qamar, Hellenistic astrology, medieval astrology, history of astronomy,
planetary hours, ayanamsa, truth checker, source criticism, Python
