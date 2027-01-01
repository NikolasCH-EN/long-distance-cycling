---
name: long-distance-cycling
version: 1.0.0
description: Plan a multi-week, hotel-based long-distance cycling tour — daily stages between overnight towns, climbing load, rest days, and budget. Use when the user wants to plan a long bike tour, split a route into daily stages, check whether daily distance or climbing is realistic, or budget a multi-week ride. Metric units throughout.
---

# Long-Distance Cycling Tour Planning

Single-day ride planners are everywhere. Multi-week touring is a
different problem: overnight towns must exist where the day ends,
climbing accumulates, rest days decide whether week three happens,
and the budget is lodging-dominated. This skill plans that tour.

## Workflow

1. **Rider first.** Daily distance they have actually ridden loaded,
   climbing tolerance, hotel vs camping, solo or group, fixed dates
   or flexible, budget ceiling. A plan built on aspirational fitness
   fails on day four. Default starting point for a fit recreational
   rider, hotel-based: 60–80 km/day, rest every 5–7 days.
2. **Towns before lines.** List overnight towns along the corridor
   with real lodging. Stage endpoints are towns, not arbitrary
   distance marks. Check each gap: a 120 km gap with no town is a
   route problem, not a fitness problem.
3. **Build the config and run the planner.**
   `python3 scripts/plan_route.py tour.json` (shape in
   `examples/tour.json`). Fix every warning: stages over the
   distance/climbing max get an added overnight or an explicit
   hard-day decision; half-days get merged unless terrain forces them.
4. **Load shape.** Hard climbing days should not stack back-to-back;
   put the biggest climb after a rest day or a short day. The first
   three days run 10–20% under target while the body adapts.
5. **Budget honestly.** Lodging is the dominant cost on hotel tours;
   food second. Add a contingency line (repairs, a train bailout,
   one unplanned rest day) of 10–15%. State currency and what is
   excluded (transport to start, gear).
6. **Bailout options.** For each week, note the nearest rail/bus
   exit. A tour you can leave is a tour you can start.
7. **Deliver** the day table (date, from→to, km, climbing, rest),
   totals, budget, warnings resolved or accepted, and open
   decisions. Flag which distances are schematic estimates needing
   map verification before departure.

## Rules

- Metric only: km, m, °C. Convert silently if the user gives miles.
- Never present schematic town-to-town distances as surveyed truth;
  label estimates and say what to verify.
- Weather and season are planning inputs, not afterthoughts:
  heat, monsoon, snow passes, and daylight hours change stage length.
- Do not book anything. Research and plan; the rider books.
- Safety: traffic exposure on trunk roads, tunnel/bridge
  prohibitions for bicycles, and water/food gaps over 40 km must be
  called out per stage where known; say when unknown.

See `references/` for stage design, budgeting, packing, and
on-road decision rules.
