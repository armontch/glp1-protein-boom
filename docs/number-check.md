# Number check (2026-12-26)

The main figures in the pitch, research note and dashboard, traced to their original file or page. The gaps are under "Weak spots". "Rebuilt" means we recalculated it separately.

## Corrected
| Was | Now | Why |
|---|---|---|
| Beer and wine falling 5 to 6% a year in 2021-22 | Beer -4.3%, wine -6.2% in 2022 | The old figure was a fitted trend, not actual yearly falls. Beer barely moved in 2021 (-0.2%) |
| Whey and margin correlation -0.3 | -0.2 to -0.3 | -0.3 needs whey prices lagged six months; the same-year figure is -0.2. Now in `src/whey_margin_check.py` |
| Isolate at $11-12 on Dec 18 | "$11s to the $12s", so up to $12.99 | We misread USDA's wording. By midpoints the fall is about 14% |
| Kirkland 16% cheaper per gram of protein | True at regular prices only | On sale to Jan 18, Optimum Nutrition is cheaper ($3.44 against $3.71 per 100 g) |
| Scorecard: rivals -1, whey timing -1, total +1 | Both 0, total +3 | Neither had crossed the sell line we wrote. The view (wait) does not change |
| Price limit of EUR 20.20 looked at odds with today's price | Explained | It applies only after good guidance, when the loss is measured to the Middle case |
| Medical groups "cite" 1.2-1.6 g per kg | "has been proposed" | Closer to the advisory's wording |
| Average analyst target EUR 23.86 | EUR 23.84 | The page has updated |

## Confirmed
| Figures | Source checked | How |
|---|---|---|
| Myprotein sales and EBITDA, H1 2022 to H1 2026 | THG results, seven files in `data/raw/thg/` | Read in filings; margins rebuilt |
| Glanbia brand sales, EBITDA and margins; 2026 and past guidance; Q3 price and volume; Dairy Nutrition range; 79% Optimum Nutrition | Glanbia results in `data/raw/glanbia/` | Read in filings |
| Whey buying statements | THG Q3 statement; Glanbia Q3 call (third-party transcript) | Re-read online |
| Dymatize -14.6% volume, +18.2% price | BellRing release, SEC | Re-read online |
| WPC80 $12.50-13.00 (June) to $5s-mid-$7s (Dec 18) | USDA Dairy Market News PDFs | Read in the PDFs |
| EU whey +26% (H1 2025 to H1 2026); record in Oct 2026 | Eurostat | Rebuilt |
| US whey use, +10.2% raw or +5.9% adjusted | USDA, UN Comtrade, USDEC | Script re-run |
| Alcohol in Jan-Sep 2026: beer -4.5%, spirits -3.0%, wine -6.6% | US TTB | Rebuilt |
| Bars containing whey, 61% to 64% | Open Food Facts | Rebuilt; only bars with a named protein source |
| Amazon $79.99 to $105.99 | Archived pages | Read in the saved pages |
| Costco and Kirkland prices, protein per tub | CostcoDrops, Slickdeals, best-proteinpowder.com | Re-read online |
| US high-protein whey output, +25% from 2023 to 2025 | USDA (WPC 50-89.9% plus isolate) | Rebuilt |
| US projects equal to 14% of output | Trade press list; USDA | Added up again |
| THG +43%, Glanbia -16% since Sep 10; 37 results days | Yahoo; Glanbia calendar | Rebuilt |
| Gallup 3% to 11%; Cornell 5.3%; alcohol trial of 48 people; EU +122% and US +134% | Original pages | Re-read online |
| BCG: +24%, +7%, -11%; 6M, 11M and 16M users | BCG deck | Read in the PDF |

## Weak spots that remain
- **Kirkland's $49.99** (January 2026) is a shopper report with no link to the post.
- **Costco's $64.99** regular price in December 2025 is worked out from $49.99 plus $15 off.
- **Acosta's 30%** was seen only through Vesper, which is unclear about who it covers. It is used only as the lower case in the scoop estimate.
- **Europe's 2%** GLP-1 use comes from FoodNavigator; the original was not opened.
- **Capacity figures** come from trade press, not company filings.
- **Broker views** (Bank of America, Morgan Stanley) come from news reports. Not re-read in this check.
- **The valuation inputs** (growth, margins, multiples) are our judgment, so there is no source to check.

**Added December 27:** Gallup figures typed from its own table. Trial figures read from PubMed abstracts. Peptide, narrow-test and power figures rebuilt by `peptide_fair_test.py`, `narrow_tests.py` and `test_power.py`. New tracker feeds match our earlier Medicaid and TTB downloads. The December 11 THC cap comes from search summaries, not an opened page.

