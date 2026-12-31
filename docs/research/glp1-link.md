# Do GLP-1 drugs drive whey demand? (2026-12-26)

**Short answer:** they very likely add to it. The link holds at every step we can check, but no source measures how much of the whey price rise they caused. Call GLP-1s a **demand catalyst**, not the proven cause.

## The link, step by step
| Step | Evidence | Strength |
|---|---|---|
| 1. More people use GLP-1s | Adults currently using one for weight loss: 3% (2024) to 11% (2026) [1]. BCG counts fewer: 11M active users (2024) to 16M (2026), and expects 23M by 2028 [2] | Strong on direction; sources disagree on size |
| 2. They are told to eat more protein | A joint advisory from four medical groups says 1.2-1.6 g per kg of body weight a day has been proposed during active weight loss, against a standard 0.8. It names shakes and bars as options. In one trial 38% of the weight lost was lean mass [3] | Strong |
| 3. They buy more protein | Active users report spending 24% more on protein supplements and 7% more on protein drinks [2]. 30% say they buy more shakes and powders [4] (our source is unclear whether that means GLP-1 users or all adults surveyed) | Medium: self-reported; the 24% may rest on only 184 supplement users |
| 4. Purchase records agree in part | In a study of about 150,000 households with matched non-users, grocery spending fell 5.3% while yogurt, bars and meat snacks rose; only the yogurt rise was statistically clear [5] | Medium: strong method, but powder is not reported |
| 5. That lifts whey use | US use of high-protein whey is up about 76M lb a year since 2024 | Consistent, not proof |
| 6. That lifts the WPC80 price | Analysts at Expana and Vesper say so [6][7] | Opinion |

## Could it be big enough?
To explain **half** of the extra 76M lb, each GLP-1 user who buys more protein would need this many extra whey scoops a week:

| | 30% buy more | 47% spend more or started |
|---|---|---|
| Gallup's count (about 21M new users) | 1.7 | 1.1 |
| BCG's count (5M new users) | 7.1 | 4.5 |

One to seven scoops a week is believable. So GLP-1s **could** explain half the growth. Explaining all of it takes twice as many. Assumes a 31 g scoop and 268M adults. Leaves out other people in the household, and protein that isn't whey. Script: `src/glp1_link.py`.

The 47% comes from BCG's supplement users, so using it for every GLP-1 user is generous.

## What could the next year add?
If 47% of new users buy more, at two extra scoops a week each:

| Pace of new users | Extra whey | Share of US use |
|---|---|---|
| BCG: 3.5M a year | about 12M lb | about 2.5% |
| Gallup: 10.7M a year | about 36M lb | about 8% |

The scoop count is our assumption. One scoop halves these figures. US use has been growing 5 to 18% a year, so this is a real push but not the whole story. Table: `data/processed/glp1_forward.csv`.

## What cuts against it
- **The price halved while GLP-1 use hit a record.** WPC80 fell from about $12.75 to $6.25 per lb between June and December 2026. If GLP-1s alone set the price, that would not happen. They can lift demand; supply still decides the price.
- **Europe.** About 2% of people there use GLP-1s (reported by FoodNavigator; we did not check the original), yet EU WPC80 rose about 122% in the year to August, close to the US at 134% [6]. Whey trades globally, so US demand can lift EU prices, but the price alone can't prove a GLP-1 effect.
- **Fitness demand came first.** Protein was already growing.
- **It may not last.** BCG found protein drinks peak during use and fall back afterwards, and a third of users have lapsed [2].
- **Only five yearly data points overlap.** Both lines rise, so a correlation would look strong and mean little.

## What people say: a small YouTube sample
**Method.** Four neutral searches ("my glp-1 journey", "zepbound 6 month update", "wegovy my experience", "mounjaro journey update"). First five first-person videos from each, one per creator, over two minutes. We searched the automatic transcripts for protein and alcohol. For comparison, seven videos by people who lost weight without the drugs.

| Mentions | GLP-1 users (20) | Dieters without GLP-1s (7) |
|---|---|---|
| Protein | 12 (60%) | 6 (86%) |
| A protein drink or powder | 5 (25%) | 2 (29%) |
| Drinking less alcohol | 1 (5%) | 1 (14%) |

**What it shows:** protein is part of how GLP-1 users talk about eating. **What it does not show:** that the drug causes it. Dieters without the drugs talk about protein at least as much.

