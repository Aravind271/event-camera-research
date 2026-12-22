"""Run the seven steps with the included frames, without opening plot windows."""
import os
from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    folder = Path(__file__).resolve().parent / "experiment_01"
    for step in range(1, 8):
        print(f"\nStep {step} of 7", flush=True)
        subprocess.run([sys.executable, f"step{step}.py"], cwd=folder,
                       env=dict(os.environ, MPLBACKEND="Agg"), check=True)
