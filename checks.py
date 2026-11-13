"""Consistency checks on the 'Fig 5B' sheet of S1 Raw Data (pbio.3003466.s016.xlsx) that need no
random-number generator, plus the sensitivity of the replay to the fitted mean and SD.
Needs numpy and scipy.  Run: python checks.py
"""
import csv
from pathlib import Path

import numpy as np
from scipy import stats
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'fig5b_trs120_intensity.csv', encoding='utf-8')))
cols = ['wt', 'ync13Δ', 'rga7Δ', 'rng10Δ', 'rng10Δ&rga7Δ']
data = {c: np.array([float(r[c]) for r in rows if r[c] != '']) for c in cols}
p = data['rga7Δ']
z = np.random.RandomState(42).standard_normal(len(p))

print('1. Summary rows of the sheet recomputed from the cells (cached values in the workbook in brackets)')
cached_mean = {'wt': 4394.119249999999, 'ync13Δ': 6460.230311475411, 'rga7Δ': 3580.4856388888893,
               'rng10Δ': 2875.2167380952383, 'rng10Δ&rga7Δ': 2509.617397590361}
cached_sd = {'wt': 1164.853817252386, 'ync13Δ': 2025.2818752075348, 'rga7Δ': 1273.5115131242896,
             'rng10Δ': 1190.1444784031564, 'rng10Δ&rga7Δ': 1019.9508014520385}
for c in cols:
    m, s = data[c].mean(), data[c].std(ddof=1)
    print(f'   {c:14s} n={len(data[c]):3d} mean {m:10.4f} [{cached_mean[c]:10.4f}]  SD {s:9.4f} [{cached_sd[c]:9.4f}]'
          f'  normalized mean {100 * m / data["wt"].mean():7.3f}%')
t = stats.ttest_ind(data['wt'][:68], p, equal_var=False)
print(f'   Welch t-test wt (B4:B71, n=68) vs rga7Δ (D4:D75, n=72): p = {t.pvalue:.6e} [workbook TTEST(...,2,3): 1.2528803588375006e-04]')

print('\n2. How close the column is to a scaled and shifted standard-normal stream (np.random.seed(42), 72 draws)')
A = np.c_[np.ones(len(p)), z]
(a, b), *_ = np.linalg.lstsq(A, p, rcond=None)
res = p - (a + b * z)
r2 = 1 - (res ** 2).sum() / ((p - p.mean()) ** 2).sum()
print(f'   least-squares fit: mean {a:.6f}, SD {b:.6f}; largest residual {abs(res).max():.6f}; 1 - R^2 = {1 - r2:.1e}')
print(f'   correlation of the published column with the 72 draws: {np.corrcoef(p, z)[0, 1]:.12f}')
print(f'   the same fit against 2000 other 72-draw windows of the stream: |r| <= '
      f'{max(abs(np.corrcoef(p, np.random.RandomState(42).standard_normal(2072)[k:k + 72])[0, 1]) for k in range(1, 2000)):.3f}')
print(f'   fitted mean/SD ({a:.2f}/{b:.2f}) vs the column\'s own mean/SD ({p.mean():.2f}/{p.std(ddof=1):.2f}); '
      f'sample mean and SD of the 72 draws: {z.mean():.3f} / {z.std(ddof=1):.3f}')

print('\n3. The residuals are larger than rounding to 3 decimals allows (replay.py: cell-by-cell result)')
for name, (aa, bb) in {'least squares': (a, b), 'kit parameters used by replay.py': (3726.8224374490474, 1399.1592234137654)}.items():
    r = p - (aa + bb * z)
    print(f'   {name}: |residual| <= 0.5 unit: {(abs(r) <= 5.000000005e-4).sum()} of {len(p)}; '
          f'<= 1 unit: {(abs(r) <= 1e-3).sum()} of {len(p)}; largest {abs(r).max() / 1e-3:.2f} units')
# smallest possible largest residual over all affine maps (Chebyshev fit)
A_ub = np.r_[np.c_[-np.ones(len(p)), -z, -np.ones(len(p))], np.c_[np.ones(len(p)), z, -np.ones(len(p))]]
b_ub = np.r_[-p, p]
lp = linprog([0, 0, 1], A_ub=A_ub, b_ub=b_ub, bounds=[(None, None)] * 3, method='highs')
print(f'   no scale and shift of the draws does better than a largest residual of {lp.x[2] / 1e-3:.3f} printed units '
      f'(rounding alone would allow 0.5); mean {lp.x[0]:.5f}, SD {lp.x[1]:.5f}')
print(f'   residual SD {res.std() / 1e-3:.3f} units; uniform rounding noise would give 0.289, '
      f'the sum of two independent roundings 0.408')
rng = np.random.default_rng(1)
best = 0
for _ in range(10):
    AA = a + rng.uniform(-4e-4, 4e-4, 200000)
    BB = b + rng.uniform(-3e-4, 3e-4, 200000)
    best = max(best, int((np.abs(AA[:, None] + BB[:, None] * z[None, :] - p[None, :]) <= 5.000000005e-4).sum(1).max()))
print(f'   most cells within 0.5 unit over 2,000,000 random (mean, SD) near the fit: {best} of {len(p)}')

print('\n4. Alternative explanations that were tested and do not remove the misfit')
z32 = z.astype(np.float32).astype(np.float64)
for label, zz in (('draws stored as float32', z32), ('draws rounded to 7 decimals', np.round(z, 7))):
    A_ub = np.r_[np.c_[-np.ones(len(p)), -zz, -np.ones(len(p))], np.c_[np.ones(len(p)), zz, -np.ones(len(p))]]
    lp2 = linprog([0, 0, 1], A_ub=A_ub, b_ub=b_ub, bounds=[(None, None)] * 3, method='highs')
    print(f'   {label}: smallest largest-residual {lp2.x[2] / 1e-3:.3f} units')
for deg in (2, 3):
    c = np.polyfit(z, p, deg)
    print(f'   polynomial of degree {deg} in the draws: largest residual {abs(p - np.polyval(c, z)).max() / 1e-3:.3f} units')
print('   residual vs draw order: correlation', f'{np.corrcoef(res, np.arange(len(p)))[0, 1]:.3f}',
      '; vs |draw|:', f'{np.corrcoef(res, abs(z))[0, 1]:.3f}')

print('\n5. Trailing zeros: values printed with fewer than 3 decimals in the rga7Δ column')
short = [(r['Cell'], r['rga7Δ']) for r in rows[:72] if len(r['rga7Δ'].split('.')[1]) < 3]
print('  ', short)
print('   (the sheet stores 3 decimals; a trailing zero is dropped when read, so 2884.94 means 2884.940)')

print('\n6. Other columns of the sheet: correlation with the first n draws of the same stream')
for c in cols:
    if c == 'rga7Δ':
        continue
    v = data[c]
    zz = np.random.RandomState(42).standard_normal(len(v))
    print(f'   {c:14s} n={len(v):3d}: r with first {len(v)} draws of seed 42 = {np.corrcoef(v, zz)[0, 1]:+.3f}')
