"""Self-adjusting systems map builder (Archify format).

Reads data/systems.json + every systems/*/edges.json and emits an
Archify architecture diagram (JSON + rendered interactive HTML).
Re-run after every teaching round: new systems, edges and conflict
counts flow into the map automatically. Unknown slugs are appended
to the last column — nothing is hand-placed per system.

Archify: https://github.com/tt-a1i/archify (Apache-2.0).
Render uses $ARCHIFY_BIN or /tmp/archify/archify/bin/archify.mjs
when present; the JSON is always written.
"""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

GROUPS = [
    ("Ancient roots", ["babylonian", "egyptian-decans", "greek-ptolemy",
                       "western-hellenistic-valens", "western-hellenistic",
                       "latin-firmicus"]),
    ("Arabic · Hebrew · Persian", ["islamic-manazil", "arabic-albohali",
                                   "hebrew-ibn-ezra", "hebrew-levanah",
                                   "persian-pahlavi"]),
    ("Medieval", ["western-medieval-bonatti", "western-medieval-zoller"]),
    ("Renaissance", ["western-renaissance-cardan", "western-renaissance-lilly",
                     "western-renaissance-ramesey"]),
    ("Modern", ["western-modern-morinus", "modern-george", "modern-obert",
                "modern-brady", "modern-uranian"]),
    ("Other streams", ["vedic-jyotisha", "chinese-xiu-bazi", "mayan-calendar"]),
]
AUTH_MAP = {"Lilly": "western-renaissance-lilly", "Ramesey": "western-renaissance-ramesey",
            "Bonatti": "western-medieval-bonatti", "Valens": "western-hellenistic-valens",
            "Ptolemy": "greek-ptolemy", "al-Biruni": "islamic-manazil",
            "Picatrix": "islamic-manazil", "Abu Ma'shar": None}
COL_W, ROW_H, BOX_W, BOX_H, X0, Y0 = 340, 120, 240, 64, 40, 60

SHORT = {
    "islamic-manazil": "Islamic manazil (28)", "western-medieval-zoller": "Zoller · Medieval Natal",
    "western-hellenistic-valens": "Valens · Anthologies", "western-medieval-bonatti": "Bonatti · Natal + 146",
    "western-renaissance-cardan": "Cardano · Seven Segments", "arabic-albohali": "Albohali · Judgments",
    "greek-ptolemy": "Ptolemy · Tetrabiblos", "western-renaissance-lilly": "Lilly · Christian Astrology",
    "hebrew-ibn-ezra": "Ibn Ezra · Collected", "latin-firmicus": "Firmicus · Matheseos",
    "western-renaissance-ramesey": "Ramesey · Astrologia Restaurata",
    "modern-george": "George · Ancient Astrology", "modern-obert": "Obert · Working Guide",
    "modern-brady": "Brady · Predictive", "western-modern-morinus": "Morinus · Rules",
    "correspondence-graph": "Correspondence weave",
}


def short_label(s: dict) -> str:
    if s["slug"] in SHORT:
        return SHORT[s["slug"]]
    name = s["name"]
    return name if len(name) <= 30 else name[:29].rsplit(" ", 1)[0]


def slug_of(endpoint: str | None) -> str | None:
    if not endpoint:
        return None
    s = endpoint.split(":")[0].strip()
    s = s.split(" (")[0].strip()
    return s


