# Telehealth and the Coverage Cliff

**Answer: ending Medicaid coverage cut GLP-1 prescriptions sharply. We found no sign that groceries or online buying moved because of it.** The grocery effect would have been far too small for state sales data to show. Rules were written first, in [the plan](../index-plan.md).

## What happened
- California, New Hampshire, Pennsylvania and South Carolina stopped Medicaid coverage of GLP-1s for weight loss on January 1, 2026 [1][2]. Diabetes use stayed covered.
- Medicaid GLP-1 prescriptions in the four fell 59%, from 1.13 million in the last quarter of 2025 to 0.46 million in the second quarter of 2026. Other states, without North Carolina, rose 1% [3].
- A JAMA study found the same: weight-loss versions fell 84% against ten states that kept coverage [1].
- **Medicare did the opposite.** Since July 1, 2026 a temporary program covers weight-loss use for a $50 copay [4].

## Our two tests
| Test | Result | Chance of luck, after allowing for two |
|---|---|---|
| Food store sales growth, four states against the rest | 0.3 points lower | Over 99% |
| Searches for buying GLP-1s online | No clear difference | Over 99% |

**Why the grocery test could not work:** about 224,000 people came off the drugs, in states with 21.5 million homes. That is 1%. Cornell's 5.3% grocery cut for those homes is about 0.06% of sales. The test only sees gaps of about 4.7 points. The household counts are Census QuickFacts figures quoted in a search result; we did not open the table.

## Who pays when insurance doesn't
| Fact | Source |
|---|---|
| 35% of people who have ever used a GLP-1 paid the full cost themselves (254 people) | KFF, Feb 24-Mar 2, 2026 [5] |
| 17% of people who have ever used one got it from an online provider or website; 76% from their doctor | KFF, Oct 27-Nov 2, 2025 [6] |
| 40-45% of Zepbound sales are self-pay | Lilly, through Reuters, Nov 6, 2026 [7] |
| Self-pay from $149 (Wegovy pill, Foundayo), $199 (Wegovy pen), $299 (Zepbound) a month | Reuters [7] |
| Hims & Hers Q3 2026: revenue $890M (+49%), gross margin 57% (was 74%), net loss $33M | Company [8] |

**The size of it:** 16 million users (BCG) x 35% x $250 x 12 = about $16.8 billion a year, and about $490 million in card fees at 2.9%. This is a rough size. The 35% is about past and present users, and the $250 is our placeholder.

## Limits
- Prescriptions are not people, and Medicaid hides small counts.
- Search interest is not buying. Google's early-2026 state data is odd for Wyoming and Kansas.
- Hims & Hers does not say how much revenue comes from GLP-1s.
- For FDA panel votes and Peptides+ prices we relied on trade sites.

## Sources
[1] Shuey et al., JAMA, Nov 16, 2026, doi 10.1001/jama.2026.22008, read through [Newsweek](https://www.newsweek.com/four-states-end-weight-loss-drug-coverage-12735963) and search summaries. [2] [KFF](https://www.kff.org/medicaid/issue-brief/medicaid-coverage-of-and-spending-on-glp-1s/). [3] Medicaid State Drug Utilization Data. [4] [Medicare](https://www.medicare.gov/glp1bridge). [5] [KFF topline](https://files.kff.org/attachment/topline-kff-health-tracking-poll-march-2026.pdf). [6] [KFF](https://www.kff.org/public-opinion/kff-health-tracking-poll-prescription-drug-costs-views-on-trump-administration-actions-and-glp-1-use/). [7] [Reuters in TimesLIVE](https://www.timeslive.co.za/news/sci-tech/2026-11-06-lilly-to-sell-obesity-drugs-directly-on-hims-hers-site/). [8] [Hims & Hers](https://investors.hims.com/news/news-details/2026/Hims--Hers-Health-Inc--Reports-Third-Quarter-2026-Financial-Results/default.aspx). State sales: US Census Bureau, Monthly State Retail Sales, Dec 22, 2026.

## Added December 28: are more people paying themselves?
- **Online providers (test O, planned):** 11% of 189 users in May 2024, 17% of 239 in November 2025 (KFF). The chance of luck is 18%, so it did not pass.
- **Paying in full (not planned, seen first):** insured users 19% to 27% over the same polls (p 0.15). All users: 17 to 26% (2024), 27 to 30% (2025), 35% (2026). **Corrected December 29:** we first wrote 17% to 35%, but the 2024 poll did not ask uninsured users, so that was not like for like. The least favorable reading, 26% to 35%, has a 12% chance of luck.
- **Size:** $5.6 to $11.2 billion a year in added card spending with BCG's 16 million users at $325 a month. Company-reported self-pay sales are about $10 to $15 billion a year in total. Script: `src/audit_tests.py`.
- **Novo Nordisk:** self-pay was about 37% of Wegovy injections in one April week, 39% in one July week and 35% for the whole third quarter, so it is not clearly rising. It does not say how many came through telehealth.
- **Why it matters for payments (our reasoning, not a test):** the insurer's drug plan manager pays the pharmacy ([PhRMA](https://cdn.aglty.io/phrma/global/resources/import/pdfs/Report%20-%20Follow%20the%20Dollar%20-%20February%202025.pdf), page 6), so cards usually carry only the copay. Self-pay puts the full price on a card, whichever brand sells.

The two failed tests above left the site's Telehealth tab; one line about them remains on the Tests tab. Script: `src/review_checks.py`.
