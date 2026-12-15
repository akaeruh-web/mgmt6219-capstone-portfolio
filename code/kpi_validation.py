# Supplementary portfolio demonstration; not original capstone code.
import csv
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "data" / "aggregate_summary.csv"
with path.open() as file:
    counts = {row["client_group"]: int(row["client_count"]) for row in csv.DictReader(file)}
total = sum(counts.values())
repeat = counts["Multiple matters"]
print(f"Total clients: {total:,}")
print(f"Repeat clients: {repeat:,}")
print(f"Repeat client rate: {repeat / total:.1%}")
