"""Run with Python 3 after installing pandas and matplotlib."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
out = root / "results"
out.mkdir(exist_ok=True)
raw = pd.read_csv(root / "data/raw_scores.csv", dtype=str)
data = raw.apply(lambda column: column.str.strip()).replace("", pd.NA)
for column in data.filter(regex="^score"):
    data[column] = pd.to_numeric(data[column], errors="raise")
    if data[column].isin([float("inf"), float("-inf")]).any():
        raise ValueError(f"Infinite score in {column}")
data.isna().sum().rename("missing_rows").to_csv(out / "missing_values.csv")
data = data.drop_duplicates().copy()
for key in ["accession", "hgvs_nt"]:
    if data[key].isna().any() or data[key].duplicated().any():
        raise ValueError(f"Review missing or conflicting {key} before continuing.")
if data.score.isna().any():
    raise ValueError("Review missing primary scores before continuing.")
data.to_csv(out / "cleaned_scores.csv", index=False)
stats = data.score.describe()
stats.to_csv(out / "score_summary.csv", header=["primary_score"])
print(f"Input: {len(raw)} rows. Retained: {len(data)}. Removed: {len(raw)-len(data)}.")
print(stats.round(3))
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.hist(data.score, bins=40, color="#17786d", edgecolor="white", linewidth=0.5)
ax.axvline(stats["50%"], color="#ab451c", linestyle="--", label=f'Median {stats["50%"]:.3f}')
ax.legend()
ax.set(title="Distribution of BRCA1 variant scores", xlabel="Normalized function score", ylabel="Number of variants")
fig.tight_layout()
fig.savefig(out / "score_distribution.png", dpi=160)
