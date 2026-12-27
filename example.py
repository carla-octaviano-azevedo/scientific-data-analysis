"""Fictional data and a scatter illustration; no experimental measurements."""
import csv
import random
from pathlib import Path
from tempfile import TemporaryDirectory

import matplotlib.pyplot as plt
from table_io import read_numeric_column
from table_layout import group_tokens, validate_unique

rng = random.Random(17)
# Artificial coordinates for visualization only; not cytometry measurements.
points = [(rng.gauss(2, .65), rng.gauss(3, .75)) for _ in range(300)]
points += [(rng.gauss(6, .95), rng.gauss(6, .85)) for _ in range(300)]

with TemporaryDirectory() as directory:
    path = Path(directory) / "fictional.csv"
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["record", "measurement_a", "measurement_b"])
        writer.writerows((f"demo_{i}", x, y) for i, (x, y) in enumerate(points))
    a = read_numeric_column(path, "measurement_a")
    b = read_numeric_column(path, "measurement_b")
    validate_unique(a, "record")
    assert len(a) == len(b) == 600
    assert group_tokens([{"x": 120, "text": "right"}, {"x": 10, "text": "left"}],
                        [100]) == ["left", "right"]
    x = [row["measurement_a"] for row in a]
    y = [row["measurement_b"] for row in b]

fig, ax = plt.subplots(figsize=(7, 5), layout="constrained")
ax.scatter(x, y, color="#287C8E", alpha=.48, s=16, edgecolors="none")
ax.set(xlabel="Measurement A (arbitrary units)", ylabel="Measurement B (arbitrary units)",
       title="Synthetic scatter illustration\nFICTIONAL DATA | visualization only")
ax.spines[["right", "top"]].set_visible(False)
ax.grid(alpha=.15)
fig.savefig("synthetic_scatter.png", dpi=180)
plt.close(fig)
print("Synthetic example passed; saved synthetic_scatter.png")
