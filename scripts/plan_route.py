#!/usr/bin/env python3
"""Plan a multi-week, hotel-based cycling tour from a town list.

Input JSON:
{
  "name": "example-tour",
  "start_date": "2028-09-05",
  "daily_km_target": 70,
  "daily_km_max": 95,
  "daily_climb_max_m": 900,
  "rest_every_days": 6,
  "lodging_per_night": 180,
  "food_per_day": 120,
  "currency": "CNY",
  "towns": [
    {"name": "Town A", "km_from_prev": 0, "climb_m": 0},
    {"name": "Town B", "km_from_prev": 68, "climb_m": 420}
  ]
}

Output: day-by-day stages with rest days inserted, totals, budget,
and warnings for stages over the rider's limits. Metric only.
Stdlib only. Exit 1 if any stage exceeds a hard limit.
"""
import argparse
import json
import sys
from datetime import date, timedelta
from pathlib import Path


def plan(cfg):
    towns = cfg["towns"]
    rest_every = cfg.get("rest_every_days", 6)
    km_max = cfg.get("daily_km_max", 95)
    climb_max = cfg.get("daily_climb_max_m", 900)
    start = date.fromisoformat(cfg["start_date"]) if cfg.get("start_date") else None

    stages, warnings = [], []
    day = 0
    since_rest = 0
    for i, town in enumerate(towns[1:], 1):
        if since_rest >= rest_every:
            day += 1
            stages.append({"day": day, "kind": "rest",
                           "town": towns[i - 1]["name"], "km": 0, "climb_m": 0})
            since_rest = 0
        day += 1
        km, climb = town["km_from_prev"], town.get("climb_m", 0)
        stages.append({"day": day, "kind": "ride",
                       "from": towns[i - 1]["name"], "to": town["name"],
                       "km": km, "climb_m": climb})
        since_rest += 1
        if km > km_max:
            warnings.append(f"day {day}: {km} km exceeds max {km_max} km "
                            f"({towns[i-1]['name']} -> {town['name']}); "
                            "add an overnight town or accept a hard day")
        if climb > climb_max:
            warnings.append(f"day {day}: {climb} m climbing exceeds "
                            f"{climb_max} m; consider splitting")
        if km < cfg.get("daily_km_target", 70) * 0.5:
            warnings.append(f"day {day}: only {km} km — merge with a "
                            "neighbour stage unless terrain forces it")

    for s in stages:
        if start:
            s["date"] = (start + timedelta(days=s["day"] - 1)).isoformat()
    total_km = sum(s["km"] for s in stages)
    total_climb = sum(s["climb_m"] for s in stages)
    nights = len(stages)
    budget = {
        "lodging": nights * cfg.get("lodging_per_night", 0),
        "food": nights * cfg.get("food_per_day", 0),
    }
    budget["total"] = sum(budget.values())
    return stages, warnings, {
        "riding_days": sum(1 for s in stages if s["kind"] == "ride"),
        "rest_days": sum(1 for s in stages if s["kind"] == "rest"),
        "total_km": total_km, "total_climb_m": total_climb,
        "avg_km_per_riding_day": round(total_km / max(1, len(towns) - 1), 1),
        "budget": budget, "currency": cfg.get("currency", ""),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    stages, warnings, summary = plan(cfg)
    if args.json:
        print(json.dumps({"stages": stages, "warnings": warnings,
                          "summary": summary}, indent=2, ensure_ascii=False))
    else:
        print(f"Tour: {cfg.get('name', '(unnamed)')}\n")
        for s in stages:
            when = s.get("date", f"day {s['day']}")
            if s["kind"] == "rest":
                print(f"{when}  REST  {s['town']}")
            else:
                print(f"{when}  {s['km']:>5} km  {s['climb_m']:>5} m  "
                      f"{s['from']} -> {s['to']}")
        print(f"\n{summary['riding_days']} riding + {summary['rest_days']} rest days, "
              f"{summary['total_km']} km, {summary['total_climb_m']} m climbing, "
              f"avg {summary['avg_km_per_riding_day']} km/day")
        b = summary["budget"]
        print(f"Budget: lodging {b['lodging']} + food {b['food']} = "
              f"{b['total']} {summary['currency']}")
        for w in warnings:
            print(f"[WARN] {w}")
    sys.exit(1 if any("exceeds" in w for w in warnings) else 0)


if __name__ == "__main__":
    main()
