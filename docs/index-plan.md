# Index and test plan (written 2026-12-26, before any of these tests were run)

**Question:** as GLP-1 use grows, do protein foods pull ahead of treat foods?

## Two measures we build ourselves
**1. GLP-1 Index (2025 = 100).** The average of two US series, each set to 100 for 2025:
- Medicaid GLP-1 prescriptions, leaving out California, Pennsylvania, South Carolina and New Hampshire, which ended weight-loss coverage in January 2026
- Google searches for Ozempic, Wegovy, Zepbound and Mounjaro

England's prescriptions are kept apart as an outside check. Wikipedia views are left out because the site's whole traffic is falling. Lilly's sales were not available to a script.

**2. Protein Tilt.** How much faster protein dairy grows than treat dairy, from one USDA report:
- Protein: cottage cheese, yogurt, high-protein whey (WPC 50-89.9% and isolate)
- Treats: regular ice cream, low-fat ice cream, sherbet
- Tilt = average yearly growth of the first group minus the second

Milk supply, inflation and the economy affect both groups, so much of that should cancel out.

## What we compare
Quarterly. The **change on a year earlier in the GLP-1 Index, in points**, against the yearly growth of each outcome. We use points, not percent, because demand should follow the number of people added. Percent growth was fastest when hardly anyone used the drugs. (Our earlier test used percent and failed. This is a new test, not a replacement; both are reported.)

| Main test | Outcome | Expected |
|---|---|---|
| 1 | Protein Tilt | Up |
| 2 | Price of "other dairy" (includes yogurt) minus price of ice cream | Up |
| 3 | EU high-protein whey price | Up |
| 4 | Chicken price minus all groceries | Up |
| 5 | Beef price minus all groceries | Up, but a cattle shortage also explains this |
| 6 | Beer, wine and spirits volume, average growth | Down |
| 7 | 51 states: more GLP-1 searches in 2025, bigger rise in protein searches than treat searches since 2018-19 | Up |

## Pass rules
1. **Luck check, tests 1-6:** we create 10,000 pairs of unrelated series that drift as slowly as the real ones, and count how often they match as well. **Test 7:** 10,000 shuffles of the states.
2. **Seven tests:** Holm correction. Pass = below 0.05 after it, in the expected direction.
3. **Then we try to break it.** Anything that passes must also survive: dropping either half of the index, dropping any one food, removing a steady trend, England's prescriptions instead, and comparison series that GLP-1s should not move (butter, ordinary dry whey).

## The wide search
Every GLP-1 and peptide measure against every food, price and alcohol series, with delays of 0 to 4 quarters. With that many pairs, some will match by luck. We control the false-discovery rate at 10% and call survivors **leads, not findings**.

## Already seen when this was written
National Google search numbers; that October 2026 cottage cheese output rose 9 to 18% on a year earlier; the earlier test of Medicaid against whey use. Published studies say GLP-1 users buy more yogurt and less meat, so we do not expect much from tests 4 and 5.

---
## Added after the first results, before the next data was collected
None of the seven main tests passed. The wide search gave three leads, all peptide searches: against whey protein searches, and twice against multivitamin searches.

**Confirmation test, on new data.** Across the 51 states, from 2024 to January-November 2026: did whey protein searches rise more where searches for "peptides" and "retatrutide" rose more?
- Pass = correlation above zero, below 5% on 10,000 shuffles, **and** still below 5% after removing the rise in multivitamin searches.
- One test, one try.

**Break-it checks on the national lead:** leave out 2026; remove multivitamin searches; use monthly data.

---
## Added 2026-12-27, before the next data was collected: was our vitamin check too strict?
**Armon's point:** people who use peptides probably take vitamins too. If so, multivitamins are not a neutral comparison, and removing them could erase a real link. That is a fair criticism of the last check.

