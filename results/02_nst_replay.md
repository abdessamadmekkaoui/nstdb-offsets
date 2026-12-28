# 2. nst re-implemented: rebuilding the 12 published records

## A. Exact replay with the gains printed by nst (output and z truncated to integers)

| record | channel | printed gain | samples that differ, 5:00 to the second-to-last | difference at the last sample |
|---|---|---|---|---|
| 118e00 | 0 | 2.96227 | 0 | 1008 |
| 118e00 | 1 | 7.64746 | 0 | 939 |
| 118e06 | 0 | 1.48465 | 0 | 1006 |
| 118e06 | 1 | 3.83281 | 0 | 939 |
| 118e12 | 0 | 0.744088 | 0 | 1006 |
| 118e12 | 1 | 1.92096 | 0 | 939 |
| 118e18 | 0 | 0.372928 | 0 | 1006 |
| 118e18 | 1 | 0.962758 | 0 | 939 |
| 118e24 | 0 | 0.186907 | 0 | 1006 |
| 118e24 | 1 | 0.482522 | 0 | 939 |
| 118e_6 | 0 | 5.9105 | 0 | 1008 |
| 118e_6 | 1 | 15.2587 | 0 | 939 |
| 119e00 | 0 | 2.56478 | 0 | 976 |
| 119e00 | 1 | 4.2445 | 0 | 1115 |
| 119e06 | 0 | 1.28544 | 0 | 974 |
| 119e06 | 1 | 2.12729 | 0 | 1115 |
| 119e12 | 0 | 0.644245 | 0 | 974 |
| 119e12 | 1 | 1.06617 | 0 | 1115 |
| 119e18 | 0 | 0.322887 | 0 | 974 |
| 119e18 | 1 | 0.53435 | 0 | 1115 |
| 119e24 | 0 | 0.161827 | 0 | 974 |
| 119e24 | 1 | 0.26781 | 0 | 1115 |
| 119e_6 | 0 | 5.11742 | 0 | 976 |
| 119e_6 | 1 | 8.46888 | 0 | 1115 |

## B. Blind check with a fitted gain (channel 0)

Compared from 5:00 to the second-to-last sample (the last sample differs by ~1000 counts in every record, an end-of-record artefact of nst). Best rounding variant per record shown.

| record | fitted g | rounding (sample / z) | identical | within +-1 | within +-3 | max abs diff (counts) |
|---|---|---|---|---|---|---|
| 118e24 | 0.18669 | trunc / float | 64.6 % | 100.00 % | 100.000 % | 2 |
| 118e18 | 0.37230 | trunc / float | 43.0 % | 99.98 % | 100.000 % | 2 |
| 118e12 | 0.74322 | trunc / trunc | 23.9 % | 98.32 % | 100.000 % | 2 |
| 118e06 | 1.48338 | trunc / float | 67.1 % | 99.90 % | 100.000 % | 2 |
| 118e00 | 2.96083 | trunc / float | 47.5 % | 88.67 % | 100.000 % | 3 |
| 118e_6 | 5.90896 | trunc / trunc | 56.5 % | 97.69 % | 100.000 % | 3 |
| 119e24 | 0.16175 | trunc / trunc | 99.3 % | 100.00 % | 100.000 % | 1 |
| 119e18 | 0.32245 | trunc / trunc | 97.3 % | 100.00 % | 100.000 % | 1 |
| 119e12 | 0.64350 | trunc / trunc | 31.9 % | 98.56 % | 100.000 % | 2 |
| 119e06 | 1.28419 | trunc / float | 55.9 % | 95.64 % | 100.000 % | 3 |
| 119e00 | 2.56333 | trunc / trunc | 85.7 % | 99.23 % | 100.000 % | 2 |
| 119e_6 | 5.11588 | trunc / float | 58.7 % | 89.93 % | 100.000 % | 3 |

The residual 1-3 counts come from the fitted gain (part A, with the printed gains, has none); the offsets themselves (up to thousands of counts, step 1) are rebuilt exactly by the continuity rule.
