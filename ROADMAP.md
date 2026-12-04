# Autonomous Driving Data Curation and Evaluation — Roadmap (20 Weeks)

## Phase 1 — Weeks 1–12: Flagship
**Data curation + evaluation pipeline**

| Week | Focus | Done when |
|------|-------|-----------|
| 1 | Env + problem definition + repo skeleton | Smoke check runs |
| 2 | Baseline train/eval on small subset | Baseline metrics table |
| 3 | Data profiling | `reports/data_profile_v1.md` |
| 4 | Scenario tagging | Tagged metadata + validation notes |
| 5 | Selection: random + diversity | Controlled comparison |
| 6 | Selection: difficulty | 3-method comparison report |
| 7 | Advanced selection (influence/proxy) | Advanced method benchmark |
| 8 | Scaling study (10/25/50/100%) | Scaling plots + conclusions |
| 9 | Slice-based evaluation | Slice metrics table |
| 10 | Failure analysis toolkit | 10–15 case writeups |
| 11 | Engineering hardening | CLI + configs + basic tests |
| 12 | Final packaging | Polished README + demo + report |

## Phase 2 — Weeks 13–16: Perception
Error analysis + one targeted improvement (camera-only or 3D semseg).

## Phase 3 — Weeks 17–20: System impact
Prediction → planning / closed-loop proxy metrics.

## Weekly cadence

- Mon: plan experiment
- Tue/Wed: implement + run
- Thu: analyze + write findings
- Fri: cleanup, document, push, weekly log
