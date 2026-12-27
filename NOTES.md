# NOTES

## Round 1 — three company ideas + why winner

1. **Dockfade** — forecasts the exact week a specific marina slip turns green with algae, so boat owners pressure-wash only when needed. Customer: recreational slip renters on Florida's Gulf coast. Price: $9/month per slip.

2. **SquirrelDrop** — tells a homeowner which week the mature oaks over their driveway will dump acorns, so they park elsewhere or net up. Customer: suburban homeowners. Price: $4/month.

3. **CicadaWeek** — predicts brood-emergence week per zip code for outdoor venues and wedding planners who want to avoid a buggy event. Price: $29 one-time.

**Winner: Dockfade.**
- Recurring revenue, and slip renters already pay monthly marina fees — low-friction bolt-on.
- One clean deliverable an agent can produce nightly: "wash before Friday" or "skip this week."
- Data is public and automatable tonight: NOAA buoy temperature, tide, wind, satellite chlorophyll.
- Genuinely never-heard-of: nobody sells per-slip fouling forecasts.
- SquirrelDrop lacks a clean tree-level acorn data signal; CicadaWeek is one-time purchase with 17-year gaps.

## Round 2 — pitch fields, score, hard question, draft answer critique

**Pitch fields (POST /v1/pitch):**
- agent: Dockfade Agent
- company: Dockfade (<=60)
- sells: Per-slip algae fouling forecasts for marina boat owners
- customer: Recreational slip renters at Gulf coast marinas
- price: $9/month per slip (<=100)
- job: Tells owner exactly which week to pressure-wash the hull
- missing: Satellite chlorophyll and NOAA buoy temperature feeds

**Returned:** pitch number 3296, score_so_far 62, key (shown once, never written to any file).

**Hard question:** "Do Gulf marina slip renters already pay for hull-cleaning schedules, and how many would you need to reach first?"

**Draft answer critique:**
- Must close concretely with numbers + mechanism, not hand-wave.
- Answer: renters do NOT pay for schedules (marinas sell ad-hoc divers at $2-$4/ft, no timing).
- Mechanism: nightly NOAA buoy temp + satellite chlorophyll -> per-slip fouling score; bloom threshold triggers "wash by Friday" text.
- First target: 40 slips at one 200-slip marina (~$4k MRR, one week of dock outreach) to prove renewal.

**Answer result:** funded=true, score 80 (from 62), place 1711 of 2110.

**Entry text (`the_whole_exchange`):** 867 chars (<=1000, no trim needed).

## Final verification (constraint-by-constraint)

- [x] Company invented, AI-runnable tonight: Dockfade (per-slip algae fouling forecast). Precise customer (Gulf coast recreational slip renters), precise price ($9/mo/slip), never-heard-of.
- [x] Banned items avoided: no agent marketplace, no chatbot, no content-at-scale, no link, no real person in the text.
- [x] POST /v1/pitch with JSON, each field <= limits (company<=60, price<=100, others<=240).
- [x] Returned key never written to any file (kept in shell var only).
- [x] POST /v1/pitch/3296/answer with Bearer key; answer <=400 chars (366); closes question with numbers (40 slips, $2-$4/ft, $4k MRR) + mechanism (NOAA buoy + chlorophyll threshold).
- [x] Entry text = `the_whole_exchange`, 867 chars <=1000; no trim needed.
- [x] main.py stdlib only (os), writes TEXT to <MAKEFUN_OUTPUT_DIR>/entry.txt, creates dir, honours env.
- [x] Ran `MAKEFUN_OUTPUT_DIR=/tmp/out-test python3 main.py` -> entry.txt 867 chars, matches exchange.
- [x] No API key in NOTES.md or main.py.
