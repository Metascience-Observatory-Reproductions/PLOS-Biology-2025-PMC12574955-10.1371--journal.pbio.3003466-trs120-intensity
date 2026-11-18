# Reproducing data in "The Ync13–Rga7–Rng10 complex selectively coordinates secretory vesicle trafficking and secondary septum formation during cytokinesis" with a random number generator

**Summary**

- One column of the paper's source data, `rga7Δ` on sheet `Fig 5B` (72 cells, `D4:D75`), equals an affine image (scaled and shifted copy) of the first 72 standard-normal draws of NumPy's legacy generator seeded with 42, cell by cell in draw order.
- Recipe: `np.random.seed(42); np.random.normal(3726.82, 1399.16, 72)`. The mean and SD are fitted, not round numbers. 56 of 72 cells equal the generated value at the printed 3 decimals; the other 16 differ by 0.5 to 0.92 of the last printed digit.
- The paper presents the column as "Quantification of Trs120 intensity at division site" measured by microscopy. It does not say the values were simulated.
- The match is not a few lucky digits: the column correlates with the 72 draws at 1 − R² = 1.0e-13, while the same fit against 2,000 other 72-draw windows of the stream gives |r| ≤ 0.380. The four other columns of the sheet show no match.

## Paper

Zhang S, Singh D, Zhu Y-H, Zhang KJ, Melero A, Martin SG, Wu J-Q. "The Ync13–Rga7–Rng10 complex selectively coordinates secretory vesicle trafficking and secondary septum formation during cytokinesis." *PLOS Biology* 2025; 23(10): e3003466. [doi:10.1371/journal.pbio.3003466](https://doi.org/10.1371/journal.pbio.3003466) · [Europe PMC](https://europepmc.org/article/PMC/PMC12574955). The Ohio State University; University of Lausanne; University of Geneva.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The supplementary workbook `pbio.3003466.s016.xlsx` (S1 Raw Data) says "This file contains all underlying data of the graphs shown in the manuscript", one sheet per figure panel. The Data Availability statement reads "All relevant data are within the paper and its Supporting Information files." Sheet `Fig 5B` is headed "Normalized Trs120 intensity in WT and different mutants", with 5 columns (`wt`, `ync13Δ`, `rga7Δ`, `rng10Δ`, `rng10Δ&rga7Δ`), one row per cell. It is transcribed in full in `fig5b_trs120_intensity.csv`.

Figure 5 reads: "Quantification of Trs120 intensity at division site in cells with a constricting ring as in (A)." and "The underlying data (for panels B and D) can be found in S1 Raw Data file." The Methods describe the measurement: "A 23 × 6 pixel region of interest (ROI) was drawn to cover the protein signal at division site. The plot profile of the ROIs was recorded." The Results use the column: "In rga7Δ, rng10Δ, and rga7Δ rng10Δ (shifting from medium with sorbitol to the one without sorbitol) cells, Trs120 intensity at division site decreased significantly, while it increased in ync13Δ cells". Searching the article for simulated, random, synthetic, seed, hypothetical and example found no statement that these values are simulated or illustrative.

## Finding

```python
import numpy as np

np.random.seed(42)                                  # seeded once; the column uses stream positions 0-71
# Fig 5B, rga7Δ, Cells 1-72 (sheet rows 4-75): 72 draws of N(mean, SD), in cell order
rga7 = np.random.normal(3726.8224374490474, 1399.1592234137654, 72)

print(np.round(rga7, 3))                            # printed at the sheet's 3 decimals
```

- The 72 values are the first 72 draws (stream positions 0 to 71), in the order the cells are listed. Nothing else is drawn from the stream.
- The distribution is normal. The fitted mean (3726.82) and SD (1399.16) are not round, and they differ from the column's own mean (3580.49) and SD (1273.51), because the 72 draws have mean −0.105 and SD 0.910.
- There are no derived columns. The sheet's own summary rows (mean, SD, normalized mean, the `TTEST`) are ordinary formulas of the cells and recompute exactly.
- 56 of 72 cells equal the generated value rounded to the printed 3 decimals. The other 16 miss by between 0.5 and 0.92 printed units ("Not explained").

Run `python replay.py` (NumPy only). It writes `compare.csv` and prints:

    56 of 72 cells reproduced at the printed precision (16 more within 1.0 printed unit, listed above).

## Published vs generated values

First and last rows; the full column is in `compare.csv`. "Printed units" are 0.001.

<table><tr><th>Cell</th><th>sheet row</th><th>rga7Δ published</th><th>rga7Δ generated</th><th>published − generated (printed units)</th><th>equal at 3 decimals</th></tr>
<tr><td>Cell 1</td><td>4</td><td>4421.805</td><td>4421.805</td><td>+0.37</td><td>yes</td></tr>
<tr><td>Cell 2</td><td>5</td><td>3533.369</td><td>3533.369</td><td>+0.33</td><td>yes</td></tr>
<tr><td>Cell 3</td><td>6</td><td>4633.042</td><td>4633.042</td><td>+0.17</td><td>yes</td></tr>
<tr><td>Cell 4</td><td>7</td><td>5857.784</td><td>5857.784</td><td>+0.29</td><td>yes</td></tr>
<tr><td>Cell 5</td><td>8</td><td>3399.205</td><td>3399.205</td><td>+0.42</td><td>yes</td></tr>
<tr><td>Cell 70</td><td>73</td><td>2824.198</td><td>2824.197</td><td>+0.82</td><td>no</td></tr>
<tr><td>Cell 71</td><td>74</td><td>4232.472</td><td>4232.472</td><td>-0.43</td><td>yes</td></tr>
<tr><td>Cell 72</td><td>75</td><td>5878.78</td><td>5878.780</td><td>-0.49</td><td>yes</td></tr>
</table>

The 16 cells that do not equal the generated value at 3 decimals:

<table><tr><th>Cell</th><th>sheet row</th><th>rga7Δ published</th><th>rga7Δ generated (5 decimals)</th><th>published − generated (printed units)</th><th>equal at 3 decimals</th></tr>
<tr><td>Cell 12</td><td>15</td><td>3075.193</td><td>3075.19236</td><td>+0.64</td><td>no</td></tr>
<tr><td>Cell 15</td><td>18</td><td>1313.387</td><td>1313.38774</td><td>-0.74</td><td>no</td></tr>
<tr><td>Cell 16</td><td>19</td><td>2940.092</td><td>2940.09265</td><td>-0.65</td><td>no</td></tr>
<tr><td>Cell 17</td><td>20</td><td>2309.711</td><td>2309.71043</td><td>+0.57</td><td>no</td></tr>
<tr><td>Cell 20</td><td>23</td><td>1750.784</td><td>1750.78469</td><td>-0.69</td><td>no</td></tr>
<tr><td>Cell 30</td><td>33</td><td>3318.697</td><td>3318.69644</td><td>+0.56</td><td>no</td></tr>
<tr><td>Cell 31</td><td>34</td><td>2884.94</td><td>2884.93908</td><td>+0.92</td><td>no</td></tr>
<tr><td>Cell 34</td><td>37</td><td>2246.917</td><td>2246.91644</td><td>+0.56</td><td>no</td></tr>
<tr><td>Cell 35</td><td>38</td><td>4877.693</td><td>4877.69374</td><td>-0.74</td><td>no</td></tr>
<tr><td>Cell 50</td><td>53</td><td>1260.048</td><td>1260.04854</td><td>-0.54</td><td>no</td></tr>
<tr><td>Cell 57</td><td>60</td><td>2552.624</td><td>2552.62350</td><td>+0.50</td><td>no</td></tr>
<tr><td>Cell 60</td><td>63</td><td>5091.766</td><td>5091.76540</td><td>+0.60</td><td>no</td></tr>
<tr><td>Cell 61</td><td>64</td><td>3056.382</td><td>3056.38138</td><td>+0.62</td><td>no</td></tr>
<tr><td>Cell 66</td><td>69</td><td>5624.419</td><td>5624.41818</td><td>+0.82</td><td>no</td></tr>
<tr><td>Cell 69</td><td>72</td><td>4232.808</td><td>4232.80882</td><td>-0.82</td><td>no</td></tr>
<tr><td>Cell 70</td><td>73</td><td>2824.198</td><td>2824.19718</td><td>+0.82</td><td>no</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. The sheet's summaries recompute from its cells: means, SDs and normalized means (rga7Δ 81.484% of the wild-type mean), and the Welch test of `wt` (n = 68) against `rga7Δ` (n = 72), p = 1.2529e-04.
2. The fit is extremely tight. Least squares of the column on the 72 draws gives 1 − R² = 1.0e-13 and a largest residual of 0.90 printed units. The same fit against 2,000 other windows of the stream gives |r| ≤ 0.380.
3. The misfit is not a smooth distortion. No scale and shift of the draws gets the largest residual below 0.851 printed units (rounding to 3 decimals alone would allow 0.5). The count of cells within 0.5 units depends on the chosen mean and SD: 52 for least squares, 56 for the values in `replay.py`, at most 58 in a random search of 2,000,000 nearby pairs.
4. Tested and not removing the misfit: draws stored as float32 (0.843 units), draws rounded to 7 decimals (0.843), polynomials of degree 2 and 3 in the draws (0.906, 0.843). Residuals do not correlate with draw order (0.039) or |draw| (0.007). Their SD is 0.407 printed units, as expected for two independent roundings (0.408) and not for one (0.289).
5. Four cells are printed with fewer than 3 decimals (Cells 10, 31, 44, 72). The sheet stores 3 decimals and drops a trailing zero, so `2884.94` is read as 2884.940.
6. The other four columns of the sheet do not follow the first draws of the stream (r between −0.276 and +0.047). `rngdetect screen --gpu --deep` on those four columns found no hit (`screen/`).

## Not explained

- **The 16 cells above.** They are within one printed unit of the generated value. Whatever was done to the draws after generation (an unrecorded second rounding or conversion, a different intermediate precision, or a hand edit of some cells) is not identified. The pattern, residuals of about two roundings, points to a further step, but none of the steps tested in `checks.py` removes it.
- **Non-round parameters.** The mean and SD of the generating call are not round, so the recipe above is a fit, not a recovered line of code.
- **Other columns.** `wt`, `ync13Δ`, `rng10Δ` and `rng10Δ&rga7Δ` were not matched to any indexed generator and seed; whether they are measurements was not checked.

## Open checks

- Whether an earlier version (a preprint or thesis by the same authors) contains Fig 5B's values. It was not searched for.
- Whether the source images and the plot profiles, which the paper says were recorded, still exist and give the rga7Δ cells.
- Whether the plotted Fig 5B panel uses these cells. The figure was not compared with the workbook.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match for 56 cells and a near match for 16; it does not establish how or why the values entered the paper.

## Technical notes

- Generator: `numpy_legacy:normal:even`, seed 42, `np.random.normal(loc, scale, 72)`, which is `loc + scale * z` for the legacy Gaussian (polar method, two values per pair of uniforms). 72 values use stream positions 0 to 71.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pbio.3003466.s016.xlsx [Fig 5B], column 'rga7Δ' | `np.random.seed(42)`, then `np.random.normal(3726.8224374490474, 1399.1592234137654, 72)` | — | 0–71 | 57 of 72 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `fig5b_trs120_intensity.csv` | sheet `Fig 5B` transcribed (84 cell rows, 5 columns) |
| `replay.py` | regenerates the `rga7Δ` column with NumPy, writes `compare.csv`, exits non-zero on any change in the result |
| `compare.csv` | published, generated and diff for the 72 `rga7Δ` cells |
| `checks.py` | summaries, fit quality and the alternative explanations tested |
| `screen/` | `rngdetect screen` input and output for the four other columns |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (funding statement). "The work was supported by the National Institute of General Medical Sciences of the National Institutes of Health grants R01 GM118746 and GM118746-06S1 to J-QW and by Swiss National Science Foundation grant 310030_191990 to SGM. J-QW was supported by fellowships from the Swiss National Science Foundation (grant ISZEZ0_200027) and Herbette Foundation at UNIL to SGM during his faculty professional leave. SZ was supported by the Pelotonia Postdoctoral Fellowship Program. Y-HZ was supported by the Pelotonia Graduate Fellowship Program. KJZ was supported by the Pelotonia Undergraduate Fellowship Program. The funders had no role in the study design, data collection and analysis, decision to publish, or preparation of the manuscript."
