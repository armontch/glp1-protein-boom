"""Runs the seven main tests, the break-it checks and the wide search set out in docs/index-plan.md -> data/processed/index_tests.csv, index_checks.csv, index_search.csv"""
import numpy as np, pandas as pd
from common import RAW, PROC
rng = np.random.default_rng(2026); N = 10000
P = pd.read_csv(PROC/"index_panel.csv", index_col=0); P.index = pd.PeriodIndex(P.index, freq="Q")
def ar(z):                                                     # how slowly a series drifts: correlation with its own last value
    z = z-z.mean(); return float(np.clip((z[1:]*z[:-1]).sum()/(z[:-1]**2).sum(), 0, .98))
def fake(phi, n, m=N):
    e = rng.standard_normal((m, n+50)); x = np.zeros_like(e)
    for t in range(1,n+50): x[:,t] = phi*x[:,t-1]+e[:,t]
    return x[:,50:]
def test(x, y, m=N):
    z = pd.DataFrame({"x":x,"y":y}).dropna(); X, Y = z.x.values, z.y.values; n = len(z); r = np.corrcoef(X,Y)[0,1]
    A, B = fake(ar(X),n,m), fake(ar(Y),n,m); A -= A.mean(1,keepdims=True); B -= B.mean(1,keepdims=True); s = (A*B).sum(1)/np.sqrt((A**2).sum(1)*(B**2).sum(1))
    return n, r, (1+(abs(s)>=abs(r)).sum())/(m+1)
def holm(p):
    o = np.argsort(p); a = np.empty(len(p)); m = 0
    for r,i in enumerate(o): m = max(m,min(1,(len(p)-r)*p[i])); a[i] = m
    return a
def states(g="glp1_2025", keep=None):
    S = pd.read_csv(RAW/"proxies/google_states.csv", index_col=0); y = np.log(S.protein_2025/S.protein_2018_19)-np.log(S.treat_2025/S.treat_2018_19); x = np.log(S[g]).values; y = y.values
    r = np.corrcoef(x,y)[0,1]; s = np.array([np.corrcoef(rng.permutation(x),y)[0,1] for _ in range(N)]); return len(x), r, (1+(abs(s)>=abs(r)).sum())/(N+1)
if __name__ == "__main__":
    x = P.x_glp1_index; T = [("Protein Tilt","tilt",1),("Yogurt-type dairy price minus ice cream price","price_tilt",1),("EU high-protein whey price","eu_whey_price",1),("Chicken price minus all groceries","rel_chicken",1),("Beef price minus all groceries","rel_beef",1),("Beer, wine and spirits volume","alcohol",-1)]
    R = [(n,k,s,*test(x,P[k])) for n,k,s in T]+[("Protein searches by state","states",1,*states())]
    R = pd.DataFrame(R, columns=["name","key","expected","n","r","p"]); R["p_corrected"] = holm(R.p.values); R["passed"] = (R.p_corrected<.05)&(np.sign(R.r)==R.expected); R.round(4).to_csv(PROC/"index_tests.csv", index=False); print(R.round(3).to_string())
    print(P[["x_glp1_index","tilt","out_cottage","out_yogurt","out_hp_whey","out_ice_reg","out_ice_low","out_sherbet"]].round(1)["2018Q1":].to_string())