def build_map() -> dict:
    reg = json.loads((ROOT / "data/systems.json").read_text(encoding="utf-8"))
    systems = {s["slug"]: s for s in reg["systems"]}
    components, boundaries = [], []
    placed = set()
    max_rows = 0
    for ci, (gname, slugs) in enumerate(GROUPS):
        wraps = []
        for ri, slug in enumerate(slugs):
            if slug not in systems:
                continue
            s = systems[slug]
            sub = s["status"] + (f" · {s['conflicts_open']} conflicts open"
                                 if s.get("conflicts_open") else "")
            components.append({"id": slug, "type": "backend", "label": short_label(s),
                               "sublabel": sub, "pos": [X0 + ci * COL_W, Y0 + ri * ROW_H],
                               "size": [BOX_W, BOX_H],
                               **({"emphasis": True} if s["status"] == "MIGRATED" else {})})
            wraps.append(slug)
            placed.add(slug)
            max_rows = max(max_rows, ri + 1)
        if wraps:
            boundaries.append({"kind": "region", "label": gname, "wraps": wraps})
    # self-adjusting: any system not in GROUPS lands in a new last column
    extra = [s for s in systems if s not in placed and s != "correspondence-graph"]
    if extra:
        ci = len(GROUPS)
        wraps = []
        for ri, slug in enumerate(extra):
            s = systems[slug]
            components.append({"id": slug, "type": "backend", "label": short_label(s),
                               "sublabel": s["status"], "pos": [X0 + ci * COL_W, Y0 + ri * ROW_H],
                               "size": [BOX_W, BOX_H]})
            wraps.append(slug)
        boundaries.append({"kind": "region", "label": "Newly added", "wraps": wraps})

    # correspondence weave band
    band_y = Y0 + max_rows * ROW_H + 40
    cg = systems.get("correspondence-graph")
    if cg:
        components.append({"id": "correspondence-graph", "type": "database",
                           "label": "Correspondence weave",
                           "sublabel": "4,686 records · 214 recurrence groups",
                           "pos": [X0, band_y], "size": [BOX_W, BOX_H], "emphasis": True})
    auth_ids = {}
    for ai, (auth, target) in enumerate(AUTH_MAP.items()):
        aid = "auth-" + auth.lower().replace(" ", "-").replace("'", "")
        auth_ids[auth] = aid
        row, col = divmod(ai, 4)
        components.append({"id": aid, "type": "external", "label": auth,
                           "sublabel": "authority" + ("" if target else " · no system yet"),
                           "pos": [X0 + (col + 1) * COL_W, band_y + row * ROW_H],
                           "size": [BOX_W, BOX_H]})

    # connections: one per unordered pair (CONFLICT wins the label), count noted
    pair_edges: dict[tuple[str, str], list[dict]] = {}
    valid = {c["id"] for c in components}
    for p in sorted(ROOT.glob("systems/*/edges.json")):
        data = json.loads(p.read_text(encoding="utf-8"))
        edges = data.get("edges", data) if isinstance(data, dict) else data
        for e in edges:
            a, b = slug_of(e.get("from")), slug_of(e.get("to"))
            if a in AUTH_MAP:
                a = auth_ids[a]
            if b in AUTH_MAP:
                b = auth_ids[b]
            if not a or not b or a == b or a not in valid or b not in valid:
                continue
            if a.startswith("auth-") and b.startswith("auth-"):
                continue  # authority mesh stays in weave data; map shows weave links
            pair_edges.setdefault(tuple(sorted((a, b))), []).append(e)
    connections = []
    for (a, b), es in sorted(pair_edges.items()):
        best = next((e for e in es if "CONFLICT" in e.get("relation", "")), es[0])
        label = f"{best.get('relation','')} [{best.get('tier','')}]"
        if len(es) > 1:
            label += f" +{len(es)-1} more"
        conn = {"id": f"{a}-{b}", "from": a, "to": b, "label": label[:64]}
        if "CONFLICT" in best.get("relation", ""):
            conn["variant"] = "emphasis"
        connections.append(conn)
    # weave links: correspondence-graph -> each authority
    for auth, aid in auth_ids.items():
        connections.append({"id": f"weave-{aid}", "from": "correspondence-graph", "to": aid,
                            "label": "authority testimony"})

    for c in components:
        c.pop("pos", None)  # archify auto-layout places nodes; grid hints live in GROUPS order
    return {"schema_version": 1, "diagram_type": "architecture",
            "layout": {"mode": "auto"},
            "meta": {"title": "Birdye — systems & interconnectedness (auto-generated)",
                     "output": "viz/systems-map.html", "visual_preset": "signal-flow",
                     "quality_profile": "showcase"},
            "components": components, "boundaries": boundaries,
            "connections": connections}


