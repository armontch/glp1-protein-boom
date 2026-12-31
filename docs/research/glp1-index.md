# Do GLP-1 use and protein demand move together?

**Answer: both have climbed, but we could not show that one follows the other.** Protein foods really are outgrowing treats, and the gap widened after mid-2022. None of our tests ties that to GLP-1 use closely enough to rule out luck. **Of 25 tests in the whole project, one passed: peptide and whey searches.** The recipe and pass rules were written first, in [the plan](../index-plan.md).

## The two measures
- **GLP-1 Index:** Medicaid prescriptions and Google searches for four brands, averaged, 2025 = 100. It went from about 6 in early 2019 to 119 in the second quarter of 2026.
- **Protein Tilt:** yearly growth of cottage cheese, yogurt and high-protein whey output, minus growth of regular ice cream, low-fat ice cream and sherbet output.

We found no free, regular index that combines these. Close relatives: Kansas State's monthly Meat Demand Monitor, and one-off work by BCG, Circana and Numerator. We looked briefly, so we do not claim to be first.

## What stands out
| Average Protein Tilt, points a year | All foods | Without sherbet | Without cottage cheese | Without whey |
|---|---|---|---|---|
| 2016 to 2019 | 2.2 | 0.7 | 2.5 | 0.7 |
| 2020 to mid-2022 | 4.3 | 1.8 | 6.1 | 3.3 |
| Mid-2022 to Q3 2026 | **9.7** | 7.8 | 8.3 | 9.6 |

From 2022 to 2025, US output of cottage cheese rose 40%, high-protein whey 37% and yogurt 15%. Ice cream was flat, low-fat ice cream fell 12% and sherbet 24%. We chose where to split the periods after seeing the data, so this describes what happened and is not a test. Output is not the same as what Americans eat: some whey is exported.

**What moves the tilt.** Average growth a year, with butter and sour cream as a comparison:

| Period | Protein foods | Butter and sour cream | Treats |
|---|---|---|---|
| 2016 to 2019 | +0.3% | +1.7% | -1.9% |
| 2020 to mid-2022 | +1.0% | +1.6% | -3.2% |
| Mid-2022 to Q3 2026 | **+6.9%** | +2.6% | -2.8% |

So before 2020 the tilt came from treats fading. Only since mid-2022 has protein itself pulled ahead. Over all ten years, protein foods beat butter and sour cream by just 1.1 points a year (p 0.64).

## The seven tests
| Moves with the GLP-1 Index? | Expected | Correlation | p-value | After allowing for seven tests |
|---|---|---|---|---|
| Protein Tilt | Up | 0.15 | 0.65 | 1.00 |
| Yogurt-type dairy price minus ice cream price | Up | 0.19 | 0.59 | 1.00 |
| EU high-protein whey price | Up | -0.50 | 0.17 | 0.86 |
| Chicken price minus all groceries | Up | -0.60 | 0.07 | 0.46 |
| Beef price minus all groceries | Up | -0.46 | 0.20 | 0.86 |
| Beer, wine and spirits volume | Down | -0.53 | 0.09 | 0.53 |
| Protein searches across 51 states | Up | -0.18 | 0.22 | 0.86 |

