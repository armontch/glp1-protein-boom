# Ideas for new metrics

**Draft, December 27, 2026. Only the Coverage Cliff has been tested; the rest have not.** The GLP-1 tests struggled because they compare a few national numbers over 26 quarters. The best new ideas compare many states, companies or products at once. "Odds" is our judgment of whether a clear result is likely, either way.

## Best three
| Idea | What it measures | Free data | How we would test it | Odds |
|---|---|---|---|---|
| **Coverage Cliff** | What happens to food sales where Medicaid stops paying for weight-loss GLP-1s | Medicaid by state (have it); Census state retail sales, monthly to September 2026 (file checked) | Four states ended coverage in January 2026. Compare their grocery sales growth, before and after, with the other states | Medium. The drop is large (California prescriptions fell from 880,000 to 365,000 a quarter), but Medicaid users are a small share of shoppers and only four states changed |
| **Scoop Spread** | What a brand's tub sells for, minus what the whey in it costs | Tub prices and USDA WPC80 quotes (have both) | Track it monthly. Does a wider spread come before a better Glanbia or Myprotein margin? | High as a measure, low as a test for now: margins come out only twice a year |
| **GLP-1 Worry Index** | How many food and drink companies name GLP-1s in their yearly risk reports | SEC filings search | Do companies that start mentioning GLP-1s then grow more slowly than those that don't? Hundreds of companies, not one national total | Medium to high. The SEC site refused our script before, so the files may need collecting by hand |

**A first look at the Scoop Spread** (not a test):

| | June 2026 | December 2026 |
|---|---|---|
| Optimum Nutrition 5 lb at Amazon, per lb | $16.20 | $21.20 |
| WPC80 spot price, per lb | $12.75 | $6.25 |
| **Scoop Spread** | **$3.45** | **$14.95** |

The gap more than quadrupled. It overstates Glanbia's gain: the tub also contains isolate, which costs more, and Glanbia buys months ahead.

## Others worth keeping
| Idea | What it measures | Free data | Weak point |
|---|---|---|---|
| **Protein Premium** | Cost of 100 g of protein from beef, chicken, eggs, yogurt, milk and whey | BLS average prices, USDA nutrition tables | Moves with supply, such as the beef shortage and bird flu |
| **Healthy Swap Share** | Healthy versions as a share of all searches for a treat: protein ice cream, diet soda | Google Trends | Interest, not sales. Brand crazes can distort it |
| **Label Count** | Share of new food products with "protein" in the name | Open Food Facts | Volunteers add the products, so coverage shifts |
| **Sober Swap** | Growth in mocktail and cannabis sales or searches, minus growth in beer, wine and spirits | State cannabis taxes, US TTB, Google Trends | Few states report the same way |
| **Side-Effect Basket** | Searches for GLP-1 side effects, as a cleaner count of actual users | Google Trends, FDA reports | News stories also cause spikes |
| **Stock Tilt, going forward** | Protein stocks minus treat stocks when GLP-1 makers rise | Yahoo Finance (have it) | At the strength we saw, it would take about eight years of new days to prove |

## Coverage Cliff result, December 27
No effect found on grocery sales or online searches. The grocery test could not have worked: only about 1 home in 100 was affected. See [the write-up](research/telehealth.md).

## Which to do first
**Coverage Cliff** is done. **Scoop Spread** is the quickest to add to the site and the easiest to explain in an interview.

## Rules for any of them
Write the test and the pass mark in [the plan](index-plan.md) first, run it once, and count it with the rest.
