# The big search (December 27, 2026)

**Question:** if we compare every trend we track with every other, does anything solid turn up? Rules: `docs/index-plan.md`. Code: `src/big_scan.py`, `scan_round2.py`, `scan_followup.py`, `scan_state_checks.py`.

## Why not just pick the best match?
Try 48,000 pairs and about 2,400 look "significant" by luck alone. So we searched one stretch of time and checked the best matches on later months the search had not used.

| Round | Comparisons | Reached the check | Passed |
|---|---|---|---|
| Every monthly trend against every other | 38,246 | 20 | 1, then failed closer checks |
| GLP-1 and peptide trends, on their own dates | 10,009 | 0 | 0 |
| Whole topics, averaged | 289 | 12 | 0 |
| State against state | 87 | No later data | 4 leads, 1 sturdy |

## The state pattern that held up
Whey protein searches (2024) are highest where adult obesity (2025) is lowest: **-0.69** across 48 states.

| Check | Link | Chance of luck |
|---|---|---|
| Median household income removed | -0.36 | 1.2% |
| Without the South | -0.67 | Under 0.1% |
| Without the 5 states that help most | -0.58 | Under 0.1% |
| 2026 searches instead (early-2026 Google data is unreliable) | -0.29 | 4% |

**Limits.** It is a lead from 87 pairs, not a planned test. The checks were chosen after seeing it. Part of it is income. It compares states, not people. Age and gym access were not checked. It does not show that whey lowers weight.

States that search more for GLP-1s do not search more for whey (-0.20, p 0.17).

## The other leads
- **GLP-1 against peptide searches, -0.52.** Holds without income or the South, barely (4%) without the 5 most helpful states, and vanishes in 2026 searches (-0.08). Shaky.
- **Obesity against drinking, -0.46.** Mostly income (-0.12 after removing it).
- **Protein against treat searches, +0.53.** Both are Google food searches. Not a finding.

## The one that fooled us
Monthly searches for "high protein" and "creatine" matched at 0.51 to 2023 and 0.83 from 2024. But nearly all supplement searches jumped in early 2026. Without 2026 it is 0.32 (p 0.12), and in 2018-19 it was -0.54.

## Test K: the Medicaid cutoff (passed)
Medicaid GLP-1 prescriptions, Q4 2025 to Q2 2026: -50% in the average cutoff state, +7% in the average other state (p 0.0004, about 1% after allowing for all 36 planned tests). It holds without any one of the four, and there was no gap a year earlier (p 0.45). The 59% quoted elsewhere is the four states added together. We already knew prescriptions had fallen, so this only rules out luck.

## Sources
Google Trends; CDC BRFSS; Census SAIPE 2024 (income); Medicaid drug utilization data; USDA; BLS; US TTB; Eurostat; US trade data; NHS (England); Yahoo Finance.
