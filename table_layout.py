"""Generic structural adaptation of a local workflow; prepared with AI assistance.
No original input, project information, or results are included.
"""

from bisect import bisect_right


def group_tokens(tokens, column_boundaries):
    boundaries = sorted(column_boundaries)
    cells = [[] for _ in range(len(boundaries) + 1)]
    for token in sorted(tokens, key=lambda item: item["x"]):
        col = bisect_right(boundaries, token["x"])
        cells[col].append(token["text"])
    return [" ".join(cell) for cell in cells]


def validate_unique(rows, key):
    values = [row[key] for row in rows]
    if len(set(values)) != len(values):
        raise ValueError("Duplicate identifiers")