Chicken and beef lean the wrong way. That fits studies finding that users buy less meat and more yogurt ([Cornell, 2025](https://www.news.cornell.edu/stories/2025/12/ozempic-changing-foods-americans-buy)).

**Closest patterns, not passes:** the Protein Tilt two quarters later (0.55, p 0.06) and cottage cheese four quarters later (0.64, p 0.07). We tried several delays, so some will look good by luck.

## Why "not significant" is not "no link"
With 26 quarters, a correlation must reach 0.59 to pass. We built pairs with a real link inside: the test caught a link of 0.4 only 26% of the time, 0.6 57% and 0.8 91% (`src/test_power.py`).

Studies that follow the same people do find changes: households cut grocery spending 5.3% within six months and buy more yogurt ([Cornell](https://www.news.cornell.edu/stories/2025/12/ozempic-changing-foods-americans-buy)), and heavy drinking days fell 14 points more on semaglutide than on a placebo ([The Lancet](https://pubmed.ncbi.nlm.nih.gov/42070571/)).

## Four narrower tests, December 27: none passed
| Test | Result | p-value | After allowing for four tests |
|---|---|---|---|
| Medicaid prescriptions against Google searches, yearly change | 0.57 | 0.09 | 0.36 |
| States: GLP-1 searches against change in obesity | -0.07 | 0.64 | 0.64 |
| States: GLP-1 searches against change in drinking | 0.22, the wrong way | 0.14 | 0.41 |
| Protein Tilt: a real jump at any date | +9.6 points from spring 2021 | 0.22 | 0.44 |

The first result means the index's two halves agree only roughly. The last means the Protein Tilt's jump could be a long drift. A fifth test, yogurt and cottage cheese searches by state, did not run because Google stopped supplying data. State tests use 47 states with CDC data.

## Three tests of our own measures, December 27: none passed
| Test | Result | p-value | After allowing for three tests |
|---|---|---|---|
| Is the average Protein Tilt above zero? | +5.7 points a year | 0.09 | 0.18 |
| Protein Tilt against the Search Tilt | 0.25 | 0.35 | 0.35 |
| GLP-1 makers against the Stock Tilt, 1,396 days | 0.06 | 0.02 | 0.065 |

The Stock Tilt came closest, but it disappears without its 10 biggest days (p 0.56) or without BellRing (p 0.73), and treat stocks alone show nothing (p 0.70). Script: `src/own_measures.py`; every check is in `own_checks.csv`.

## From index to people
We divide a KFF poll by the index in the same quarter to get users per index point, then use the index to fill the gaps. KFF counts adults taking a GLP-1 for any reason: 6% ([May 2024](https://www.kff.org/health-costs/poll-1-in-8-adults-say-theyve-taken-a-glp-1-drug-including-4-in-10-of-those-with-diabetes-and-1-in-4-of-those-with-heart-disease/)), 12% ([November 2025](https://www.kff.org/public-opinion/kff-health-tracking-poll-prescription-drug-costs-views-on-trump-administration-actions-and-glp-1-use/)), 12% ([March 2026](https://www.kff.org/public-opinion/public-views-on-prescription-drug-costs-regulation-affordability-and-trumprx/)), each plus or minus 3 points.

**Updated December 27: see [three-metrics.md](three-metrics.md), which builds the count from parts (about 35 million, range 30 to 40).** The first version, below, used KFF only.

**First estimate for Q2 2026: about 33 million adults, range 25 to 41 million.** BCG says 16 million active users, so sources disagree by about half.

**One fixed multiplier fails.** The May 2024 one predicted 6.5% for November 2025; the poll said 12%. The November 2025 one predicted 14.0% for March 2026; the poll said 12%, within the margin. The index probably misses cash and privately insured users, so we reset the multiplier at each poll. Script: in `src/archive/`.

**What it is for:** the site's Calculator turns new users into a change in a company's US sales, using spending changes from Cornell (purchase records) and BCG (users' own estimates).

## Peptides and whey: the one test that passed
**After allowing for all 36 planned tests, p is about 0.03.** We first saw this pair in a search of 1,377 pairs that used some of the same months, so fresh data would be a stronger test.

**Were the matching ice cream and soda searches for healthy versions?** Mostly no. The regular versions matched peptides better, so the warning sign stays.

| Searches | Match with peptides | Growth 2022 to 2025 |
|---|---|---|
| Healthy ice cream | 0.47 | +47% |
| Regular ice cream | 0.67 | +9% |
| Healthy soda | -0.39 | +113% |
| Regular soda | 0.72 | +33% |

Interest in the healthy versions did grow far faster, which fits a health-conscious shift on its own.

**Correction, December 27.** We first dropped this lead because it vanished after removing multivitamin searches. Armon pointed out that peptide users probably buy vitamins too, so that check could erase a real link. We agreed, wrote a fairer test, then ran it.

| Check | Result |
|---|---|
| Peptides and whey protein, monthly growth, 2023-25 | **0.76, p 0.0009. Passed** |
| Peptides and multivitamins; vitamin C | 0.49 (p 0.006); 0.68 (p 0.01) |
| Unrelated words | Ice cream 0.67 (p 0.001) and soda 0.67 (p 0.006) **also matched**; cookies -0.27, umbrella -0.10 |
| April 2026 jump: supplements peptide users might take, against others | 1.7 times against 1.9. **Failed:** peptide users did not cause the jump |
| Autumn 2026 on a year earlier | +1% against -7%. Leans toward the idea |
| States, 2022 to 2025 | **Not done:** Google stopped supplying data |

**How to read it:** peptide and whey searches did move together, but part of that may be a general rise in searching, since ice cream and soda matched too. The earlier state test (0.55, p 0.002) used 2026 data and faded to 0.18 without Wyoming, so we do not lean on it.

We found no survey counting how many peptide users take vitamins, and no human trial showing that a peptide needs a vitamin or mineral alongside.

## Predictions, written December 26, 2026
| What | When | Guess | Likely range | Average so far |
|---|---|---|---|---|
| Protein Tilt | Q4 2026 | +9.1 | 0.6 to 17.6 | +8.2 |
| Cottage cheese output growth | Q1 2027 | +8.4% | 2.6 to 14.2 | +6.3% |

The ranges are wide, and the guesses are close to the averages. That is honest: the patterns add little.

## Limits
- Only 26 quarters have both halves of the index, so a modest link could be missed.
- Medicaid covers lower-income adults, and searches show interest, not use.
- Cottage cheese also had a social media craze from 2023.
- Lilly's sales and openFDA reports refused our scripts, so they are not in the index.

Data: Medicaid, Google Trends (read in a browser), USDA NASS, Eurostat, BLS, US TTB, OpenPrescribing. Scripts: `src/build_indexes.py`, `index_tests.py`, `index_search.py`, `index_checks.py`, `index_confirm.py`.
