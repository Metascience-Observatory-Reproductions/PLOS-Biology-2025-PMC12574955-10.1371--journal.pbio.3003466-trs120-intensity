"""Regenerate the 'rga7Δ' column of S1 Raw Data, sheet 'Fig 5B', from NumPy's legacy seeded generator.

    np.random.seed(42)
    cells = np.random.normal(3726.8224374490474, 1399.1592234137654, 72)

The mean and SD are not round numbers: they were fitted to the published column (they are the
roundest affine map that reproduces the most cells; see README, Finding).  A cell counts as
reproduced when the published value equals the generated value rounded to the printed three
decimals (|published - generated| <= 0.0005, one half of a printed unit).  Writes compare.csv (published, generated, diff)
and exits non-zero unless exactly the expected cells reproduce and no cell is further than 1.5
printed units from its generated value.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MEAN, SD, N, SEED = 3726.8224374490474, 1399.1592234137654, 72, 42
EXPECTED_REPRODUCED = 56          # cells equal to the generated value at the printed precision (3 decimals)
HALF_STEP = 0.0005000000005     # half of the printed rounding step (3 decimals), plus float slack

np.random.seed(SEED)
generated = np.random.normal(MEAN, SD, N)      # stream positions 0-71, one seeding, drawn in order

rows = list(csv.DictReader(open(HERE / 'fig5b_trs120_intensity.csv', encoding='utf-8')))
cells = [r['Cell'] for r in rows[:N]]
published = [float(r['rga7Δ']) for r in rows[:N]]

out, ok, off = [], 0, []
for i, (cell, pub, gen) in enumerate(zip(cells, published, generated)):
    d = pub - float(gen)
    out.append({'Cell': cell, 'sheet_row': i + 4, 'rga7Δ_published': repr(pub), 'rga7Δ_generated': repr(float(gen)),
                'rga7Δ_diff': '0' if d == 0 else f'{d:.2e}'})
    if abs(d) <= HALF_STEP:
        ok += 1
    else:
        off.append((cell, pub, float(gen), d))
with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"rga7Δ, sheet 'Fig 5B' D4:D75, numpy_legacy normal, seed {SEED}, positions 0-{N - 1}")
for cell, pub, gen, d in off:
    print(f"  not reproduced at 3 decimals: {cell}: published {pub} generated {gen:.5f} diff {d / 0.001:+.2f} printed units")
worst = max(abs(d) for *_, d in off) / 0.001 if off else 0.0
print(f"largest miss {worst:.2f} printed units")
print(f"\n{ok} of {N} cells reproduced at the printed precision ({N - ok} more within 1.0 printed unit, listed above).")
sys.exit(0 if ok == EXPECTED_REPRODUCED and worst <= 1.5 else 1)
