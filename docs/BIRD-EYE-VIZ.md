# Bird-Eye Visualisation — spec

Goal: see every system at once, on one sky, with evidence strength
visible at a glance. Three views, one dataset (`data/systems.json`
+ per-system `data.json` + live engine output). No view invents data.

## View 1 — Concentric wheels (the natal/mansion instrument)

- Shared 0–360° ecliptic scale. Rings (outside→in, toggleable):
  degree ticks (daqiqa/thaniya) · zodiac (12×30°) · Islamic manazil
  (28) · nakshatras (27/28) · xiu (28) · decans (36) · huruf rings
  (Buni abjad order vs Ibn 'Arabi emanation order side by side).
- Live pointers: Moon (the hand), Sun + phase wedge, planets.
  Current sector highlighted per ring; ingress countdown per system
  ("next manzil in 3h 12m · next nakshatra in …") — systems will
  disagree on the same night (C18); the viz shows the disagreement.
- Anchor stars plotted at true longitude for selected epoch;
  drift from sector boundaries is the history-of-astronomy argument.
- Tap any sector → full per-source stack (Arshad's standing
  requirement from the mansion wheel): every correspondence with
  provenance + tier. Conflicts annotated, not smoothed.
- Epoch slider: rewind precession (e.g. 1000 CE) and watch stars
  slide back into sectors. ΔT uncertainty band displayed.
- Frame toggle: tropical / sidereal (ayanamsa named). Pointer jump
  is the lesson; both positions shown during transition.

Geometry discipline (anatomy transfer, from moon-mansions):
JSON is single source of truth; every radius/angle computed;
provenance tiers get distinct visual treatments; print-clean,
caption-ready; no decorative glow.

## View 2 — Inter-system graph (interconnectedness)

- Nodes: systems, divisions (mansion 1, nakshatra 1, xiu 1…),
  concepts (planetary hours, huruf, decans).
- Edges: EQUIVALENT / DERIVED-FROM / CONFLICTS-WITH / SHARES-RULE.
  Each edge: tier + evidence link. VERIFIED solid, PARTIAL thin,
  UNVERIFIED dashed (claims.md only — off by default), CONFLICT red tick.
- Filter by tier: "show only sky-true links" vs "show all claims".
  Weak streams look weak — that is the point, not a styling bug.

## View 3 — Transmission timeline

- Horizontal time axis (Babylon → … → today). Each system a lane;
  dated hops (Sindhind→Baghdad→Cordoba→Picatrix…) as arrows with
  loci. Undated hops shown as open intervals, never fake-precise.
- Ghazali-style counter-voices included as lanes (the wheel carries
  its own refutation — C19 discipline).

## Natal mode

Birth instant + place → all systems computed at once: tropical
chart, sidereal chart, mansion/nakshatra/xiu of Moon, planetary
hour of birth, decan, etc. Output JSON first (machine-readable,
ΔT/tz recorded), SVG wheel second. Rectification is out of scope;
unknown birth time = flagged, houses suppressed, never guessed.

## Build gates for viz

- No ring renders without `data.json` passing `validate_dataset`.
- No edge renders without tier + source.
- Frame 0 never empty (live sky computed before first paint).
- Before/after screenshots for every visual change (headless-render
  integrity: asset-load gate + per-frame scan).
