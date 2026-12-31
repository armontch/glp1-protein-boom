# GLP-1s and the Protein Boom

Are GLP-1 weight-loss drugs behind America's protein boom? This project tests the story with free public data, and reports how much of it holds up.

**[Open the interactive site](https://armontch.github.io/glp1-protein-boom/)** | [Two-page research note](outputs/research-note.pdf) | [Every source](docs/sources.csv) | [Every assumption](docs/assumptions.csv)

## What it found
| Question | Answer |
|---|---|
| How many people use a GLP-1? | About 35 million US adults in mid-2026 (likely range 30 to 40 million). BCG, which counts only active users, says 16 million |
| Is protein spreading beyond powder? | Yes, in searches. Everyday protein foods are up 67% relative to protein powder since 2018-21 |
| Do GLP-1s cause it? | Not shown. This data would also miss many moderate links |
| Who searches most for whey protein? | States with less obesity (-0.69 across 48 states; -0.36 after allowing for income) |
| Does insurance drive GLP-1 use? | In Medicaid, yes. Where four states cut weight-loss coverage, prescriptions fell about 50% in the average state and rose 7% elsewhere |
| Who pays? | 35% of people who have used a GLP-1 paid the full cost themselves. A 9 to 18 point rise in that share would add about $6 to $11 billion a year in card spending |

## Three original measures
- **GLP-1 Users:** Medicaid prescriptions and Google searches, fitted to CDC, Gallup and KFF surveys
- **Protein Creep:** searches for 12 everyday protein foods for every 100 searches for protein powder
- **Whey Shortage Score:** price premium, months of stock and how full plants are

[How they work](docs/research/three-metrics.md)

## How it was tested
Rules were [written before results](docs/index-plan.md), and every result is reported. Of 36 planned tests, 2 passed: the Medicaid cutoff, and peptide against whey protein searches in 2023-25. The second did not show up in 2019-22. Neither shows GLP-1s causing protein demand.

## How AI was used
Claude, an AI assistant, collected data, wrote the code and drafted text. The question, direction and judgment calls are the author's.

## Read more
- [The big search](docs/research/big-scan.md): about 48,000 comparisons, and what survived
- [GLP-1 Index and Protein Tilt](docs/research/glp1-index.md)
- [Telehealth and payments](docs/research/telehealth.md)
- [Alcohol](docs/research/alcohol.md)
- [Do GLP-1s drive whey demand?](docs/research/glp1-link.md)
- [Case study: Glanbia](docs/pitch-glanbia.md)
- [Number check](docs/number-check.md): what was confirmed, corrected or still weak
- [Prior work](docs/research/existing-work.md)

## Run it
```
pip install -r requirements.txt
python tests/test_tracker.py
python src/update_tracker.py
python src/build_dashboard.py
```
`update_tracker.py` refreshes 14 public numbers. If a source fails or gives an odd number, the last good one stays and is marked. The GLP-1 Index, 80% whey prices and user count are updated by hand. Scripts that need the original downloads will not run from this copy, because those files are not included.

## What's next
- Check the [dated predictions](https://armontch.github.io/glp1-protein-boom/#tracker) as new data arrives
- Update the self-pay figures when KFF, Novo Nordisk and Eli Lilly next report
- Test whey searches in the next state that changes GLP-1 coverage

Student research, not investment advice.
