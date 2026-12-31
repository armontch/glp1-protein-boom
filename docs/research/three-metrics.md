# Three measures, one timeline (December 27, 2026)

**Idea (Armon's):** one original measure for each link in the chain, tracked side by side. Rules were written first, in `docs/index-plan.md`.

| Measure | What it combines | Latest | Code |
|---|---|---|---|
| **GLP-1 Users** | Medicaid prescriptions and Google searches, fitted to survey counts built from parts (CDC, Gallup, KFF) | About 35 million US adults, mid-2026 (30 to 40) | `users_estimate.py` |
| **Protein Creep** | Searches for 12 everyday protein foods for every 100 protein powder searches | 116 in 2026, from about 53 in 2018-21 | `creep_search.py` |
| **Whey Shortage Score** (was Whey Squeeze) | EU high-protein whey price against dry whey, US stocks, and how full US plants are | +1.0 in October 2026, from -1.2 in early 2023 | `whey_squeeze.py` |

## What we found
- **Protein is spreading from powder into ordinary foods.** Protein Creep averaged 53 in 2018-21 and 88 in 2023-26, up 67% (p 0.03, shuffling whole years; the lowest this check can give). Leaving out 2026 and its spring spike, it is still up 49%. Ten of 12 foods rose; pancakes and cookies did not. A gluten-free comparison fell 35%.
- **All three have climbed since early 2023.** The GLP-1 Index was already rising before that.
- **We can't show that one drives another.** Side by side they match closely (0.70 to 0.89), but so do most things that rise together. Year-to-year growth: 0.18, 0.22 and -0.21, none significant.
- **Every version tried, December 28:** 200 combinations of recipe and delay. 16 fell under 5%, against about 10 from luck; GLP-1s and protein gave 1 of 60. The strongest (Protein Tilt with the whey score, 0.84) is built in: both use US whey output, and without it the link is 0.11 (p 0.69). The earlier three-quarter delay hint falls in this same group, so it is not a finding.

## How many users, and why 2024 is near the low end
Built from parts on December 28. In 2024, 6.9 million adults with diabetes used an injectable (CDC) and about 8 million adults used one for weight loss (Gallup). Without double counting, that is about 13 million (11 to 16). So spring 2024 is about 14 million (9 to 18), near the bottom of the old 8 to 25 million range.

For 2026, Gallup's 11% covers weight loss only. Adding people who use one just for diabetes gives about 35 million (30 to 40). CDC's 2025 count covers anyone in the past year, so we treat it as a ceiling.

**How far off could it be?** Leaving out any one source gives 33.7 to 35.4 million for mid-2026. BCG says 16 million active users. We knew all these figures when choosing the method, so this is a reasoned estimate, not a test. The earlier five-survey version said 33 million (27 to 38); its script is in `src/archive/`.

## What we tried and threw out
- **USDA's branded food database:** its main feed ends in 2023.
- **Open Food Facts:** the share of new everyday foods with "protein" in the name rose from 0.8% to 1.5%. But the contributors changed. The seven active in both periods show no rise (0.9 times, range 0.65 to 1.5).
- **SEC filings that mention "high protein":** flat at about 20 a quarter since 2016, so companies' filings do not show a protein wave. Filings that mention GLP-1 went from about 20 to about 200.

## Limits
- Protein Creep measures interest, not sales or launches. Google rounds small numbers.
- The Whey Squeeze uses EU customs prices, which lag. US WPC80 has roughly halved since June 2026, so it probably overstates how tight things are now.
- The Squeeze starts in October 2020, so "normal" covers only six years.

## Sources
Google Trends (read December 27, 2026); [CDC](https://www.cdc.gov/mmwr/volumes/75/wr/mm7544a1.htm); [Gallup](https://news.gallup.com/poll/712157/glp-usage-reaches-new-high); [KFF](https://www.kff.org/public-opinion/kff-health-tracking-poll-prescription-drug-costs-views-on-trump-administration-actions-and-glp-1-use/); Medicaid; Eurostat; USDA NASS; CME; Open Food Facts; SEC full-text search.
