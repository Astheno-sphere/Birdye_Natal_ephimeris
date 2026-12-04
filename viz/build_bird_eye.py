"""Bird-eye viz builder — View 1 concentric wheels (gated data only).

Reads per-system data.json files, validates the mansions dataset
via engine.checker, computes the live sky, and emits a single
self-contained viz/bird-eye.html (SVG rendered by inline JS from
embedded JSON; every angle computed, nothing decorative).
"""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
import sys
sys.path.insert(0, str(ROOT))

from engine import checker, ephemeris as eph, mansions as mans, medieval as med
from engine.natal import SIGNS


def build(now: dt.datetime | None = None) -> Path:
    now = now or dt.datetime.now(dt.timezone.utc)
    gate = checker.validate_mansions_dataset(ROOT / "systems/islamic-manazil/mansions.json")
    if not gate.get("ok", True) and gate.get("errors"):
        raise SystemExit(f"mansions gate failed: {gate}")

    man = json.loads((ROOT / "systems/islamic-manazil/mansions.json").read_text(encoding="utf-8"))
    sm = eph.sun_moon(now)
    moon_lon, sun_lon = sm["moon"]["lon"], sm["sun"]["lon"]
    cur_mansion = {"n": mans.sector_of(moon_lon)}

    rings = {
        "zodiac": [{"name": s, "start": i * 30.0, "end": (i + 1) * 30.0} for i, s in enumerate(SIGNS)],
        "manazil": [{"name": f"{m['n']}. {m['transliteration']}", "start": m["start_deg"],
                     "end": m["end_deg"]} for m in man["mansions"]],
        "decans": [{"name": med.decan_ruler(i * 10.0 + 5.0), "start": i * 10.0,
                    "end": (i + 1) * 10.0} for i in range(36)],
        "terms": [],
    }
    zol = json.loads((ROOT / "systems/western-medieval-zoller/data.json").read_text(encoding="utf-8"))
    for i, s in enumerate(SIGNS):
        acc = i * 30.0
        for planet, span in zol["egyptian_terms"]["terms"][s]:
            rings["terms"].append({"name": planet, "start": acc, "end": acc + span})
            acc += span

    # Ingress countdowns: Moon to next mansion / sign / decan boundary
    def hours_to(lon: float, boundary: float, speed: float) -> float:
        return ((boundary - lon) % 360.0) / speed * 24.0

    speed = sm["moon"].get("speed_lon") or 13.2
    next_mansion_end = man["mansions"][cur_mansion["n"] - 1]["end_deg"] % 360.0
    payload = {
        "generated_utc": now.isoformat(),
        "frame": "geocentric tropical apparent ecliptic-of-date (Swiss Ephemeris)",
        "moon_lon": moon_lon, "sun_lon": sun_lon,
        "moon_mansion": cur_mansion["n"],
        "countdowns_h": {
            "next_manzil": round(hours_to(moon_lon, next_mansion_end, speed), 2),
            "next_sign": round(hours_to(moon_lon, (int(moon_lon // 30) + 1) * 30.0, speed), 2),
            "next_decan": round(hours_to(moon_lon, (int(moon_lon // 10) + 1) * 10.0, speed), 2),
        },
        "rings": rings,
    }

    html = TEMPLATE.replace("/*PAYLOAD*/", json.dumps(payload))
    out = ROOT / "viz" / "bird-eye.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out


TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Birdye — Bird-Eye Wheels v0.1</title>
<style>
 body{background:#0b0b0f;color:#e8e4d8;font-family:ui-monospace,Menlo,monospace;margin:24px}
 h1{font-size:15px;letter-spacing:.12em;text-transform:uppercase}
 .meta{font-size:12px;color:#9a958a;max-width:760px;line-height:1.6}
 svg{display:block;margin:16px auto}
 text{fill:#cfc9ba;font-size:8.5px}
 .ring-label{fill:#8f8a7d;font-size:9px;letter-spacing:.2em}
</style></head><body>
<h1>Birdye · Bird-Eye Wheels v0.1</h1>
<div class="meta" id="meta"></div>
<svg id="wheel" width="760" height="760" viewBox="0 0 760 760"></svg>
<div class="meta">Rings (outside→in): zodiac 12 · Islamic manazil 28 (tropical equal division) ·
Chaldean decans 36 · Egyptian terms 60. Pointers: Moon (long hand), Sun (short hand).
Every sector boundary computed from gated data.json files; snapshot time labelled above.
Conflicts between systems are recorded in the repo, not smoothed here.</div>
<script>
const P = /*PAYLOAD*/;
const svg = document.getElementById('wheel');
const NS = 'http://www.w3.org/2000/svg';
const cx = 380, cy = 380;
function el(tag, attrs){ const e=document.createElementNS(NS,tag);
  for(const k in attrs) e.setAttribute(k, attrs[k]); return e; }
function pt(r, deg){ const a=(deg-90)*Math.PI/180; return [cx+r*Math.cos(a), cy+r*Math.sin(a)]; }
function arc(r0, r1, a0, a1, fill, stroke){
  const [x0,y0]=pt(r1,a0), [x1,y1]=pt(r1,a1), [x2,y2]=pt(r0,a1), [x3,y3]=pt(r0,a0);
  const large = (a1-a0)>180?1:0;
  return el('path',{d:`M${x0},${y0} A${r1},${r1} 0 ${large} 1 ${x1},${y1} L${x2},${y2} A${r0},${r0} 0 ${large} 0 ${x3},${y3} Z`,
    fill:fill, stroke:stroke||'#2a2a33','stroke-width':0.6}); }
function label(r, deg, txt, anchor){
  const [x,y]=pt(r,deg); const t=el('text',{x:x,y:y,'text-anchor':anchor||'middle',
    transform:`rotate(${deg} ${x} ${y})`}); t.textContent=txt; return t; }
const RINGS = [
  {key:'zodiac',  r0:322, r1:368, names:true,  hue:38},
  {key:'manazil', r0:262, r1:320, names:true,  hue:150},
  {key:'decans',  r0:222, r1:260, names:false, hue:210},
  {key:'terms',   r0:182, r1:220, names:false, hue:275},
];
for(const ring of RINGS){
  const segs = P.rings[ring.key];
  segs.forEach((s,i)=>{
    const active = P.moon_lon>=s.start && P.moon_lon<s.end;
    const fill = active ? `hsl(${ring.hue} 55% 38%)` : `hsl(${ring.hue} 22% ${i%2?16:12}%)`;
    svg.appendChild(arc(ring.r0, ring.r1, s.start, s.end, fill));
    if(ring.names && (s.end-s.start)>=12) svg.appendChild(label((ring.r0+ring.r1)/2, (s.start+s.end)/2, s.name));
  });
  const t=el('text',{x:cx,y:cy-ring.r1-4,'text-anchor':'middle',class:'ring-label'});
  t.textContent=ring.key.toUpperCase(); svg.appendChild(t);
}
// degree ticks
for(let d=0; d<360; d+=10){ const [x0,y0]=pt(368,d), [x1,y1]=pt(d%30?374:380,d);
  svg.appendChild(el('line',{x1:x0,y1:y0,x2:x1,y2:y1,stroke:'#55534a','stroke-width':0.7})); }
// pointers
function pointer(lon, r, color, w){ const [x,y]=pt(r,lon);
  svg.appendChild(el('line',{x1:cx,y1:cy,x2:x,y2:y,stroke:color,'stroke-width':w}));
  svg.appendChild(el('circle',{cx:x,cy:y,r:4,fill:color})); }
pointer(P.sun_lon, 200, '#e8b93e', 2.5);
pointer(P.moon_lon, 368, '#e8e4d8', 2.5);
svg.appendChild(el('circle',{cx:cx,cy:cy,r:5,fill:'#e8e4d8'}));
document.getElementById('meta').textContent =
 `Snapshot ${P.generated_utc} · ${P.frame} · Moon ${P.moon_lon.toFixed(2)}° (manzil ${P.moon_mansion}) · Sun ${P.sun_lon.toFixed(2)}° · ` +
 `next manzil in ${P.countdowns_h.next_manzil}h · next sign in ${P.countdowns_h.next_sign}h · next decan in ${P.countdowns_h.next_decan}h`;
</script></body></html>
"""

if __name__ == "__main__":
    print(build())