**A fairer test.** If peptide users drive supplement searches, then:
- **Should rise with peptides (stack group):** creatine, magnesium, electrolytes, b12
- **Should not (other-people group):** prenatal vitamins, kids vitamins, melatonin, fiber supplement

These groups are our judgment, set before looking. Google searches, US, monthly, January 2022 to November 2026.
1. **The April 2026 jump:** April 2026 divided by the average of January to November 2025. If the stack group jumps at least twice as much as the other group, that supports Armon's idea. If both jump about the same, something else lifted all supplements.
2. **Did it last?** Peptide searches in September to November 2026 are still well above a year earlier. If peptide users drive the rest, the stack group should be up on the year too, by more than the other group.
3. **Before the jump:** monthly growth on a year earlier, January 2023 to December 2025 only. Peptides against whey protein, using the drifting-series luck check, with no vitamins removed. Pass = above zero and below 5%.

---
## Added 2026-12-27, before collecting the data: narrower tests
**Why:** Armon asked us to look at smaller groups, since the first seven tests compare very broad totals. The first seven stay on the page. These are five more tries, so the count goes up and is reported.

| Narrow test | What we compare | Expected |
|---|---|---|
| A. Does the index measure use? | Yearly change in Medicaid prescriptions against yearly change in Google searches, by quarter | Up |
| B. Obesity by state | More GLP-1 searches in 2025 against the change in adult obesity, 2021-22 average to the latest CDC year | Down |
| C. Drinking by state | Same, against the change in the share of adults who drank in the past 30 days | Down |
| D. Yogurt and cottage cheese by state | Same, against the change in searches for them, 2021-22 to 2025 (only if Google supplies it) | Up |
| E. Did the Protein Tilt really shift? | The biggest jump in its average at any date, not just the date we liked | A real jump |

**Rules.** B, C and D first remove each state's starting level, because high states tend to drift back. Luck checks: 10,000 shuffles of states for B to D; the drifting-series check for A; for E, 10,000 made-up series that drift like the real one, each allowed to pick its own best date, using at least six quarters on each side. Holm correction across the tests that run. Pass = below 5% after it, in the expected direction.

**What a pass would mean.** A only shows that the index is a sound measure. B and C link drug interest to health and drinking, not to protein. E shows that protein demand shifted, not why. None proves that GLP-1s moved protein prices.

---
## Added 2026-12-27, after the fairer peptide test: one confirmation, before collecting its data
The peptide and whey link passed in 2023-25 (0.76). To confirm it on separate data, we ask: did whey protein searches rise more in **states** where peptide searches rose more, from 2022 to 2025? This leaves out 2026, whose supplement searches look unreliable. Pass = above zero and below 5% on 10,000 shuffles. One try. We also show how peptides match unrelated words (umbrella, cookies, soda), which should be weak.

---
## Added 2026-12-27, before running: three tests of our own measures
**Why:** Armon wants the Tests page to rest on at least one solid trend, ideally in a measure we built. The earlier tests asked whether two slow national series move together with about 26 quarters. These ask questions our data can answer better. They bring more tries, so all are counted and shown whatever happens. **This is the last round.** If none passes, the page says so.

| Test | Question | Data | Expected |
|---|---|---|---|
| F. Is the tilt real? | Is the average Protein Tilt above zero? | 42 quarters, 2016 to 2026 | Above zero |
| G. Does the tilt match what people want? | Does the Protein Tilt move with a new **Search Tilt**: growth in Google searches for protein powder, high protein, cottage cheese and greek yogurt, minus growth in searches for ice cream, cookies, candy and soda? | about 31 quarters | Up together |
| H. Do investors price it in? | On days when GLP-1 makers (Lilly and Novo, average) beat the market, do protein stocks (BellRing, Simply Good) beat treat stocks (Hershey, Mondelez, PepsiCo)? We call that gap the **Stock Tilt**. | about 1,390 days from June 4, 2021 (Wegovy approval) | Up together |

