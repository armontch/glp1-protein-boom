"""Was removing multivitamins too strict? The tests set out in docs/index-plan.md (2026-12-27) -> data/processed/peptide_fair_test.csv, peptide_links.csv, supplement_groups_monthly.csv"""
import numpy as np, pandas as pd
from common import RAW, PROC
from index_tests import test
STACK, OTHER = ["creatine","magnesium","electrolytes","b12"], ["prenatal vitamins","kids vitamins","melatonin","fiber supplement"]
w = pd.read_csv(RAW/"proxies/google_supplement_groups_weekly.csv", index_col=0, parse_dates=True); m = w.resample("MS").mean()["2022":"2026-11"]; m.round(2).to_csv(PROC/"supplement_groups_monthly.csv")
G = pd.read_csv(PROC/"google_monthly.csv", index_col=0, parse_dates=True)
for k in ("peptides","whey protein","multivitamin"): m[k] = G[k]
T = pd.DataFrame({"april_2026_jump":m.loc["2026-04-01"]/m["2025-01":"2025-11"].mean(), "autumn_on_year":m["2026-09":"2026-11"].mean()/m["2025-09":"2025-11"].mean()})
T["group"] = ["stack" if k in STACK else "other" if k in OTHER else "" for k in T.index]; T.round(3).to_csv(PROC/"peptide_fair_test.csv", index_label="term"); print(T.round(2)); print(T[T.group!=""].groupby("group")[["april_2026_jump","autumn_on_year"]].agg(["mean","median"]).round(2))
g = np.log(G.replace(0,np.nan)).diff(12)["2023-01":"2025-12"]; O = []
for k in ("whey protein","multivitamin","vitamin c","creatine","protein powder","protein shake","high protein","cottage cheese","greek yogurt","umbrella","cookies","soda","candy","ice cream"):
    n,r,p = test(g["peptides"],g[k]); O.append(("US by month, 2023-25",k,n,r,p))
f = RAW/"proxies/google_states_2022_2025.csv"
if f.exists():
    S = pd.read_csv(f, index_col=0).replace(0,np.nan).dropna(); rng = np.random.default_rng(2027); x, y = np.log(S.peptides_2025/S.peptides_2022).values, np.log(S.whey_2025/S.whey_2022).values
    r = np.corrcoef(x,y)[0,1]; s = [abs(np.corrcoef(rng.permutation(x),y)[0,1])>=abs(r) for _ in range(10000)]; O.append(("States, 2022 to 2025","whey protein",len(S),r,(1+sum(s))/10001))
O = pd.DataFrame(O, columns=["where","term","n","r","p"]).round(4); O.to_csv(PROC/"peptide_links.csv", index=False); print(O.to_string())
