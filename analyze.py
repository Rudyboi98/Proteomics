"""Run a synthetic example or supply a CSV with the same schema."""
import argparse
import csv
import math
from collections import defaultdict
from statistics import mean, median, stdev
from pathlib import Path
from xml.sax.saxutils import escape


def number(value):
    x = float(value)
    if not math.isfinite(x):
        raise ValueError("Expected a finite measurement")
    return x


title = 'Protein abundance and missingness'
metric = 'Difference of median log2 intensities (B minus A)'
schema = 'protein,sample,group,log2_intensity'
columns = 'protein,delta_median,n_A,n_B,missing_A,missing_B'


def summarize(group):
    observed = {"A": [], "B": []}
    missing = {"A": 0, "B": 0}
    for condition, value in group.values():
        if condition not in observed:
            raise ValueError("Group must be A or B")
        if value in ("", "NA"):
            missing[condition] += 1
        else:
            observed[condition].append(number(value))
    a, b = observed.values()
    if min(len(a), len(b)) < 2:
        raise ValueError("Each group needs two observed intensities per protein")
    return median(b)-median(a), len(a), len(b), missing["A"], missing["B"]


def plot(rows, path, synthetic):
    """Signed horizontal bars with a shared zero and symmetric scale."""
    peak = max(abs(r[1]) for r in rows) or 1
    height = 92 + 36 * len(rows)
    label = "Synthetic example" if synthetic else "Input data"
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{height}" font-family="sans-serif" fill="#15324b">',
           '<rect width="100%" height="100%" fill="#f4f8fa"/>',
           f'<text x="22" y="33" font-size="19" font-weight="bold">{title}</text>',
           f'<text x="22" y="56" font-size="13">{label} · {metric}</text>',
           f'<path d="M430 67 V{height-12}" stroke="#91a6b4"/>']
    for i, (name, value, *_) in enumerate(rows):
        y = 74 + i * 36
        w = 230 * abs(value) / peak
        x = 430 if value >= 0 else 430 - w
        color = "#087e79" if value >= 0 else "#bc4d27"
        svg.extend([f'<text x="22" y="{y+15}">{escape(name[:16])}</text>',
                    f'<rect x="{x}" y="{y}" width="{w}" height="20" rx="3" fill="{color}"/>',
                    f'<text x="742" y="{y+15}" text-anchor="end">{value:.3f}</text>'])
    path.write_text("".join(svg) + "</svg>", encoding="utf8")


def main():
    parser = argparse.ArgumentParser(description=title)
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument("--out", type=Path, default=Path("results"))
    args = parser.parse_args()
    source = args.input or Path(__file__).with_name("example.csv")
    groups = defaultdict(dict)
    with source.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        if next(reader, []) != schema.split(","):
            raise ValueError("Expected " + schema)
        for name, key, *values in reader:
            if not name.strip() or not key.strip() or key in groups[name] or len(values) != 2:
                raise ValueError("Invalid or duplicate row for " + name)
            groups[name][key] = values
    if not groups:
        raise ValueError("Empty input")
    rows = [(name, *summarize(group)) for name, group in sorted(groups.items())]
    args.out.mkdir(parents=True, exist_ok=True)
    with (args.out / "summary.csv").open("w", newline="", encoding="utf8") as stream:
        writer = csv.writer(stream)
        writer.writerow(columns.split(","))
        writer.writerows(rows)
    plot(rows[:20], args.out / "preview.svg", args.input is None)


if __name__ == "__main__":
    main()
