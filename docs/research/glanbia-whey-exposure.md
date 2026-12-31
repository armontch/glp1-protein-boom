# Glanbia's whey exposure (2026-12-24)

**Question:** if high-protein whey keeps getting cheaper, does Glanbia win or lose?

**Short answer:** it should win overall, but late. The brand business buys more whey than the dairy business sells. The gain is unlikely before Q2 2027, and it depends on Optimum Nutrition holding its shelf price.

## How whey reaches profit
| Business | 2025 EBITDA | Cheaper whey is | Evidence |
|---|---|---|---|
| Performance Nutrition (Optimum Nutrition) | $233.8M [1] | Good | Margin fell from 16.9% (2024) to 13.0% (2025), "driven by record whey input costs" [1] |
| Dairy Nutrition (sells whey protein and cheese) | $149.5M [1] | Bad | H1 2026 EBITDA +28% "benefitted from elevated whey markets" [2] |
| Health & Nutrition | $115.8M [1] | Little direct link found | Sells vitamin/mineral premixes and flavours [1] |

CEO, Q3 call, Nov 4, 2026: "whey price drop is good for the group" [3]. Management has an interest in saying so, hence the check below.

## Check: what happened last time
WPC34 fell from about $1.81/lb (Oct 2022) to $0.87 (Oct 2023) [4].

| 2022 to 2023 | EBITDA change |
|---|---|
| Performance Nutrition | +$66.3M (margin 12.6% to 15.7%; H2 2023 was 17.9%) [5] |
| Nutritional Solutions (contained the whey sales, plus premix) | -$13.9M [5] |

This fits the claim, but it is one episode. **Over 2014-2025 the link is loose** (correlation -0.2 to -0.3, expected direction in 6 or 7 of 11 years, depending on the lag); in 2019-20 margins fell to 8% with whey cheap. Glanbia also credited price increases and efficiencies, and premix customers were cutting stock. WPC34 stands in for WPC80, and the two are moving in opposite directions now.

Chart: `outputs/glanbia_margin_vs_whey.png`. Data: `data/processed/glanbia_pn_margin.csv`.

## How much expensive whey is locked in
- H1 2027 needs are "substantially procured", at higher cost than H1 2026 [3]. **No percentage, price or volume is disclosed.**
- The CEO said the company did not buy at the Q2-Q3 peak and that whey bought now helps from Q2 2027 [3].
- Inventory was $752.3M in Jul 2026, up 7% from $701.7M a year earlier [2][6], in line with revenue (+7.9%). Whey is not split out.

## Rough size (our arithmetic, not a forecast)
- One point of Performance Nutrition margin is about $19M of EBITDA, or about 4% of 2026 adjusted EPS. Assumes about $1.94B revenue (guided like-for-like growth less about 9% for disposals), 15% tax and 237.6M shares.
- If Dairy Nutrition fell from its 2026 guide ($175-180M) to the middle of its medium-term range ($150-160M), about 1.2 points of brand margin would offset it.
- At EUR 18.43 (Dec 22) and EUR/USD 1.0691, the shares trade on about 12 times guided 2026 adjusted EPS (164.6-167.3 US cents, taking +22% to +24% on 134.93).

## What the market already knows
- Sep 17-18: shares fell after Bank of America argued high whey prices help Glanbia and will reverse [7]. This is the opposite of our reading and the main view to answer.
- Nov 6: Morgan Stanley cut to Underweight over costly contracted whey and competition; its 2027 brand EBITDA of $265M is about 10% below consensus [8].
- Nov 20-25: shares fell from EUR 19.25 to 16.62 as Costco relaunched Kirkland protein, reported at 8-12% below Optimum Nutrition [9].
- Average target is EUR 23.84 across 11 analysts (range 16.59-28.81, checked Dec 26), so opinion is split [10].

## Where our data may add something
On Nov 4 management said only one whey type had fallen. USDA's weekly reports show more since then [11]:

| | Oct 30 to Nov 6 | Dec 18 |
|---|---|---|
| WPC80 | about $8-10 | $5s to mid-$7s |
| WPI (isolate) | $13 to mid-$14s | $11s to $12s |

The isolate drop is one week's reading. USDA still called isolate demand strong.

## What would prove this wrong
1. Optimum Nutrition cuts prices, or runs heavy promotions, before cheaper whey arrives. Volume across all its brands was already -4.7% in Q3 (Optimum Nutrition +0.8%) on +24.5% price [12].
2. Glanbia discloses that costly contracts run past mid-2027.
3. Dairy Nutrition falls by much more than $20-25M.
4. Whey prices turn back up; some plants have cut WPC80 output [11].

Next scheduled check: full-year results, listed for Feb 24, 2027 [10].

## Sources
1. Glanbia full-year 2025 results. 2. Glanbia half-year 2026 results. 5. Glanbia pro-forma tables FY23/FY22; full-year 2023 results. 6. Glanbia half-year 2025 results. 12. Glanbia Q3 2026 statement and presentation. Files in `data/raw/glanbia/`, addresses in `data/raw/SOURCES.csv`.
3. Q3 2026 call transcript, [StockAnalysis](https://stockanalysis.com/quote/ise/GL9/transcripts/729051-q3-2026-tu/) (third party).
4. USDA WPC34 monthly average, `data/processed/wpc34_monthly.csv`.
7. [Irish Times, Sep 18](https://www.irishtimes.com/business/2026/09/18/glanbia-shares-slide-as-analyst-warns-of-reversal-in-proteinmaxxing-trend/).
8. [Yahoo/Investing.com, Nov 6](https://uk.finance.yahoo.com/news/glanbia-shares-tumble-6-morgan-092210474.html).
9. [Irish Times, Nov 25](https://www.irishtimes.com/business/2026/11/25/glanbia-sheds-half-a-billion-in-value-amid-competition-and-hedging-concerns/); prices from Yahoo, `data/processed/glanbia_daily.csv`.
10. [StockAnalysis forecast](https://stockanalysis.com/quote/ise/GL9/forecast/), checked Dec 23.
11. USDA Dairy Market News, Oct 30, Nov 6 and Dec 18, 2026, `data/raw/dmn/`.
