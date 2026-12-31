# Lead: who gets cheaper whey first? (2026-12-24)

**Claim:** when whey prices turn, Myprotein's profits react before Glanbia's, because the two companies' purchases reach their costs at different times. High-protein whey is falling now, so the same gap may open in 2027.

**Verdict:** supported by two past turns and by what both companies say today. That is enough for a well-argued idea, not proof.

## What companies say about their buying
| Company | Latest statement | Roughly how far ahead |
|---|---|---|
| THG (Myprotein) | Oct 15: Q4 whey bought cheaper than Q3; Q1 2027 "now being secured below prevailing market rates" [1] | About one to two quarters |
| Glanbia (Optimum Nutrition) | Nov 4: first-half 2027 needs "substantially procured", at higher cost than first-half 2026; whey bought now helps in "quarter two" [2] | About two to three quarters |
| BellRing (Dymatize, Premier) | Nov 18: about two-thirds to 70% of proteins covered for the year to Sep 2027; expects protein inflation all year [3] | Up to a year, partly covered |
| Applied Nutrition | Nov 16: whey to cost more on average in the year to Jul 2027; no cover disclosed [4] | Not disclosed |

"How far ahead" is our reading of the wording. No company publishes volumes, prices or exact dates. Glanbia says it is not at "any competitive disadvantage" in buying whey [2].

BellRing is **not** a clean comparison: its main product, ready-to-drink shakes, uses mostly milk protein, not whey [3].

## The test: two past turns
Half-year EBITDA margins, `data/processed/buying_speed_margins.csv`:

| Turn in whey prices | Myprotein | Glanbia brands | Gap |
|---|---|---|---|
| **Down, 2023** | Jumped in H1 2023: 7.4% to 13.8% | Little change in H1 (12.6% for 2022 to 13.5%), jumped in H2 to 17.9% | About half a year |
| **Up, 2024** | Fell in H1 2024: 13.2% to 6.5% | Held at 17.7% in H1, then 16.1% in H2 and 12.7% in H1 2025 | Half a year to a year |

Both companies linked 2023 to whey at the time. THG: "the unwind of a period of unusually high whey commodity prices" [5]. Glanbia: "positive phasing of input costs in the second half of 2023" [6].

Chart: `outputs/lead_buying_speed.png`.

## What cuts against it
1. **Two turns is a small sample.**
2. **Myprotein's 2024 fall was not only whey.** It was also rebranding, with online prices about 11% lower, and hurt by a weak yen [7].
3. **Myprotein's 2023 jump was not only whey.** It had chosen to hold prices down in 2022, then recovered that margin [8].
4. **2026 breaks the pattern.** Myprotein's margin rose to 7.9% while whey was still climbing. It credits pricing, reformulation and less reliance on whey [9]. Whey may matter less to it than before.
5. **Not all whey has fallen equally.** Isolate is down much less than WPC80, and we don't know each brand's mix.
6. **The two margins aren't like for like.** Myprotein mostly sells direct to consumers; Glanbia sells mostly through retailers. Compare timing, not levels.
7. **Shares have partly moved.** Since Sep 10, THG is up 43% and Glanbia down 16%. Since Nov 4, THG is down 2% and Glanbia down 15%.

## What it predicts, so it can be checked
- Myprotein's margin improves in H1 2027, and Glanbia's mainly in H2 2027.
- Risk window: from January to about June 2027, a rival with cheaper whey can cut prices while Glanbia is still using costly whey.
- **Wrong if** Glanbia's brand margin rises clearly in H1 2027, or Myprotein's does not.

First check: Glanbia's results, listed for Feb 24, 2027, when it has promised an update on costs.

## In one minute
Whey is the main cost in protein powder. The price of one main grade, WPC80, has roughly halved since June. But brands buy months ahead, so they feel it at different times. In 2023 and 2024 Myprotein's margin moved about half a year before Glanbia's. Myprotein says it is already buying cheaper whey for early 2027; Glanbia has bought most of its first-half whey at higher cost. So the question is whether Glanbia can hold its prices until its own costs fall.

## Method
Second-half figures are the full year minus the first half. Glanbia did not publish first-half 2022 EBITDA in the files we have, so 2022 is shown as a full year; on a slightly different profit measure (EBITA) its margin was about 12% in both H2 2022 and H1 2023, which gives the same answer. Myprotein figures include its Claremont flavour business until it was sold in August 2025.

## Sources
1. [THG Q3 statement](https://thg.ir-data.com/article/id/559). 2. [Glanbia Q3 call](https://stockanalysis.com/quote/ise/GL9/transcripts/729051-q3-2026-tu/) (third-party transcript). 3. [BellRing Q4 call](https://stockanalysis.com/stocks/brbr/transcripts/723621-q4-2026/) (third-party transcript). 4. [Applied Nutrition call](https://stockanalysis.com/quote/lon/APN/transcripts/649256-h2-2026/) (third-party transcript).
5. THG H1 2023 presentation. 6. Glanbia full-year 2023 results. 7. THG H1 2024 presentation; FY2023 results for the yen. 8. THG FY2023 results. 9. THG H1 2026 presentation. Files in `data/raw/thg/` and `data/raw/glanbia/`.
Earlier Glanbia EBITA: [half-year 2022 release](https://www.proactiveinvestors.com/rns/details/1193474). Whey price: USDA quotes, `data/processed/wpc80_quotes.csv`. Shares: Yahoo, `data/processed/buyer_prices_daily.csv`, to Dec 24, 2026.
