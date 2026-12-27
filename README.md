# Scientific data analysis

**Carla Octaviano Azevedo**

A curated portfolio of Python script structures for tabular data processing, quality checks and scientific visualization. Adaptations and illustrative examples were prepared with AI assistance.

## Demonstration: scatter visualization

![Synthetic scatter illustration](synthetic_scatter.png)

A reproducible, entirely fictional two-dimensional scatter inspired by the presentation of flow cytometry figures. It demonstrates tabular input, numeric conversion, identifier validation and plotting. It is not flow cytometry data and does not represent any experimental samples, parameters, gating or results.

```sh
python -m pip install matplotlib
python example.py
```

Run from the repository root. The script generates the figure above from seeded synthetic values and checks the input and table-layout utilities.

## Files

- `table_io.py` — generic numeric import.
- `table_layout.py` — token grouping and identifier validation.
- `example.py` — standalone synthetic demonstration.

## Scope and data privacy

Selected, sanitized adaptations only. No raw research data, research-specific identifiers, parameters, study objectives, original project documentation, local paths, results or previous repository history are included.
