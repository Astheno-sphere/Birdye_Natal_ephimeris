"""CLI — `python -m engine.cli now|natal|check`

Examples:
  python -m engine.cli now
  python -m engine.cli natal --date 1990-01-01 --time 12:00:00 --tz Europe/Oslo --lat 62.74 --lon 7.16
  python -m engine.cli check
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import sys
from pathlib import Path

from .checker import validate_mansions_dataset, validate_systems_registry
from .ephemeris import sun_moon
from .mansions import DATASET, moon_mansion_now
from .natal import natal_chart
from .timekeeping import local_to_utc, time_record

ROOT = Path(__file__).resolve().parent.parent


def cmd_now(_args) -> int:
    now = _dt.datetime.now(_dt.UTC)
    sm = sun_moon(now)
    mm = moon_mansion_now(now)
    print(json.dumps({"time": time_record(now), "sun_moon": sm, "moon_mansion": mm},
                     indent=2, ensure_ascii=False))
    return 0


def cmd_natal(args) -> int:
    utc = local_to_utc(args.date, args.time, args.tz)
    chart = natal_chart(utc, args.lat, args.lon, args.houses, args.tz)
    print(json.dumps(chart, indent=2, ensure_ascii=False))
    return 0


def cmd_check(_args) -> int:
    m = validate_mansions_dataset(DATASET)
    r = validate_systems_registry(ROOT / "data" / "systems.json")
    print(json.dumps({"mansions_dataset": m, "systems_registry": r}, indent=2, ensure_ascii=False))
    return 0 if (m["pass"] and r["pass"]) else 1


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="birdye", description="Birdye natal ephemeris engine")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("now", help="live sky + Moon mansion")
    n = sub.add_parser("natal", help="natal chart JSON")
    n.add_argument("--date", required=True, help="YYYY-MM-DD (local)")
    n.add_argument("--time", required=True, help="HH:MM:SS (local)")
    n.add_argument("--tz", required=True, help="IANA zone, e.g. Europe/Oslo")
    n.add_argument("--lat", type=float, required=True)
    n.add_argument("--lon", type=float, required=True)
    n.add_argument("--houses", default="placidus")
    sub.add_parser("check", help="run dataset gates")
    args = p.parse_args(argv)
    return {"now": cmd_now, "natal": cmd_natal, "check": cmd_check}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
