# Autonomous Driving Data Curation and Evaluation

Research-engineering project aligned with Waymo-style **data selection**, **evaluation**, and **system impact** work.

**Repo:** `av-data-curation-eval`

**Question we answer:**  
Can smart data selection beat random sampling at equal training budget for autonomous driving motion forecasting?

## Status

- Phase 1 (Weeks 1–12): Data curation + evaluation pipeline — **in progress**
- Phase 2 (Weeks 13–16): Perception mini-project — not started
- Phase 3 (Weeks 17–20): Prediction → planning impact — not started

See [ROADMAP.md](ROADMAP.md) for the full plan.

## Repo layout

```text
av-data-curation-eval/
├── configs/          # experiment configs
├── data/             # local data pointers / manifests (no raw Waymo dumps)
├── experiments/      # run logs, metrics, artifacts
├── notebooks/        # exploration notebooks
├── reports/          # written findings
├── scripts/          # CLI entrypoints
├── src/              # library code
└── tests/            # unit tests
```

## Quick start (Week 1)

```bash
cd av-data-curation-eval
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/smoke_check.py
```

## Dataset note

This project uses the [Waymo Open Dataset](https://waymo.com/open/) under its license terms.  
Raw dataset files are **not** committed here. Keep local paths in `configs/` or env vars.

## License

Code in this repo: MIT (see `LICENSE`).  
Waymo Open Dataset: separate terms — https://waymo.com/open/terms/
