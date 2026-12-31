"""Classic treats with no common healthy version (rules in docs/index-plan.md, 2026-12-28) -> data/raw/proxies/google_treats_monthly.csv, data/processed/treat_searches.csv"""
import pandas as pd
from common import RAW, PROC
f = RAW/"proxies/google_treats_monthly.csv"
T = pd.read_csv(f, index_col=0, parse_dates=True); C = pd.read_csv(PROC/"creep_search.csv", index_col=0, parse_dates=True); T["treats"] = T[["donuts","cupcakes","french fries","candy bars"]].sum(axis=1); T["protein foods"] = C.everyday
y = lambda a,b: T[(T.index.year>=a)&(T.index.year<=b)].mean(); O = pd.DataFrame({"early":y(2018,2021),"late":y(2023,2026),"late_no_2026":y(2023,2025)}); O["change"] = 100*(O.late/O.early-1); O["change_no_2026"] = 100*(O.late_no_2026/O.early-1); O.round(1).to_csv(PROC/"treat_searches.csv", index_label="word")
if __name__ == "__main__": print(O.round(1).to_string()); print(T[["treats","protein foods"]].groupby(T.index.year).mean().round(1).T.to_string())