**Already seen:** for F, we knew the tilt averaged 2.2, 4.3 and 9.7 in three periods, so a pass would not surprise us; the test only asks if luck could explain it. For G and H nothing has been looked at.

**Luck checks.** F: 10,000 made-up series with a true average of zero that drift like the real one, with the drift rounded up because short data understates it. G: the same drifting-pairs check as the main tests. H: first remove the moves of the S&P 500 and the staples fund (XLP) from both sides, then shuffle the days in weekly blocks 10,000 times. Holm correction across the three. Pass = below 5% after it, in the expected direction.

**Then we try to break whatever passes.**
- F: drop each food; only the years before 2022; swap the protein foods for butter and sour cream (if those beat treats just as clearly, the tilt is about treats fading, not protein).
- G: drop each search word; swap protein searches for "umbrella".
- H: the same test before June 4, 2021 (should be weaker); Lilly and Novo apart; drop each stock; drop the 10 biggest days; two halves.

**What a pass would mean.** F: Americans' dairy output really is shifting to protein. It says nothing about why. G: the tilt reflects public interest. H: investors link the drugs to food choices. That is belief, not proof of what people eat.

---
## Added 2026-12-27, before collecting the data: healthy or regular ice cream and soda?
**Results of F, G and H:** none passed (`own_tests.csv`). That round is closed. This is a separate question from Armon about the peptide and whey result.

**Armon's point:** ice cream and soda searches matched peptides (0.67 each), which we read as a warning sign. But were those searches for healthy versions? If so, the match would fit a health-conscious trend instead. Google counts any search containing the words, so "ice cream" includes "protein ice cream", and "soda" includes "baking soda".

**Searches (US, monthly, January 2022 to December 2025), fixed now:**
- Healthy ice cream: protein ice cream + healthy ice cream + low calorie ice cream + keto ice cream
- Regular ice cream: ice cream, minus searches with protein, healthy, calorie, keto or sugar
- Healthy soda: zero sugar soda + diet soda + healthy soda + prebiotic soda + olipop
- Regular soda: soda, minus searches with baking, zero, diet, healthy, prebiotic or club

**Test.** Growth on a year earlier, 2023 to 2025, against peptide searches, with the same luck check. Two tests (healthy ice cream, healthy soda), Holm corrected. **Support for the idea** = the healthy version is above zero, below 5% after correction, **and** matches peptides more closely than the regular version. If the regular version matches as well or better, the warning sign stays. Either way it is about interest, not cause.

---
## Added 2026-12-27: turning the GLP-1 Index into a number of users
**Armon's idea:** use polls taken at known dates to find a multiplier (users per index point), then apply it.
**Benchmarks:** KFF, adults currently taking a GLP-1 for any reason: 6% (Apr 23-May 1, 2024), 12% (Oct 27-Nov 2, 2025), 12% (Feb 24-Mar 2, 2026), each +/-3 points. We use KFF because, like the index, it covers diabetes as well as weight loss. Gallup asks about weight loss only.
**Method:** multiplier = users / index in the poll's quarter. Between polls it moves in a straight line; after the last poll it stays at the last value. No estimate before the first poll.
**Check, set before computing:** use each poll's multiplier to predict the next poll. Good = within that poll's 3-point margin.

**Results, December 27.** Healthy or regular: not supported. Healthy ice cream 0.47 (11% after correction), healthy soda -0.39, against regular ice cream 0.67 and regular soda 0.72. User count: the May 2024 multiplier missed the November 2025 poll (6.5% against 12%); the November 2025 one was within the margin for March 2026 (14.0% against 12%).

---
## Added 2026-12-27, before looking at any state sales or search results: the Coverage Cliff
**What changed.** Four state **Medicaid** programs (California, New Hampshire, Pennsylvania, South Carolina) stopped paying for GLP-1s for weight loss on January 1, 2026 (KFF, Milliman). This is Medicaid, the program for people with low incomes, not Medicare. We already knew that prescriptions fell. North Carolina is left out because it stopped in October 2025 and restarted in December.