def build_architecture() -> dict:
    modules = sorted(p.stem for p in (ROOT / "engine").glob("*.py")
                     if p.stem not in ("__init__",))
    comps = [
        {"id": "l1", "type": "cloud", "label": "L1 · Sky + Time",
         "sublabel": "Swiss Ephemeris · JPL DE440s cross-check · IERS ΔT",
         "pos": [40, 250], "size": [220, 64]},
        {"id": "l2", "type": "backend", "label": "L2 · Engine",
         "sublabel": f"{len(modules)} tradition-free modules",
         "pos": [320, 250], "size": [220, 64], "emphasis": True},
        {"id": "l3", "type": "backend", "label": "L3 · Truth Checker",
         "sublabel": "ASTRO/TEXT/RULE/LINK/HIST · VERIFIED→REFUTED",
         "pos": [600, 250], "size": [220, 64]},
        {"id": "l4", "type": "database", "label": "L4 · Systems",
         "sublabel": "one folder per stream · data.json + edges.json",
         "pos": [880, 110], "size": [220, 64]},
        {"id": "inbox", "type": "external", "label": "Teaching MDs (inbox/)",
         "sublabel": "full texts, preserved verbatim",
         "pos": [880, 390], "size": [220, 64]},
        {"id": "l5", "type": "frontend", "label": "L5 · Bird-Eye Viz",
         "sublabel": "concentric wheels · systems map · timeline",
         "pos": [1160, 250], "size": [220, 64]},
    ]
    conns = [
        {"id": "l1-l2", "from": "l1", "to": "l2", "label": "positions, ΔT, frames"},
        {"id": "l2-l3", "from": "l2", "to": "l3", "label": "computed claims"},
        {"id": "l3-l4", "from": "l3", "to": "l4", "label": "gated data only"},
        {"id": "inbox-l4", "from": "inbox", "to": "l4", "label": "refined per round"},
        {"id": "l4-l5", "from": "l4", "to": "l5", "label": "JSON is source of truth"},
        {"id": "l2-l5", "from": "l2", "to": "l5", "label": "live pointers"},
    ]
    return {"schema_version": 1, "diagram_type": "architecture",
            "meta": {"title": "Birdye — engine architecture L1→L5",
                     "output": "viz/architecture.html", "visual_preset": "signal-flow",
                     "quality_profile": "showcase"},
            "components": comps, "boundaries": [], "connections": conns}


def build_tree() -> dict:
    reg = json.loads((ROOT / "data/systems.json").read_text(encoding="utf-8"))
    systems = {s["slug"]: s for s in reg["systems"]}
    nodes = [{"id": "birdye", "label": "Birdye", "sublabel": "multi-stream astrology engine"}]
    placed = set()
    for gi, (gname, slugs) in enumerate(GROUPS):
        gid = f"g{gi}"
        nodes.append({"id": gid, "label": gname, "parent": "birdye"})
        for slug in slugs:
            if slug not in systems:
                continue
            s = systems[slug]
            sub = s["status"] + (f" · {s['conflicts_open']} conflicts" if s.get("conflicts_open") else "")
            nodes.append({"id": slug, "label": short_label(s), "parent": gid, "sublabel": sub})
            placed.add(slug)
    for slug, s in systems.items():
        if slug not in placed:
            nodes.append({"id": slug, "label": short_label(s), "parent": "birdye",
                          "sublabel": s["status"]})
    return {"schema_version": 1, "diagram_type": "tree",
            "meta": {"title": "Birdye — systems tree (auto-generated)",
                     "subtitle": "Every stream on one sky. Regenerated from data/systems.json after each round.",
                     "output": "viz/systems-tree.html", "quality_profile": "showcase"},
            "layout": {"direction": "down"}, "nodes": nodes}


def build_graph_html() -> Path:
    """Interactive interconnectedness graph (custom SVG; dense-graph safe).

    Era columns, tier-coloured curved edges, click a node for its
    edges + conflicts. Data embedded from the same registry/edges
    the Archify specs use — one source, regenerated each round.
    """
    m = build_map()
    payload = {"nodes": [{"id": c["id"], "label": c["label"], "sub": c.get("sublabel", "")}
                         for c in m["components"]],
               "edges": [{"from": c["from"], "to": c["to"], "label": c["label"],
                          "conflict": c.get("variant") == "emphasis"}
                         for c in m["connections"]],
               "groups": [{"label": b["label"], "wraps": b["wraps"]} for b in m["boundaries"]]}
    html = GRAPH_TEMPLATE.replace("/*PAYLOAD*/", json.dumps(payload))
    out = ROOT / "viz" / "systems-map.html"
    out.write_text(html, encoding="utf-8")
    return out


