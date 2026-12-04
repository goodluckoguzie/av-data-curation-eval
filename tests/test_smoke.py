from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from av_curation import __version__


def test_version():
    assert __version__ == "0.1.0"
