"""Tests F, G and H from docs/index-plan.md (2026-12-27): our own measures -> data/processed/own_tests.csv, own_checks.csv, own_tilts.csv"""
import numpy as np, pandas as pd
from common import RAW, PROC
from index_tests import P, test, holm, fake, ar
rng = np.random.default_rng(2028); N = 10000; START = "2021-06-04"
PF, TF = ["out_cottage","out_yogurt","out_hp_whey"], ["out_ice_reg","out_ice_low","out_sherbet"]
PS, TS = ["search_protein_powder","search_high_protein","search_cottage_cheese","search_greek_yogurt"], ["search_ice_cream","search_cookies","search_candy","search_soda"]
DRUG, PK, TK = ["lilly","novo"], ["bellring","simply_good"], ["hershey","mondelez","pepsico"]
gap = lambda d, a, b: d[a].mean(axis=1, skipna=False)-d[b].mean(axis=1, skipna=False)
def above_zero(y):                                             # how often would a drifting series with no real tilt average this much?
    v = y.dropna().values; n = len(v); f = ar(v); f = min(.98, f+(1+3*f)/n); t = lambda a: a.mean(-1)/a.std(-1)
    return n, v.mean(), (1+(abs(t(fake(f,n,N)))>=abs(t(v))).sum())/(N+1)
def clean(y, M): A = np.column_stack([np.ones(len(M)), M]); return y-A@np.linalg.lstsq(A, y, rcond=None)[0]
R = np.log(pd.read_csv(PROC/"universe_daily.csv", index_col=0)[DRUG+PK+TK+["sp500","staples"]].dropna()).diff().dropna()*100
def stock(d, drug=DRUG, a=PK, b=TK, drop=0, full=False):       # market and staples moves removed from both sides
    M = d[["sp500","staples"]].values; x = clean(d[drug].mean(axis=1).values, M); y = clean((d[a].mean(axis=1)-(d[b].mean(axis=1) if b else 0)).values, M)
    if drop: k = np.argsort(-abs(x*y))[drop:]; x, y = x[np.sort(k)], y[np.sort(k)]
    if full: return x, y
    r = np.corrcoef(x,y)[0,1]; n = len(x)//5*5; X, Y = x[:n]-x[:n].mean(), y[:n]-y[:n].mean(); B = X.reshape(-1,5); s = np.array([B[rng.permutation(len(B))].ravel()@Y for _ in range(N)])/np.sqrt((X@X)*(Y@Y))
    return len(x), r, (1+(abs(s)>=abs(r)).sum())/(N+1)
if __name__ == "__main__":
    S = gap(P, PS, TS); after = R[R.index>=START]; before = R[R.index<START]
    T = pd.DataFrame([("Is the Protein Tilt really above zero?","tilt",*above_zero(P.tilt)),("Protein Tilt against the Search Tilt","search",*test(P.tilt,S)),("GLP-1 makers against the Stock Tilt","stock",*stock(after))], columns=["name","key","n","value","p"])
    T["p_corrected"] = holm(T.p.values); T["passed"] = (T.p_corrected<.05)&(T.value>0); T.round(4).to_csv(PROC/"own_tests.csv", index=False); print(T.round(4).to_string())
    C = [("tilt","without "+k[4:],*above_zero(gap(P,[a for a in PF if a!=k],[b for b in TF if b!=k]))) for k in PF+TF]
    C += [("tilt","2016 to 2021 only",*above_zero(P.tilt[:"2021Q4"])),("tilt","butter and sour cream instead of protein foods",*above_zero(gap(P,["out_butter","out_sour_cream"],TF))),("tilt","protein foods against butter and sour cream",*above_zero(gap(P,PF,["out_butter","out_sour_cream"])))]
    C += [("search","without "+k[7:],*test(P.tilt,gap(P,[a for a in PS if a!=k],[b for b in TS if b!=k]))) for k in PS+TS]
    g = pd.read_csv(RAW/"proxies/google_monthly.csv", index_col=0, parse_dates=True).umbrella; g = g[g.index<"2026-10-01"]; u = np.log(g.groupby(g.index.to_period("Q")).mean()).diff(4)*100
    C += [("search","umbrella instead of protein words",*test(P.tilt,u-P[TS].mean(axis=1,skipna=False)))]
    C += [("stock","before Wegovy (to June 2021)",*stock(before)),("stock","Lilly only",*stock(after,["lilly"])),("stock","Novo only",*stock(after,["novo"])),("stock","without the 10 biggest days",*stock(after,drop=10)),("stock","first half",*stock(after[:len(after)//2])),("stock","second half",*stock(after[len(after)//2:]))]
    C += [("stock","without "+k,*stock(after,a=[a for a in PK if a!=k],b=[b for b in TK if b!=k])) for k in PK+TK]+[("stock","treat stocks alone",*stock(after,a=TK,b=[])),("stock","protein stocks alone",*stock(after,a=PK,b=[]))]
    C = pd.DataFrame(C, columns=["test","check","n","value","p"]); C.round(4).to_csv(PROC/"own_checks.csv", index=False); print(C.round(4).to_string())
    pd.DataFrame({"tilt":P.tilt,"search_tilt":S}).round(2).to_csv(PROC/"own_tilts.csv", index_label="quarter"); print(R.index[0], len(before), after.index[-1])
    print("share of quarters above zero", (P.tilt.dropna()>0).mean(), "drift", ar(P.tilt.dropna().values))
