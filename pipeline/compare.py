"""Compare the tables on disk with the published ones in the last commit. Any number that moved by more than 1 in a million stops the run."""
import io
import subprocess
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent

files = subprocess.run(["git", "ls-files", "data/*.csv", "results/*.csv"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
moved = []
for name in files:
    old = subprocess.run(["git", "show", f"HEAD:{name}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    try:
        pd.testing.assert_frame_equal(pd.read_csv(io.StringIO(old), low_memory=False), pd.read_csv(ROOT / name, low_memory=False), rtol=1e-6)
    except AssertionError as error:
        moved.append(f"{name}: {str(error).splitlines()[0]}")
print(f"{len(files) - len(moved)} of {len(files)} tables are the same as the published ones.")
sys.exit("\n".join(moved) if moved else 0)
