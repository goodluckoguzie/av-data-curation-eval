# Autonomous Driving Data Curation and Evaluation

Can smart data selection beat random sampling at equal training budget for motion forecasting?

## Status

- Phase 1 (Weeks 1–12): Data curation + evaluation pipeline — **in progress**
- Phase 2 (Weeks 13–16): Perception mini-project — not started
- Phase 3 (Weeks 17–20): Prediction → planning impact — not started

See [ROADMAP.md](ROADMAP.md).

## Layout

```text
configs/
data/
experiments/
notebooks/
reports/
scripts/
src/
tests/
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/smoke_check.py
```

## Dataset

Uses [Waymo Open Dataset](https://waymo.com/open/) under its license terms.  
Raw data is not committed. Set local paths in `.env` or `configs/`.

## License

Code: MIT (`LICENSE`).  
Dataset: https://waymo.com/open/terms/
