# Day 05 · Netflix catalog analysis

**Did a higher share of series coincide with more titles arriving in their release year?**

This Python and SQLite exercise uses 900 synthetic titles. All data comes from the seeded generator in [catalog.py](catalog.py). No Netflix records or audience data were used.

| Added in | Titles | Series | Series share | Released in year added |
|---|---:|---:|---:|---:|
| 2023 | 300 | 97 | 32.3% | 34.3% |
| 2024 | 300 | 119 | 39.7% | 37.0% |
| 2025 | 300 | 150 | 50.0% | 35.3% |

Series reached half of all additions in 2025. Yet the share of same-year releases peaked in 2024. To understand the decline, compare same-year rates separately for movies and series.

## Reproduce

Run from the repository root with Python 3.11 and its standard library.

```sh
python catalog.py
python -m unittest -v catalog
```

The tests cover grouping by addition year, duplicate IDs, impossible release dates and annual totals.

## Method and limits

Each title contributes once to its addition year. SQLite averages true/false indicators to compute shares. A series counts once regardless of season count. A title released in 2020 and added in 2024 counts toward 2024 additions and misses the same-year criterion.

Seed 52 fixes the sample. Series probabilities rise by design from 30% to 50%, with shorter simulated release lags for series. The results cannot establish actual Netflix strategy, viewer preferences or catalog growth because removals are absent.
