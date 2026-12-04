#!/usr/bin/env python3
"""Week 1 smoke check: verify repo imports and config load."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import yaml
from av_curation import __version__


def main() -> None:
    config_path = ROOT / "configs" / "default.yaml"
    with config_path.open() as f:
        cfg = yaml.safe_load(f)

    print(f"av_curation version: {__version__}")
    print(f"project: {cfg.get('project')}")
    print(f"phase/week: {cfg.get('phase')}/{cfg.get('week')}")
    print("smoke_check: OK")


if __name__ == "__main__":
    main()
