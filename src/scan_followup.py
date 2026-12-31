"""Checks on the one pair that passed the big scan, and the state scan -> data/processed/scan_followup.csv, scan_states.csv. The follow-up checks were chosen after seeing the pass, and say so."""
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from common import RAW, PROC
from big_scan import load, change
from index_tests import test
D, topic, src = load(); G = [c for c in D if src[c]=="Google"]; a, b = "search: high protein", "search: creatine"; O = []
def boot(x, y, N=4000, L=3, rng=np.random.default_rng(5)):  # range for r: redraw 3-month blocks
    n = len(x); i = (rng.integers(0,n-L+1,(N,n//L+1))[:,:,None]+np.arange(L)).reshape(N,-1)[:,:n]; X, Y = x[i], y[i]; X = X-X.mean(1,keepdims=True); Y = Y-Y.mean(1,keepdims=True)
    return np.quantile((X*Y).sum(1)/np.sqrt((X**2).sum(1)*(Y**2).sum(1)),[.025,.975])
def row(name, s, e, h=1, d=D):
    X = change(d,h,s,e)[[a,b]].dropna(); n,r,p = test(X[a],X[b]); lo,hi = boot(X[a].values,X[b].values); O.append((name,n,r,lo,hi,p))
row("Search stretch, 2017-2023","2017-02","2023-12"); row("Check stretch, 2024-2026","2024-01","2026-12")
row("2024 and 2025 only","2024-01","2025-12"); row("2026 only","2026-01","2026-12"); row("Before Covid, 2018-2019","2018-02","2020-01"); row("2021-2023","2021-01","2023-12"); row("All years without 2026","2017-02","2025-12"); row("Yearly growth, 2019-2025","2019-01","2025-12",12)
O = pd.DataFrame(O, columns=["check","n","r","low","high","p"]).round(4); O.to_csv(PROC/"scan_followup.csv", index=False); print(O.to_string())
for s,e in (("2017-02","2023-12"),("2024-01","2025-12"),("2024-01","2026-12")):
    c = change(D[G],1,s,e).corr(); print(s,e,"high protein:",c[a].drop(a).sort_values(ascending=False).round(2).head(8).to_dict(),"| creatine:",c[b].drop(b).sort_values(ascending=False).round(2).head(6).to_dict(),"| average pair",round(c.values[np.triu_indices(len(c),1)].mean(),2))
print(D.loc["2025-06":,[a,b,"search: vitamin c","search: umbrella","search: multivitamin","search: ozempic"]].T.to_string())
# --- states (this download was never completed: Google stopped answering)
if not (RAW/"proxies/google_states_2022_2025.csv").exists(): raise SystemExit("state part skipped: file missing")
f = RAW/"proxies"; ab = pd.read_csv(f/"google_states_2022_2025.csv", index_col=0); g = pd.read_csv(f/"google_states.csv", index_col=0); N = pd.read_csv(RAW/"census/state_retail_yy.csv", dtype=str)
cdc = pd.read_csv(PROC/"cdc_states.csv", index_col=0); med = pd.read_csv(PROC/"glp1_medicaid_states.csv"); print("state files:", list(ab), ab.index[:3].tolist(), g.index[:3].tolist())
names = pd.read_csv(RAW/"cdc/brfss_states.csv", dtype=str); print(sorted(set(N.stateabbr))[:5])