GRAPH_TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Birdye — Systems &amp; Interconnectedness</title>
<style>
 body{background:#0b0b0f;color:#e8e4d8;font-family:ui-monospace,Menlo,monospace;margin:20px}
 h1{font-size:15px;letter-spacing:.12em;text-transform:uppercase}
 .meta{font-size:12px;color:#9a958a;max-width:900px;line-height:1.6}
 #detail{position:fixed;right:16px;top:16px;width:340px;background:#14141c;border:1px solid #2c2c38;
  padding:12px;font-size:12px;line-height:1.6;max-height:90vh;overflow:auto}
 .node{cursor:pointer} .node rect{fill:#171722;stroke:#3a3a4a}
 .node text{fill:#e8e4d8;font-size:11px} .node .sub{fill:#8f8a7d;font-size:9px}
 .node.sel rect{stroke:#e8b93e;stroke-width:2}
 .edge{fill:none;stroke:#4a4a5e;stroke-width:1.2;opacity:.55}
 .edge.conflict{stroke:#d64545;stroke-width:1.8;opacity:.85}
 .edge.hl{stroke:#e8b93e;opacity:1;stroke-width:2}
 .glabel{fill:#8f8a7d;font-size:10px;letter-spacing:.18em}
</style></head><body>
<h1>Birdye · Systems &amp; Interconnectedness</h1>
<div class="meta">Auto-generated from <b>data/systems.json</b> + every <b>systems/*/edges.json</b> —
re-run <b>viz/build_systems_map.py</b> after each teaching round and the map adjusts itself.
Red edges = recorded conflicts (kept visible, never smoothed). Click a system for its edges.</div>
<svg id="g" width="1700" height="980"></svg>
<div id="detail">Click a system…</div>
<script>
const P = /*PAYLOAD*/;
const svg = document.getElementById('g'); const NS='http://www.w3.org/2000/svg';
function el(t,a){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);return e;}
const pos={}; const COLW=270, ROWH=86, X0=30, Y0=60, W=240, H=58;
P.groups.forEach((g,ci)=>{
  const t=el('text',{x:X0+ci*COLW+W/2,y:36,'text-anchor':'middle',class:'glabel'});
  t.textContent=g.label.toUpperCase(); svg.appendChild(t);
  g.wraps.forEach((id,ri)=>{ pos[id]=[X0+ci*COLW, Y0+ri*ROWH]; });
});
let extraCol=P.groups.length, extraRow=0;
P.nodes.forEach(n=>{ if(!pos[n.id]){ pos[n.id]=[X0+extraCol*COLW, Y0+extraRow*ROWH]; extraRow++; }});
const edgeEls=[];
P.edges.forEach(e=>{
  const a=pos[e.from], b=pos[e.to]; if(!a||!b) return;
  const x1=a[0]+W/2, y1=a[1]+H/2, x2=b[0]+W/2, y2=b[1]+H/2;
  const mx=(x1+x2)/2, my=(y1+y2)/2 - Math.min(120, Math.abs(x2-x1)*0.18);
  const p=el('path',{d:`M${x1},${y1} Q${mx},${my} ${x2},${y2}`, class:'edge'+(e.conflict?' conflict':'')});
  p.dataset.from=e.from; p.dataset.to=e.to; svg.appendChild(p); edgeEls.push(p);
});
const byId={}; P.nodes.forEach(n=>byId[n.id]=n);
P.nodes.forEach(n=>{
  const [x,y]=pos[n.id]; const g=el('g',{class:'node'});
  g.appendChild(el('rect',{x:x,y:y,width:W,height:H,rx:6}));
  const t=el('text',{x:x+10,y:y+22}); t.textContent=n.label; g.appendChild(t);
  const s=el('text',{x:x+10,y:y+40,class:'sub'}); s.textContent=n.sub; g.appendChild(s);
  g.addEventListener('click',()=>{
    document.querySelectorAll('.node.sel').forEach(x=>x.classList.remove('sel'));
    g.classList.add('sel');
    edgeEls.forEach(p=>p.classList.toggle('hl', p.dataset.from===n.id||p.dataset.to===n.id));
    const mine=P.edges.filter(e=>e.from===n.id||e.to===n.id);
    document.getElementById('detail').innerHTML =
      `<b>${n.label}</b><br>${n.sub}<br><br>` +
      (mine.length? mine.map(e=>`→ ${e.from===n.id? (byId[e.to]?.label||e.to) : (byId[e.from]?.label||e.from)}<br><span style="color:#9a958a">${e.label}</span>`).join('<br>') : 'No edges recorded yet.');
  });
  svg.appendChild(g);
});
</script></body></html>
"""


def render(spec: dict, json_name: str, html_name: str, kind: str = "architecture") -> Path:
    jp = ROOT / "viz" / json_name
    jp.write_text(json.dumps(spec, indent=1), encoding="utf-8")
    bin_path = os.environ.get(
        "ARCHIFY_BIN", "/home/hatch/workspace/tools/archify/archify/bin/archify.mjs")
    hp = ROOT / "viz" / html_name
    if Path(bin_path).exists():
        subprocess.run(["node", bin_path, "render", kind, str(jp), str(hp)],
                       check=True, capture_output=True, text=True)
    return hp


if __name__ == "__main__":
    m = build_map()
    print("systems map spec:", len(m["components"]), "nodes,", len(m["connections"]), "connections")
    (ROOT / "viz" / "systems-map.archify.json").write_text(json.dumps(m, indent=1), encoding="utf-8")
    print(build_graph_html())
    print(render(build_tree(), "systems-tree.archify.json", "systems-tree.html", kind="tree"))
    print(render(build_architecture(), "architecture.archify.json", "architecture.html"))
