"""Reproducible multi-panel visualisation of fictional measurement records.

Inspired by a multi-panel scientific figure from Carla's thesis.
The layout is adapted; all labels, measurements and values are invented.
No biological samples or experimental design are represented.
"""
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from table_io import read_numeric_column
from table_layout import validate_unique

ROOT = Path(__file__).resolve().parent
GROUPS = ("Group A", "Group B", "Group C", "Group D")
COLORS = ("#A5D6A7", "#AAA274", "#B51223", "#2145A6")
MARKERS = ("o", "o", "s", "^")
VISITS = np.arange(1, 9)
N = 9


def generate_records(path):
    """Create illustrative values from a fixed random seed."""
    rng = np.random.default_rng(314159)
    rows = []
    for g, group in enumerate(GROUPS):
        for i in range(N):
            ident = f"demo-{g+1}-{i+1:02d}"
            offset = rng.normal(0, 1.7)
            for visit in VISITS:
                value = 20 + 2.2 * (visit - 1) + np.sin(visit + g) * 2 + g * 2 + offset + rng.normal(0, 1.4)
                rows.append((f"{ident}-v{visit}", ident, group, "series", visit, round(value, 4)))
            for j, (mu, sigma) in enumerate(((42, 5), (14, 2.4), (78, 9))):
                value = max(0, rng.normal(mu + (g - 1.5) * sigma * 0.7 * (-1)**j, sigma))
                rows.append((f"{ident}-e{j+1}", ident, group, f"endpoint_{j+1}", "", round(value, 4)))
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(("record", "sample", "group", "measure", "visit", "value"))
        writer.writerows(rows)


def load_records(path):
    rows = read_numeric_column(path, "value")
    validate_unique(rows, "record")
    assert len(rows) == len(GROUPS) * N * (len(VISITS) + 3)
    if any(r["value"] is None or not np.isfinite(r["value"]) for r in rows):
        raise ValueError("Non-numeric or non-finite value")
    return rows


def select(rows, group, measure, visit=None):
    values = [r["value"] for r in rows if r["group"] == group and r["measure"] == measure
              and (visit is None or int(r["visit"]) == visit)]
    if len(values) != N:
        raise ValueError("Unexpected group count")
    return np.asarray(values)


def stats(values):
    return values.mean(), values.std(ddof=1)


def style_axis(ax, letter, title):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_linewidth(1.05)
    ax.tick_params(length=4, width=1, labelsize=9)
    ax.grid(axis="y", color="#E7E9EC", linewidth=.7)
    ax.set_axisbelow(True)
    ax.set_title(title, loc="left", fontsize=12, fontweight="bold", pad=10)
    ax.text(-.09 if letter != "A" else -.04, 1.06, letter, transform=ax.transAxes, fontweight="bold", fontsize=16,
            va="bottom", ha="right", clip_on=False)


def endpoint_panel(ax, rows, index, letter, title, color_seed):
    rng = np.random.default_rng(color_seed)
    for g, (group, color, marker) in enumerate(zip(GROUPS, COLORS, MARKERS)):
        values = select(rows, group, f"endpoint_{index}")
        mean, sd = stats(values)
        x = g + rng.uniform(-.14, .14, len(values))
        ax.scatter(x, values, c=color, marker=marker, s=34, edgecolor="#364152",
                   linewidth=.38, zorder=3)
        ax.errorbar(g, mean, yerr=sd, fmt="none", color="#253142",
                    capsize=4, linewidth=1.4, zorder=4)
        ax.plot([g-.22, g+.22], [mean, mean], color="#253142", lw=1.8, zorder=5)
    ax.set_xticks(range(len(GROUPS)), GROUPS)
    ax.set_xlim(-.5, len(GROUPS)-.5)
    ax.set_ylabel("Measurement (a.u.)", fontweight="medium")
    ax.set_ylim(bottom=0)
    style_axis(ax, letter, title)


def render(rows, output):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.labelsize": 10,
                         "text.color": "#202B38", "axes.labelcolor": "#202B38",
                         "xtick.color": "#202B38", "ytick.color": "#202B38"})
    fig = plt.figure(figsize=(11, 9.5), facecolor="white")
    gs = fig.add_gridspec(3, 2, height_ratios=[1.3, 1, 1],
                          width_ratios=[1.25, 1], hspace=.63, wspace=.45,
                          left=.11, right=.95, top=.84, bottom=.11)
    a = fig.add_subplot(gs[0, :])
    b = fig.add_subplot(gs[1:, 0])
    c = fig.add_subplot(gs[1, 1])
    d = fig.add_subplot(gs[2, 1])

    for g, (group, color, marker) in enumerate(zip(GROUPS, COLORS, MARKERS)):
        means, sds = np.array([stats(select(rows, group, "series", visit))
                               for visit in VISITS]).T
        a.errorbar(VISITS + (g-1.5)*.055, means, yerr=sds, color=color,
                   marker=marker, markeredgecolor="#364152", markeredgewidth=.45,
                   markersize=5, linewidth=1.6, capsize=3, label=group, alpha=.95)
    a.set_xticks(VISITS)
    a.set_xlabel("Observation index")
    a.set_ylabel("Measurement (a.u.)", fontweight="medium")
    a.legend(ncol=4, frameon=False, loc="upper left", fontsize=9)
    style_axis(a, "A", "Repeated measurements")
    endpoint_panel(b, rows, 1, "B", "Endpoint 1", 21)
    endpoint_panel(c, rows, 2, "C", "Endpoint 2", 22)
    endpoint_panel(d, rows, 3, "D", "Endpoint 3", 23)

    fig.text(.11, .953, "Scientific measurement summary", fontsize=23,
             fontweight="bold", color="#192635")
    fig.text(.11, .921, "SYNTHETIC DATA  •  Repeated measurements and endpoint distributions",
             fontsize=10.5, color="#536478")
    fig.text(.11, .048, "A: mean ± sample SD at each observation index. B–D: individual records, mean (line) and sample SD.\n"
                        "Nine fictional records per group; arbitrary units. No research data or experimental conditions.",
             fontsize=9, color="#536478", linespacing=1.5)
    fig.savefig(output, dpi=220, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    dataset = ROOT / "synthetic_measurements.csv"
    generate_records(dataset)
    records = load_records(dataset)
    render(records, ROOT / "synthetic_multi_panel.png")
    print(f"Validated {len(records)} fictional records; generated synthetic_multi_panel.png")
