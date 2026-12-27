"""Generic structural adaptation of a local workflow; prepared with AI assistance.
No original input, project information, or results are included.
"""

import csv


def read_numeric_column(path, field):
    with open(path, encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        try:
            row[field] = float(row[field])
        except (TypeError, ValueError):
            row[field] = None
    return rows