**Added later on December 27:** KFF shares, dates and margins read on KFF's own pages; Cornell changes read on its page. Households (135 million) come from a search summary of the Census series on FRED, page not opened. Adults (about 268 million) is our rounded figure. User, own-measure and healthy-search figures rebuilt by `users_estimate.py`, `own_measures.py` and `healthy_treats.py`.

## Telehealth and Coverage Cliff, added December 27
| Figure | Checked against | Status |
|---|---|---|
| Prescriptions down 59% in four states, up 1% elsewhere | Medicaid files | Rebuilt |
| 35% paid the full cost themselves | KFF March 2026 PDF, question 10 | Read |
| 17% online, 76% doctor | KFF page, November 2025 | Read |
| 40-45% of Zepbound sales self-pay; starting prices | Reuters, carried by TimesLIVE | Read; Lilly's own figure not seen |
| Hims & Hers Q3 2026 | Company release | Read |
| Healthcare payments deals | FT Partners report and pages | Read; the firm's own account |
| JAMA 84% | Newsweek and search summaries | Paper itself not opened |
| Households in the four states, 21.5 million | Census figures quoted in a search result | Table not opened |
| Peptides+ prices, FDA panel vote | Trade sites | Company and FDA pages not opened |

## Big search, added December 27
| Figure | Checked against | Status |
|---|---|---|
| Whey against obesity by state, -0.69; -0.36 without income | Google Trends 2024, CDC 2025, Census SAIPE 2024 | Rebuilt; age not checked |
| Cutoff states -50%, others +7% (state averages) | Medicaid files | Rebuilt; differs from 59% because that adds the four states together |
| 48,000 comparisons | `scan_summary.csv` | Rebuilt |

## Three measures, added December 27
| Figure | Checked against | Status |
|---|---|---|
| CDC 9.8% (past year), Gallup 11%, KFF 12% | Original pages | Read; CDC and Gallup through a page-reading helper |
| KFF 6%, May 2024 | KFF page, read earlier | Read |
| Protein Creep 53 to 88, 116 in 2026 | Google Trends chart table | Rebuilt; protein powder matched in all four pulls |
| Whey Squeeze | Eurostat, USDA, CME files | Rebuilt |
| New plants, 83 million lb | Trade press in `dd_capacity.csv` | Not confirmed with the companies |

## Review round, added December 28
| Figure | Checked against | Status |
|---|---|---|
| CDC 26.5%, 6.9 million (2024) | CDC data brief 537 | Read through a page-reading helper |
| WPC80 $12.75 to $6.25; isolate $14 to $12 | USDA Dairy Market News text | Rebuilt; middle of quoted ranges, words turned into numbers |
| Stockpiles, orders cut from 12 to 6 | Dairy Processing | Read; one trader's account |
| Milk protein swapped in | Agriland, quoting DCA | Read |
| Optimum Nutrition label order | US label database | Read; amounts of each are not given |
| Self-pay Wegovy 100,000 to 120,000 | Novo Nordisk filings | Read through a helper |
| KFF 11% to 17%, 19% to 27%, 35% | KFF poll files | Read |
| Prices, pay, Fed rate, cocoa, sugar, corn | FRED | Rebuilt in `review_checks.py` |
| Insurer pays pharmacy, card pays copay | General knowledge | **Not sourced** |
| J.P. Morgan's and BCG's user counts | BCG read earlier; J.P. Morgan from a search summary | J.P. Morgan is not used on the site |

## Full audit, December 29
Sources re-opened are marked in `docs/sources.csv`. **Could not be re-opened:** Dairy Processing and Agriland (blocked; read on December 27), the JAMA paper (paywalled; the university's release was read), ClinicalTrials.gov (blocked), PubMed pages (blocked; abstracts read through PubMed's data service), Hershey's results (blocked; not used). Gallup's 1997 to 2023 drinking history was typed from its table earlier and did not load this time.

**Worked out by us, not quoted:** 26.3 million past-year users (9.8% of 268 million adults); 5.1% of all adults with no diabetes (5.7% of the 90% without it); $325 a month; $10 to $15 billion of self-pay sales.

**Checked on December 29:** leaving out any one food, Protein Tilt averages 7.8 to 11.6 since mid-2022, against 0.7 to 4.1 in 2016 to 2019. Homes affected by the Medicaid cuts: 175,500 to 526,600 people (JAMA) over 21.5 million homes (Census) is 0.8 to 2.4%. Our own prescription count gives 1.0%.
