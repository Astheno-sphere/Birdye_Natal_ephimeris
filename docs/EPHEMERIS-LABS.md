# Ephemeris + Timekeeping Labs — open-source ground truth

Birdye stands on public astronomy, not on any tradition's tables.
Two independent ephemerides + authoritative time scales. If they
disagree beyond tolerance, the build fails — the sky wins.

## Primary ephemeris (running today)

**Swiss Ephemeris** via `pyswisseph` 2.10.3.2 (Astrodienst).
- JPL-based; lunar longitude ~0.001″ accuracy. A mansion sector is
  46,285″ wide — misclassification margin ~46 million×.
- Licence: AGPL / commercial dual (Astrodienst). Birdye uses the
  Python binding; ephemeris data files (.se1) under their licence.
  Recorded here so redistribution stays legal.
- Verified on this VM: `~/workspace/venvs/moon` (Python 3.12).
  Live check 2026-12-04: Moon 201.1128°, mansion 16.

## Independent cross-check (CI target, next build step)

**Skyfield + JPL DE440/DE441** (MIT / public domain data).
- Purpose: catch Swiss-Ephemeris-specific bugs and licence risk.
  Same instant, same body → longitudes must agree within stated
  tolerance (Moon < 1″ for DE440 short span; planets < 0.1″).
- Also gives topocentric parallax properly (Moon up to ~1° from
  geocentric at Molde latitudes — 1/13 of a sector; phase-2 mode).

**Astropy** (BSD) for time-scale transforms and coordinates where
Skyfield is thin. Not a second ephemeris — a second *implementation*
of the transforms.

## Timekeeping labs (authoritative, free)

| Need | Source | Why |
|---|---|---|
| UTC, leap seconds | BIPM / IERS Bulletin C | Civil time → TT conversion |
| ΔT (TT−UT1), Earth rotation | IERS Bulletin A/B | Historical charts; ~69 s today, minutes in antiquity — shifts ingress display, matters for old natal data |
| ΔT long-term model | NASA/GSFC (Espenak) polynomials | Pre-telescopic epochs; uncertainty stated, never hidden |
| Validation ephemeris | JPL Horizons (web) | Spot-check any engine output against JPL directly |
| Sunrise/sunset check | USNO / NOAA solar calculator | Planetary-hours gate cross-check |
| Time zone history | IANA tz database (`tzdata`) | Natal local→UTC; pre-1900 LMT handling flagged |

Rule: every natal computation records UTC instant, TT instant, ΔT
value + source, and tz source. A chart without these is UNVERIFIED.

## Accuracy budget (what actually moves the hand)

1. **Convention** — tropical vs sidereal is a ~24° *choice*, exposed
   as a toggle with ayanamsa named (Lahiri/Fagan-Bradley/…). Never
   a silent default in cross-system edges.
2. **Topocentric parallax** — Moon only, up to ~1°. Geocentric is the
   medieval convention and the current default; topocentric is an
   explicit mode, labelled on output.
3. **ΔT uncertainty** — negligible today (<1 s), minutes in 1000 CE.
   Epoch slider must display ΔT uncertainty band.
4. **Precession** — star-anchored claims drift ~1°/72 yr. Every
   anchor-star datum carries epoch; viz plots stars at *true*
   longitude for chosen epoch so drift is visible.

## Web fallback (planned)

Meeus low-precision lunar theory (arcminute level, ~700× inside a
sector) for a dependency-free live wheel. Safe for mansion display;
never used for ingress-second claims. Labelled as low-precision.
