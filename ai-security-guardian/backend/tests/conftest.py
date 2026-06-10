import sys
from pathlib import Path

# Ensure backend package root is on sys.path so tests can import modules like
# `services.risk_engine` when pytest is run from the repository root.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
