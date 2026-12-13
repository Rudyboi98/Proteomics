# Protein abundance and missingness

Compare two independent groups using normalized protein-level log2 intensities. Include one row for each expected sample per protein. Mark missing values with NA or an empty field. An omitted row cannot be counted as missing.

Prot_B has one missing A measurement. Its observed medians are 10 and 8, giving a difference of −2. The script keeps zeros and performs no imputation. It stops if either group has fewer than two observations for any protein. Missingness can bias these descriptive comparisons. No significance test or peptide inference is performed.

![Difference of median log2 intensities (B minus A) on synthetic data](sample/preview.svg)

## Run locally

Use Python 3.10 or newer. No packages or network access required. From this directory run

```sh
python analyze.py
python -m unittest -v
```

Compare the output in `results/` with [the example summary](sample/summary.csv). For a separate local CSV run `python analyze.py my_data.csv --out results`. Use the exact header below and one unique row per combination of the first two columns.

```csv
protein,sample,group,log2_intensity
```

The summary covers every group. The chart shows the first 20 in alphabetical order. Use short identifiers for the chart. Keep private data and derived outputs outside version control.

All bundled measurements are invented for teaching. They have no connection to a research cohort or experiment.
