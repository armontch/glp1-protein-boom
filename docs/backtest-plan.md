# Backtest plan (written 2026-12-26, before any result was seen)

**Question:** does the data this project tracks carry real information, or could the patterns be luck?

Five main tests. All are reported, pass or fail.

| Test | What it asks | Method | Expected |
|---|---|---|---|
| **A. Whey as a forecast** | After whey gets dearer, does Glanbia lag the market over the next 3 months? | Correlation of the 3-month change in EU whey price with Glanbia's next 3-month return minus the STOXX Europe 600. Monthly, as far back as both go | Negative |
| **B. A trading rule** | Does Glanbia do better when whey is cheaper than 6 months ago? | Average monthly return against the market in "cheaper" months minus "dearer" months. Then the return after costs (1.1% to buy, 0.1% to sell) | Positive |
| **C. Results days** | After a results-day jump of more than 5%, does Glanbia keep beating the market for 60 trading days? | Average return against the market, compared with 10,000 random sets of days | Positive |
| **D. Who moves first** | Does Myprotein's margin change lead Glanbia's by half a year? | Correlation of Myprotein's change with Glanbia's change one half later, compared with every possible ordering | Positive |
| **E. GLP-1s and whey** | When GLP-1 use grows faster, does whey use grow faster? | Correlation of yearly growth in Medicaid GLP-1 prescriptions and in US high-protein whey use, by quarter, to the end of 2025 (four states ended coverage on Jan 1, 2026) | Positive |

## Rules
1. **No peeking at the future.** EU whey data appears about two months late, so each month uses only prices from two months earlier.
2. **Is it luck?** For A and B we slide the whey series against the share price to every other starting point, and count how often chance does as well. This keeps the trends in the data, which ordinary tests ignore. For E we shuffle, which is easier to pass.
3. **Five tests means five chances to be lucky.** We apply the Holm correction, which raises the bar.
4. **To pass:** corrected p-value below 0.05, and the expected direction. A and B must also point the same way in both halves of the history.
5. **Controls:** A and B are repeated on Nestle, Danone and Kerry, food companies that are not mainly whey buyers. E is repeated on ordinary dry whey, which GLP-1 users don't seek out.
6. **Sensitivity:** B is repeated with 3 and 12 months. These are for information and can't turn a fail into a pass.

## Already seen
We looked at the patterns behind **C** and **D** before writing this, so passing them is weaker evidence. **A** is partly seen, from yearly margins. B and E are new.
