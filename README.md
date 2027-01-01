<p align="center">
  <img src="assets/banner.svg" alt="Long-Distance Cycling — multi-week hotel-based tour planning" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
  <img src="https://img.shields.io/badge/version-1.0.0-green" alt="version 1.0.0">
  <img src="https://img.shields.io/badge/python-stdlib%20only-yellow" alt="Python stdlib only">
  <img src="https://img.shields.io/badge/units-metric%20only-teal" alt="metric units only">
  <img src="https://img.shields.io/badge/works%20with-Claude%20Code%20%7C%20Codex%20%7C%20Cursor-purple" alt="works with Claude Code, Codex, Cursor">
</p>

# long-distance-cycling

**An Agent Skill for planning a multi-week, hotel-based cycling tour — daily stages between overnight towns, climbing load, rest days, and an honest budget.**

Single-day ride planners are everywhere. Multi-week touring is a different problem:

- **Overnight towns must exist where the day ends.** A stage is anchored by lodging, not by an arbitrary distance mark. A 120 km gap with no town is a route problem, not a fitness problem.
- **Climbing accumulates.** Two 900 m days back-to-back end tours in week two, not day one.
- **Rest days decide whether week three happens** — and a rest day only counts in a town with laundry, food, and ideally a bike shop.
- **The budget is lodging-dominated**, and most tour budgets forget contingency: repairs, one unplanned rest day, a train bailout.

This skill encodes that planning discipline, with a planner script that turns a town list into a dated day-by-day itinerary and flags every stage that breaks the rider's limits.

---

## How it works

<p align="center">
  <img src="assets/flow.svg" alt="Rider, towns, stages, rest, budget" width="92%">
</p>

| Stage | What the agent does |
|---|---|
| **Rider** | Establishes real loaded daily range, climbing tolerance, hotel vs camping, dates, budget ceiling |
| **Towns** | Lists overnight towns with real lodging along the corridor; gaps with no town are flagged as route problems |
| **Stages** | Builds the config, runs the planner, fixes every over-limit stage |
| **Rest** | Inserts rest every 5–7 riding days in towns worth a day; biggest climb goes after rest, not before |
| **Budget** | Lodging + food + 10–15% contingency, currency and exclusions stated |

## Quick start

Install the folder wherever your agent loads skills, then ask:

> "我想骑行三周，每天大概 70 公里，住酒店，帮我规划。"
> "Split this 2,000 km route into daily stages with rest days."
> "Is 140 km in one day realistic on a loaded tour?"

### Run the planner standalone

```bash
python3 scripts/plan_route.py examples/tour.json
```

```text
Tour: coast-to-mountains-example

2028-09-05     66 km    210 m  Start City -> River Town
2028-09-06     72 km    340 m  River Town -> Lake Town
...
2028-09-11  REST  Plain Town
...

8 riding + 1 rest days, 538 km, 3730 m climbing, avg 67.2 km/day
Budget: lodging 1620 + food 1080 = 2700 CNY
```

Stages over your distance or climbing max produce warnings and a non-zero exit code, so the planner drops into CI or a pre-departure checklist as-is.

## What's inside

```text
long-distance-cycling/
├── SKILL.md                            # workflow + rules
├── README.md                           # you are here
├── LICENSE                             # MIT
├── assets/
│   ├── banner.svg
│   └── flow.svg
├── scripts/
│   └── plan_route.py                   # stage planner, stdlib only
├── references/
│   ├── stage-design.md                 # distance/climbing/rest rules
│   ├── budgeting.md                    # lodging-dominated budgets
│   ├── packing-and-spares.md           # hotel touring kit, 5-8 kg
│   └── on-road-decisions.md            # pain, weather, bailouts
├── examples/
│   └── tour.json                       # a valid tour config
└── evals/
    └── test-prompts.md                 # fresh-agent test prompts
```

## Principles

- **Towns before lines.** Lodging anchors the stage; distance follows.
- **Plan on real fitness**, not aspirational fitness. First three days run under target.
- **Rest before regret.** Scheduled rest beats forced rest.
- **Estimates labeled.** Schematic town-to-town distances are flagged for map verification, never presented as surveyed truth.
- **Metric only.** km, m, °C.
- **The rider books.** The skill plans and researches; it never books lodging or transport.

## Contributing

Tour reports welcome — especially stage-design rules that only show up after week two, and bailout patterns by region. If a tour broke on you, that story is a warning waiting to be written.

## License

MIT © NikolasCH-EN
