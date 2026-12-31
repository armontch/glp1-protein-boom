"""Are the ice cream and soda searches that match peptides really for healthy versions? Rules in docs/index-plan.md (2026-12-27) -> data/processed/healthy_treats.csv"""
import numpy as np, pandas as pd
from common import RAW, PROC
from index_tests import test, holm
w = pd.read_csv(RAW/"proxies/google_healthy_treats_weekly.csv", index_col=0, parse_dates=True); m = w.resample("MS").mean()["2022":"2025"]
G = pd.read_csv(PROC/"google_monthly.csv", index_col=0, parse_dates=True); g = lambda s: np.log(s).diff(12)["2023":"2025"]; x = g(G.peptides[G.peptides>0])
R = [(c,*test(x,g(m[c]))) for c in m]; R = pd.DataFrame(R, columns=["searches","n","r","p"]).set_index("searches")
h = [c for c in R.index if c.startswith("healthy")]; R.loc[h,"p_corrected"] = holm(R.p[h].values)
for c in h: o = c.replace("healthy","regular"); R.loc[c,"supported"] = bool(R.r[c]>0 and R.p_corrected[c]<.05 and R.r[c]>R.r[o]) if o in R.index else None
y = m.groupby(m.index.year).mean(); R["change_2022_to_2025_pct"] = (y.loc[2025]/y.loc[2022]-1)*100
R.round(4).to_csv(PROC/"healthy_treats.csv"); print(R.round(4).to_string())
