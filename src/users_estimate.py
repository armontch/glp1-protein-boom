"""GLP-1 Users: where in the range the count sits, built from parts (rules in docs/index-plan.md, 2026-12-28) -> data/processed/glp1_users.csv, glp1_users_parts.csv"""
import numpy as np, pandas as pd
from common import PROC
rng = np.random.default_rng(2030); N, ADULTS, HOUSE = 20000, 268, 1.0
I = pd.read_csv(PROC/"glp1_index.csv", index_col=0).glp1_index.dropna()["2019Q1":]; T = pd.Series(range(len(I)), index=I.index, dtype=float)-list(I.index).index("2025Q3")
z = lambda m: rng.standard_normal(N)*m/1.96                    # sampling error, from each survey's 95% margin
over, stay = rng.uniform(0,.36,N), rng.uniform(.67,1,N)        # share of weight-loss users who also have diabetes; share of past-year users still on it
wl24, wl26 = 3+z(1), 11+z(1.5)                                 # Gallup, percent of adults using for weight loss
db24 = 100*6.9*(1+z(1.9/26.5))/ADULTS                          # CDC: 6.9M adults with diabetes on an injectable
cdc = 9.8+z(.85); db25 = 47.4*.098*(1+z(4.6/47.4))             # CDC 2025, past year: everyone; and people with diabetes, as % of all adults (9.8% of adults have it, implied by CDC's own split)
P = {"2024Q2":[(db24+wl24*(1-over),0),(6+z(3),0)], "2025Q3":[(cdc*stay,0)], "2025Q4":[(12+z(3),0)], "2026Q1":[(12+z(3),0)], "2026Q2":[(wl26*(1-over)+db25*1.12*stay,0)]}
rows, y, w = [], [], []
for q,L in P.items():
    for v,_ in L: rows.append([I[q],T[q]*I[q]]); y.append(v+rng.standard_normal(N)*HOUSE); w.append(1/np.hypot(np.std(v),HOUSE))
A, Y, W = np.array(rows), np.array(y), np.array(w); B = np.linalg.pinv(A*W[:,None])@(Y*W[:,None]); ok = np.array([I["2025Q3"],0])@B<=cdc
U = []
for q in I["2024Q1":].index: e = (np.array([I[q],T[q]*I[q]])@B)[ok]*ADULTS/100; U.append((q,round(I[q],1),round(np.median(e)/ADULTS*100,1),*[round(v,1) for v in (np.median(e),*np.percentile(e,[2.5,97.5]))]))
U = pd.DataFrame(U, columns=["quarter","index","pct","users_m","low_m","high_m"]); U.to_csv(PROC/"glp1_users.csv", index=False)
m = lambda v: [round(x*ADULTS/100,1) for x in (np.median(v),*np.percentile(v,[2.5,97.5]))]
S = pd.DataFrame([("2024: diabetes users (CDC)",*m(db24)),("2024: weight-loss users (Gallup)",*m(wl24)),("2024: both, without double counting",*m(P["2024Q2"][0][0])),("Summer 2025: CDC past-year count (ceiling)",*m(cdc)),("Summer 2025: still on it",*m(P["2025Q3"][0][0])),("2026: both, without double counting",*m(P["2026Q2"][0][0]))], columns=["part","mid_m","low_m","high_m"]); S.to_csv(PROC/"glp1_users_parts.csv", index=False)
if __name__ == "__main__": print(U.to_string()); print(S.to_string()); print("draws kept",round(ok.mean(),3))
