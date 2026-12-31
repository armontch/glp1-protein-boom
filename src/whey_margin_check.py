"""Do cheaper whey years go with better Glanbia brand margins? 2015-2025, yearly changes. Correlation only; other things moved margins too."""
import numpy as np, pandas as pd
from common import PROC
m = pd.read_csv(PROC/"dd_glanbia_margin_long.csv").set_index("year").ebita_margin_pct
dm = m.diff().dropna(); dm[2024], dm[2025] = 16.9-15.7, 13.0-16.9          # EBITDA margins after 2023, EBITA before
eu = pd.read_csv(PROC/"trade_eu_monthly.csv", index_col=0, parse_dates=True).exp_eur_t
same = eu.groupby(eu.index.year).mean()
lag = pd.Series({y: eu[f"{y-1}-07":f"{y}-06"].mean() for y in range(2014, 2026)})  # July to June, so whey leads profit by six months
for n, p in (("same year", same), ("whey six months earlier", lag)):
    d = p.pct_change().reindex(dm.index); print(f"{n}: correlation {dm.corr(d):.2f}, expected direction in {(np.sign(dm)!=np.sign(d)).sum()} of {len(dm)} years")