**The best single story** (outside the sample): [one creator](https://www.youtube.com/watch?v=hsEn-4lpRZs) says she was never a protein person, was told by her doctor and dietitian to eat 80 g a day, and learned to accept shakes. That is steps 2 and 3 in one person. A [doctor's video](https://www.youtube.com/watch?v=i4dejSx38Nk) opens by assuming viewers were told to reach about 100 g.

**On alcohol**, people do describe losing interest: a [guest on ITV's This Morning](https://www.youtube.com/watch?v=1vGTUNdPDn4) and [another creator](https://www.youtube.com/watch?v=9MVE3P74v0c). These were picked for the topic, so they illustrate and don't count as evidence. A nine-week trial of 48 people found semaglutide cut craving and drinks per drinking day, but not the number of drinking days [8].

**Limits:** automatic captions, one reader, search results change, and people who post videos aren't typical. The street interviews Armon remembered turned out to be in Los Angeles; see the next section. The list is in `data/processed/youtube_sample.csv` (video IDs only).

## What big fitness creators say (chosen by Armon)
Armon picked these videos and channels, so they **illustrate the story and are not counted as evidence**. We read the five videos sent, searched the channels of Will Tennyson, Jeff Nippard and Noel Deyzel for seven topics, and read seven more that looked relevant. Two others had no transcript. Views are as shown on Dec 26, 2026.

| Video | Views | What it adds |
|---|---|---|
| [Will Tennyson, protein obsession](https://www.youtube.com/watch?v=p96GxqwT8Vw) | 5.8M in 6 days | A supplement shop owner says GLP-1s have clearly raised protein prices. He says big food brands are buying up whey, and that one 5 lb isolate tub went from about $60 to $150 in a year and a half. A doctor says patients now try to get protein from chips, cereal and bars |
| [Will Tennyson, weight loss drugs](https://www.youtube.com/watch?v=hSMsjX3wEc4) | 11.4M in 2 weeks | Street interviews in Los Angeles. A nightclub worker says many colleagues use the drugs. Some users say they crave alcohol less. A doctor says alcohol has the strongest evidence among addictions, but is not clearly proven |
| [Jeff Nippard, peptides](https://www.youtube.com/watch?v=H6SiAe-VObA) | 21M in 2 months | Links GLP-1 users' fear of losing muscle to more protein powder use, and says that **may** be behind shortages and higher prices |
| [Ryder Got Gainz with Noel Deyzel](https://www.youtube.com/watch?v=obPLip8ZQcs) and [Noel Deyzel, steroids](https://www.youtube.com/watch?v=sv52UaUTj_c) | 3.5K; 267K | About peptides and steroids. Neither mentions GLP-1 drugs, so we don't use them |

**A shift in attention.** Two of Will Tennyson's earlier weight-loss videos, from about [one](https://www.youtube.com/watch?v=7lRJLKb8H3Q) and [two](https://www.youtube.com/watch?v=2rb198Hgllk) years ago, never mention GLP-1s. His newest one is entirely about them. That fits Gallup's rise from 3% to 11%, but it is one creator.

**Checking their claims**
| Claim | Our data |
|---|---|
| Whey is up 50 to 110% since 2024 | Believable. EU export value was 51% above its 2024 average in early 2026 and 139% above in October. But US spot WPC80 has since halved |
| A tub went from $60 to $150 | Much steeper than what we tracked: +31 to 33% for Optimum Nutrition at Amazon and Costco. One shop, one product, from memory |
| Makers can't produce more whey, because that needs more cheese | **Not what USDA shows.** US output of high-protein whey rose 25% from 2023 to 2025. Plants can turn more of the same whey into high-protein grades |
| Buyers are stuck with high prices | Spot prices began falling in the summer. Shop prices have not followed yet |
| Without lifting and enough protein, about 40% of weight lost is lean mass | Close to the 38% in one large trial [3] |

**Why this helps the thesis.** The shop owner describes the same chain we do: GLP-1s, then demand, then whey, then shop prices. The gap between falling whey and still-high shop prices is what a brand like Glanbia could keep.

**Cautions.** Creators earn from sponsors and views, the shop owner sells protein, and several people interviewed take retatrutide, which is not an approved drug.

## Sources
1. [Gallup](https://news.gallup.com/poll/712157/glp-usage-reaches-new-high), 5,065 adults, May 28-Jun 5, 2026. 2. [BCG, Aug 2026](https://web-assets.bcg.com/f2/fc/d4cd79f94b39909b4a61ebd75657/glp-1s-are-transforming-consumer-behavior-slideshow-aug-2026-edit.pdf), survey of 1,882 people, April 2026. 3. [Joint advisory, 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12125019/). 4. Acosta, April 2026, 2,117 adults, seen through [Vesper](https://vespertool.com/blog/how-glp-1-drugs-are-shifting-food-demand-what-9-studies-say/).
5. [Cornell, Dec 2025](https://www.news.cornell.edu/stories/2025/12/ozempic-changing-foods-americans-buy). 6. [FoodNavigator, Sep 10, 2026](https://www.foodnavigator.com/Article/2026/09/10/us-and-europe-vie-for-premium-whey-as-demand-climbs/). 7. [Vesper, Apr 2026](https://vespertool.com/blog/how-the-rise-of-glp-1-is-reshaping-the-dairy-protein-industry/). 8. [JAMA Psychiatry, 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11822619/).
Whey use: USDA and UN Comtrade, Jan-Sep figures scaled to a year; the raw trade data may overstate 2026 growth.
