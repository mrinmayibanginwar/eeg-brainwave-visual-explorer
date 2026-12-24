"""Native implementation: saves grids + neighbours, prints evidence for the report."""
import argparse
from pathlib import Path
from visual_analysis import *
from grid_generator import grid

p = argparse.ArgumentParser()
p.add_argument("--item", type=int, default=0)
p.add_argument("--rep", choices=REPS, default="all")
a = p.parse_args()
out = Path("outputs"); out.mkdir(exist_ok=True)

for arr in ARRANGEMENTS:
    o = order(arr, a.rep)
    grid(o[:200]).save(out / f"grid_{arr}_{a.rep}.png")
    print(f"{arr:10s} same-label adjacent pairs: {adjacent_agreement(o):.3f}")
top, scores = similar(a.item, a.rep)
grid([a.item, *top], selected=a.item).save(out / f"similar_{a.item}_{a.rep}.png")
print(meta.iloc[top].assign(cosine=scores).to_string(index=False))
for rep in REPS:
    print(f"\nPrecision@10, {rep}:\n{neighbour_agreement(rep).round(3).to_string()}")
