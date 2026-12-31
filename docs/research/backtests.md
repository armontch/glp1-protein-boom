# Do the project's patterns hold up statistically?

**Answer: not yet. None of the five tests passed.** The rules were written first, in [the test plan](../backtest-plan.md).

| Test | Result | Chance luck does as well (p-value) | After allowing for five tests | Passed |
|---|---|---|---|---|
| A. Dearer whey warns that Glanbia will lag | Correlation 0.00, 269 months | Over 99% | 100% | No |
| B. Glanbia does better when whey is getting cheaper | 1.2 points a month better, 271 months | 20% | 80% | No |
| C. Glanbia keeps winning after a results-day jump | 1.2 points better over 60 days, 13 jumps | 75% | 100% | No |
| D. Myprotein's margin moves before Glanbia's | Correlation 0.72, 7 half-years | 7% | 34% | No |
| E. Whey use grows faster when GLP-1 use does | Correlation -0.31, 16 quarters | 24% | 80% | No |

## What each one means
- **A and C: no sign of anything.** Neither supports a trading rule.
- **B: a hint at most.** Nearly all of it comes from after mid-2015. The rule earned 8.7% a year after costs, less than simply holding Glanbia (10.6%). It changed position 64 times. The STOXX 600 made 4.5%, but that figure leaves out dividends, so it looks worse than it was.
- **D: the most promising, but too little data.** We had also seen this pattern before testing it.
- **E: points the wrong way.** GLP-1 prescriptions grew fastest in 2022-23, before whey use took off. Medicaid is only part of the market.

## Could the tests have missed something?
Yes. "Not significant" does not mean "no effect". Before allowing for five tests, a result had to reach about 0.17 (A), 1.8 points a month (B), 0.75 (D) or 0.50 (E). D just missed. D and E can only find very strong links.

## Controls
- Nestle, Danone and Kerry show nothing for test B either.
- Kerry's correlation in test A had a 4% chance of being luck. With this many checks, about one like that is expected.
- Using 3 or 12 months instead of 6 in test B gives -0.3 and +0.6 points. The result depends on the window, which is a warning sign.
- Ordinary dry whey shows no link to GLP-1 use either (0.22).
- With no lead, Myprotein's and Glanbia's margins barely move together (0.16, against 0.72 with a half-year lead).

## Predictions made in advance
These were written on December 26, 2026, so nobody can say we fitted them afterwards.

| Prediction | Comes from | Checked on |
|---|---|---|
| Glanbia's brand margin in H2 2026 is above the 12.6% of H1 2026 | Test D: Myprotein's margin rose 2.4 points in H1 2026 | February 24, 2027 |

One result cannot prove the pattern. It adds an eighth data point.

## A mistake we fixed
The first run left out November 2026 from test B. Adding it moved the result from 1.13 to 1.24 points a month. The verdict did not change. `src/backtest_checks.py` rebuilds A and B in a different way and gets the same answers.

Data: Eurostat (EU export value of high-protein whey, from 2002), Yahoo Finance, company results, Medicaid prescriptions, USDA NASS.