| Test | Question | Data | Expected |
|---|---|---|---|
| I. Groceries | Did food store sales speed up in the four states compared with the others, as people came off the drugs? | Census monthly state retail sales, food and beverage stores (code 445), growth on a year earlier. January-September 2026 minus January-September 2025 | Up |
| J. Going online | Did people in the four states search more for ways to buy a GLP-1 without insurance? | Google Trends by state, July-November 2025 against January-May 2026: glp1 online + semaglutide online + tirzepatide online + lillydirect + novocare. Natural log change | Up |

**Luck check.** Pick any four states at random 10,000 times and see how often their gap is as large, in either direction. Holm correction across the two. Pass = below 5% after it, in the expected direction. One try each.

**Size check, also fixed now.** For I, we work out how large the effect could be: prescriptions lost / 3 (monthly fills in a quarter) = users lost; users / households x 5.3% (Cornell's grocery cut) = expected change in sales. We compare it with the smallest gap the test could detect. If the expected change is far smaller, a miss says nothing about whether GLP-1s matter.

**Then we try to break it.** Drop each of the four states; use general merchandise (452) and building supplies (444) as sales that should not react; for J, use brand names (ozempic + wegovy + zepbound) to see if all GLP-1 interest moved.

**Results of I and J.** Neither passed. I: food store growth 0.3 points lower in the four states (p 0.88). Expected change about 0.06%, against a smallest visible gap of 4.7 points, so the miss says nothing about GLP-1s. J: online-buying searches fell slightly less in the four states (+0.06 log points, p 0.65). Added afterwards, and labelled so: without Wyoming and Kansas, whose early-2026 Google data looks wrong, +0.11 (p 0.26). The project total is now 25 tests.

---
## Added 2026-12-27, before running: the big scan
**Why:** Armon asked for the narrowest possible search across every trend we track. Going narrow means many tries, and some will match by luck. So the scan searches one stretch of time and checks its hits on a later stretch it did not use.

**Data.** Every monthly series we hold: Google searches, US dairy output, food prices, alcohol volumes, US and EU whey trade, whey stocks and prices, share prices, England's GLP-1 prescriptions. Each is put in a topic. Pairs inside one topic are skipped, because they match for dull reasons (two whey grades, two alcohol stocks).

**What is compared.** The change from one month to the next, after removing the usual pattern for that calendar month. Monthly changes give up to about 100 points instead of 26, and steady trends drop out. Delays: 0 to 6 months, in both directions. A second pass uses growth on a year earlier, delays 0, 3 and 6.

**Step 1, search:** data up to December 2023. Keep pairs at a 5% false-discovery rate.
**Step 2, check:** only the kept pairs, one delay each (the strongest), on January 2024 onward. Pass = same direction and below 5% after Holm correction. Seasonal patterns are worked out separately in each stretch, so nothing leaks across.
**Step 3, luck benchmark:** repeat both steps on scrambled data (each topic's history shifted in time by a random amount, separately from the others) and count how many pairs pass by luck.
**Step 4, try to break it:** drop the 3 biggest months; use rank correlation; remove the S&P 500 (shares) or the unrelated word "umbrella" (searches).

**Labels.**
- *Strong:* passes steps 2 and 4, and the two series come from different sources.
- *Same source:* passes, but both are Google searches or both are share prices, which can move together for technical reasons.
- *Obvious:* passes, but we would expect it without GLP-1s (for example dry whey price and whey export price).

**GLP-1 pairs get their own list**, since they are the question. Most GLP-1 searches barely existed before 2021, so for those the search stretch is January 2022 to June 2024 and the check is July 2024 onward. Pass rules are the same.

**States.** All pairs of state measures we hold (GLP-1, peptide, protein and treat searches, obesity, drinking, food and restaurant sales), 5% false-discovery rate, 10,000 shuffles. There is no later data to check these on, so they can only be leads.

**Already seen:** peptides and whey searches in 2023-25; the other results above. A pass for that pair would not be new evidence.

**Result of the big scan.** About 48,000 comparisons. One pair passed: searches for "high protein" and "creatine", same month (0.51 to 2023, 0.83 from 2024). Then it failed closer checks chosen after seeing it: 0.32 (p 0.12) in 2024-25 without 2026, whose early-2026 supplement searches all jump together, and **-0.54** in 2018-19. We do not count it as a finding. No GLP-1 or peptide pair passed.

---
## Added 2026-12-27, after the big scan and before running: a second, better-aimed round
**Why:** with 48,000 tries, only a huge link can pass. Fewer, less noisy comparisons can see smaller ones. This round was added because the first came up nearly empty, and we say so.

**1. Topics, not single series.** Average each topic's series (each scaled to the same spread), then compare topics: monthly change and yearly growth, same month only. Search to December 2023, 5% false-discovery rate; check from January 2024. **Google data stops at December 2025**, because early 2026 looks wrong. Pass = same direction and below 5% after Holm on the check.

**2. States.** Every pair of state measures, starting levels removed for changes, 10,000 shuffles, 5% false-discovery rate. Pairs that are the same thing twice are skipped. No later data to check on, so these are leads.

**3. Test K, the Medicaid cutoff.** Did Medicaid GLP-1 prescriptions fall more in the four states that ended weight-loss coverage than elsewhere? Log change, Q4 2025 to Q2 2026, North Carolina left out, against 10,000 random picks of four states. Break-it checks: drop each state; the same quarters a year earlier (should show nothing). We already knew the size of the fall, so this asks only whether luck could explain it. A pass is about insurance and drug use, not protein.

**Results of the second round.** Topics: 289 pairs, 12 reached the check, none passed. States: 87 pairs, 4 leads. Test K passed (p 0.0004; -50% against +7% for the average state). Project total: 26 planned tests, 2 passed.

**Checks on the state leads, chosen after seeing them, before running:** (a) remove differences in median household income (Census SAIPE); (b) leave out the South; (c) drop the 5 states that help the link most; (d) repeat with another year of searches or obesity where we hold one. A lead that keeps its direction and stays below 5% in (a) to (c) is called **sturdy**. Protein against treat searches is left as is, since both are Google food searches.

---
## Added 2026-12-27, before building: three metrics, one timeline
**Why:** Armon wants one original metric for each link in the chain (GLP-1 use, protein products, whey), tracked side by side.

**1. GLP-1 Users (millions).** The old estimate leaned on three KFF polls. A CDC survey published November 12, 2026 (8,118 adults, July-August 2025) found 9.8% used one **in the past 12 months** (95% range 9.0 to 10.7). Our old figure for that quarter was 11.2% **currently** using, which cannot be higher than past-year use. So it was too high.
- New method: users = GLP-1 Index x a multiplier that changes in a straight line over time, fitted to all polls at once: KFF 6% (Q2 2024), CDC 9.8% (Q3 2025), KFF 12% (Q4 2025), KFF 12% (Q1 2026), Gallup 11% (Q2 2026, weight loss). Tighter polls count more. We add 1 point of extra error to every poll because pollsters differ.
- CDC counts past-year use, so it is slightly high for current use. Gallup covers weight loss only, so it is slightly low. We use both as they are and say so.
- **Solid = leave each poll out, predict it from the others, and land inside that poll's own error** (its margin and the extra point combined). We report how many of five pass.

**2. Protein Creep.** Of all food products newly listed in USDA's branded food database (US market, by the first date each barcode appears), what share have "protein" in the name? Two versions:
- *All foods.*
- *Everyday foods* (**the headline**): leaves out the categories where protein is normal: protein powders, bars, shakes, supplements and meal replacements. This catches protein water, ice cream, chips, cereal and pasta.
- Also *breadth*: how many food categories had at least one such product in the past 12 months.
- Checks: the same share for "gluten free", "organic" and "low fat", which should not follow the same path. Months where a bulk upload swamps the data are shown and handled by a rule: quarters with fewer than 1,000 new products are dropped.

**3. Whey Squeeze.** How tight is high-protein whey? The average of three signs, each measured in standard deviations from its own normal since October 2020:
- *Price premium:* EU high-protein whey price against ordinary US dry whey
- *Thin stocks:* US stocks of WPC 50-89.9% and isolate, in months of output, turned upside down
- *Full plants:* US output against its highest month in the past two years
Zero is normal; above zero is tight. New factories are tracked beside it, not inside it, because opening dates are only announced, not measured.

**Company talk (extra).** Share of SEC filings that mention protein products or GLP-1s. Shown only if the counts look usable.

**Tests, three only.** Quarterly change on a year earlier, drifting-series luck check, Holm correction, pass below 5% in the expected direction. These use the GLP-1 Index (long history), since the users series starts in 2024.
| Test | Question | Expected |
|---|---|---|
| L | Does Protein Creep rise when the GLP-1 Index rises? | Up |
| M | Does the Whey Squeeze tighten when Protein Creep rises? | Up |
| N | Does the Whey Squeeze tighten when the GLP-1 Index rises? | Up |
We also show delays of 1 to 4 quarters, as description only. The project total becomes 29 planned tests.
**Trend check:** is the rise in Protein Creep itself real? We compare 2018-2021 with 2023 onward, shuffling whole years, and against the three control words. This is a description of a trend, not a GLP-1 test.

**Source change for Protein Creep, before any result for 2024 onward was used.** USDA's file fails our 1,000-a-quarter rule from 2024: its main feed ends in 2023 and the rest is a few hundred items, mostly from one supplier at a time. We use **Open Food Facts** instead: products tagged as sold in the US, by the date a shopper first added them. Same recipe: share of newly added products with "protein" in the name, everyday foods as the headline. Differences and rules:
- "Newly added" is when someone first scanned it, not the launch date. An old product can be added late.
- Bulk uploads can swamp a month. If one contributor adds more than 20% of a quarter's products, that contributor's products are left out of that quarter.
- Second reading, set now: the share of new everyday foods that get at least 20% of calories from protein (the EU's "high protein" line). Names can be marketing; labels are not.
- USDA 2020-2023 is kept as a cross-check only.

**Protein Creep from Open Food Facts: built, then rejected.** The share of new everyday foods with "protein" in the name rose from 0.8% (2020-22) to 1.5% (2025-26), and it held across brands. But the people adding products changed almost completely. The seven contributors active in both periods show **no rise** (0.9 times, range 0.65 to 1.5). So we can't tell new products from new scanners. Tests L and M were run on this version and did not pass (L: -0.40, p 0.10; M: -0.06, p 0.80). They count.

---
## Added 2026-12-27, before collecting the data: Protein Creep, version 2 (searches)
**What it measures now:** how far *interest* in protein is spreading from powder into ordinary foods. This is demand, not launches.
- **Everyday protein foods** (one combined search): protein ice cream + protein water + protein chips + protein cereal + protein coffee + protein pasta + protein soda + protein popcorn + protein pancakes + protein yogurt + protein bread + protein cookies
- **Protein powder**, in the same Google comparison, so both share one scale
- **Protein Creep = everyday protein food searches for every 100 protein powder searches.** A ratio inside one query cancels Google-wide changes, such as the early-2026 jump.
- **Control, same query:** gluten free ice cream, chips, cereal, pasta, pancakes, bread, cookies combined. If this ratio rises the same way, people are just searching more specifically, and the metric fails.
US, monthly, January 2018 to November 2026.

**Checks set now.** (1) Rise from 2018-2021 to 2023 onward, shuffling whole years, below 5%. (2) The control must rise less than half as much. (3) The rise must hold for at least 8 of the 12 foods taken one at a time, if Google supplies them.
**Tests L2 and M2:** the same as L and M with the new version, plus N as already run. Holm across L2, M2 and N. Planned total becomes 31. If version 2 fails its checks, there is no version 3.

**Changes forced by Google's length limit, made before seeing any data:** the 12 foods were split into three groups in the same comparison and added up. The control dropped gluten free ice cream, chips and cereal, leaving bread, pasta, cookies and pancakes.

**Result:** all three checks passed (up 67%, p 0.03; control fell 35%; 10 of 12 foods rose). Added afterwards: without 2026, up 49%. Tests L2 (0.18), M2 (0.22) and N (-0.21) all failed.

## Added 2026-12-28, before running: Armon's review round
**1. Where in the range do GLP-1 users sit?** The old count was the middle of a symmetric range. New version builds from parts, using only facts already published:
- *2024, by parts.* CDC: 26.5% of adults with diagnosed diabetes were taking an injectable GLP-1, 6.9 million people (95% range 24.7 to 28.5%). Gallup: 3% of adults used one for weight loss. Some people are in both groups. Overlap: anywhere from none to 36%. The 36% comes from 2025: Gallup has 8% using for weight loss, CDC has only 5.1% of all adults who used one and never had diabetes.
- *CDC summer 2025 is a ceiling for current use*, because it counts anyone in the past year. Share still on it: 67% to 100% (67% = Gallup 2025 current 8% over ever 12%).
- *Gallup 2026 covers weight loss only.* Same overlap; diabetes users added at CDC's 2025 rate, times 1.12 growth (IQVIA, in Novo's report) and the same share still on it.
- KFF's three polls stay. Same one-point allowance for pollster differences. Draw every unknown 20,000 times, fit, throw out draws where the 2025 estimate is above that draw's CDC ceiling. Report the middle draw and the 95% range, whatever they are.
We knew all these figures when choosing the method, so this is a better-reasoned estimate, not a test.

**2. Treat searches (new, beside Protein Creep, which does not change).** Classic treats with no common healthy version: donuts, cupcakes, french fries, candy bars. US, monthly, Jan 2018 to Nov 2026, one Google comparison with protein powder. Report 2018-21 against 2023-26 for each word, including any that rise.

**3. Is any link between the three measures hiding in how we built them?** Instead of picking a tweak that works, run every reasonable version: GLP-1 (index, Medicaid only, searches only), protein (Creep; everyday foods against treats; everyday foods alone; Protein Tilt), whey (score; each of its three parts), delays of 0 to 4 quarters. Report how many fall under 5% and compare with the 5% luck would give. No version is promoted to a finding from this.

**4. Labels.** Under 5% after correction = passed. **5 to 10% = leaning.** Added at Armon's request after results were known, so it is applied to every test, and "leaning" is never called significant.

**5. Telehealth.** One new test (O): did the share of GLP-1 users who got it from an online provider rise between KFF's May 2024 and November 2025 polls? Two-sided two-proportion test, sample sizes cut by a design effect of 1.7. Planned total becomes 32.

**6. Prices.** Description only: grocery inflation against the Fed's rate, wages, and input costs (cocoa, sugar, corn, cattle).

**Follow-up written before running (overlap check).** The strongest of the 200 versions was Protein Tilt against the whey score, 0.84. Both use US high-protein whey output. So rerun with whey taken out of the tilt (cottage cheese and yogurt minus treats), and against whey parts with no output in them: the price premium, and raw stocks in pounds. If the link lives only where output is shared, it is built in and does not count. It counts as a lead only if whey-free tilt against the score AND against the price premium are both under 5%, and the score link survives multiplying by 200 versions.

### Results, 2026-12-28
1. **Users.** Q2 2024: 13.6M (9.0 to 18.2). Q2 2026: 34.9M (29.6 to 40.0). Leaving out any one source gives 33.7 to 35.4M for Q2 2026.
2. **Treats, 2018-21 to 2023-26:** donuts, cupcakes, french fries and candy bars together -15%. Without 2026: together -14%, donuts -14%, cupcakes -23%, french fries +6%, candy bars +6%. The site shows the version without 2026, because of that spring's search jump. This choice was made after seeing the data.
3. **200 versions:** 16 under 5%, against about 10 from luck. GLP-1 and protein 1 of 60; GLP-1 and whey 9 of 60; protein and whey 6 of 80. No finding.
4. **Overlap check: failed.** Without whey output in both, 0.84 falls to 0.11 (p 0.69).
5. **Labels:** only the Stock Tilt is leaning (6.5%).
6. **Test O: not passed** (p 0.18). Planned tests: 32, 2 passed.
7. **Prices:** no sign that rates explain grocery prices (link 0.07). Description only.

## Added 2026-12-29, before running: four more tests from the full audit
**Why:** Armon asked for more tests where they make sense. Each closes a hole we already knew about or uses data nobody has looked at. No tweaking afterwards. Planned total becomes 36; every corrected chance on the site is redone for 36.

| Test | Question | Data | Expected | Known weakness |
|---|---|---|---|---|
| P | Does the whey search and obesity link survive age as well as income? | 48 states: whey searches 2024, obesity 2025, share of adults aged 18 to 34 (Census 2024), median income (Census 2024). Partial correlation, 20,000 shuffles | Still negative | The link itself was seen first; only the age control is new |
| Q | When four states cut Medicaid coverage, did whey protein searches fall there against other states? | Change in log searches, 2024 to 2026, CA NH PA SC against the rest, without North Carolina. All ways of picking four states | Down, if GLP-1s drive whey demand | This is the only test aimed at cause. But about 1 home in 100 was affected, so it can only see a large effect |
| R | Did peptide and whey searches also move together before 2023? | Yearly growth by month, 2019 to 2022, months not used in the passing test | Up | We may have glimpsed these months in the early 1,377-pair search |
| S | Do classic treat searches slow when the GLP-1 Index speeds up? | Yearly growth by quarter, donuts + cupcakes + french fries + candy bars, 2020 to 2025. 2026 left out because of the Google jump | Down | About 24 quarters, so moderate links are easily missed |

Same circular-shift or shuffle methods as before; two-sided. Pass = under 5% after Holm over these four, and we also show the chance after allowing for all 36.

**Self-pay correction.** KFF's 2024 payment question went only to insured users. The uninsured 9% were not asked. So 17% is a floor and 26% (if all of them paid in full) a ceiling. 2025: 27 to 30%. 2026: 35%, everyone asked. Report the range and test it against the ceiling, the least favorable case.

**Self-pay size.** Two ways: (1) users x share x price, with a price from the companies' own price lists; (2) from what Novo and Lilly report selling to self-payers. Show both and any gap.

### Results, 2026-12-29
| Test | Link | p alone | After allowing for four | Verdict |
|---|---|---|---|---|
| P: whey and obesity, income and age removed | -0.36 | 0.013 | 0.051 | Leaning |
| Q: whey searches where Medicaid cut coverage | 5% lower | 0.62 | 1 | Not passed; could only see a fall of about 44% |
| R: peptides and whey, 2019 to 2022 | 0.29 | 0.13 | 0.40 | Not passed; same as peptides and umbrella |
| S: GLP-1 Index and classic treats | -0.09 | 0.84 | 1 | Not passed |

None would pass after allowing for all 36. The two earlier passes still do (about 1% and 3%). R weakens the peptide result: the link is new since 2023.

**Self-pay:** insured users 19% to 27%, p 0.15. Everyone, least favorable, 26% to 35%, p 0.12.
