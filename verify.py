"""Compare a new run to the archived stream, allowing ties to change order."""
from pathlib import Path
import numpy as np

root = Path(__file__).resolve().parent


def load(path):
    t, x, y, p = np.loadtxt(path).T
    if not (np.all(np.diff(t) >= 0) and np.all((0 <= t) & (t <= 1))):
        raise ValueError(f"Invalid timestamps in {path}")
    order = np.lexsort((t, p, y, x))
    return np.stack((x, y, p, t))[:, order]


if __name__ == "__main__":
    original = load(root / "docs/reference-events.txt.gz")
    current = load(root / "experiment_01/events.txt")
    np.testing.assert_array_equal(current[:3], original[:3])
    print("Event counts match for every pixel and polarity.")
    print("Maximum absolute timestamp difference (seconds):",
          np.max(np.abs(current[3] - original[3])))
