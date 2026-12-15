"""Read the two recorded accuracy series without smoothing or offsets."""
import math
from pathlib import Path
from statistics import mean

def series(path):
    rows = [line for line in path.read_text().splitlines() if line.strip()]
    if len(rows) != 2:
        raise ValueError(f"{path.name}: expected train and test rows")
    train, test = [[float(x) for x in row.split(",")] for row in rows]
    if not test or len(train) != len(test):
        raise ValueError(f"{path.name}: inconsistent epoch counts")
    if not all(math.isfinite(x) and 0 <= x <= 100 for x in train + test):
        raise ValueError(f"{path.name}: invalid percentage")
    return train, test

if __name__ == "__main__":
    print("file | epochs | peak test (%) | first peak epoch | last 50 mean (%)")
    for path in sorted((Path(__file__).parent / "logs").glob("*.txt")):
        _, test = series(path)
        peak = max(test)
        print(f"{path.name} | {len(test)} | {peak:.3f} | {test.index(peak)+1} | {mean(test[-50:]):.3f}")
