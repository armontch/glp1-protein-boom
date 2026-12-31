"""Tests P, Q, R, S and the self-pay checks from the December 29 audit (rules in docs/index-plan.md) -> data/processed/audit_tests.csv, selfpay_size.csv"""
import numpy as np, pandas as pd, xlrd, itertools
from math import sqrt, erfc
from common import RAW, PROC
from index_tests import test, holm
import scan_names
rng = np.random.default_rng(2036); O = []; X = []
S = pd.read_csv(PROC/"scan_states_data.csv", index_col=0)
# P: age and income
a = pd.read_csv(RAW/"census/sc-est2024-agesex-civ.csv"); a = a[(a.SEX==0)&(a.AGE<999)&(a.STATE>0)]; pop = lambda lo,hi: a[a.AGE.between(lo,hi)].groupby("NAME").POPEST2024_CIV.sum()
young = pop(18,34)/pop(18,120); young.index = [scan_names.N[n] for n in young.index]; S["young"] = young
b = xlrd.open_workbook(RAW/"census/saipe_2024.xls").sheet_by_index(0); h = next(i for i in range(8) if "Postal Code" in b.row_values(i)); H = b.row_values(h); ic = next(i for i,c in enumerate(H) if str(c).startswith("Median Household Income"))
S["income"] = np.log(pd.Series({r[H.index("Postal Code")]:float(r[ic]) for r in (b.row_values(i) for i in range(h+1,b.nrows)) if str(r[1]).strip() in ("000","0","0.0")}))
def partial(cols, N=20000):
    z = S[["Whey searches 2024","Obesity 2025",*cols]].dropna(); C = np.column_stack([np.ones(len(z)),*[z[c] for c in cols]]); e = lambda v: v-C@np.linalg.lstsq(C,v,rcond=None)[0]
    x, y = e(z.iloc[:,0].values), e(z.iloc[:,1].values); r = np.corrcoef(x,y)[0,1]; d = np.sqrt((x@x)*(y@y)); s = x[rng.random((N,len(x))).argsort(1)]@y/d; return len(z), r, (1+(abs(s)>=abs(r)).sum())/(N+1)
O.append(("P","Whey searches and obesity by state, allowing for income and age",*partial(["income","young"])))
for c in ([],["income"],["young"]): X.append(("P with "+(" and ".join(c) or "no control"),*partial(c)))
# Q: coverage cutoff and whey searches
g = pd.read_csv(RAW/"proxies/google_states_2026.csv", index_col=0).replace(0,np.nan); g.index = [scan_names.N[x] for x in g.index]
CUT = ["CA","NH","PA","SC"]
def did(a,b):
    d = (np.log(g[b])-np.log(g[a])).dropna().drop("NC",errors="ignore"); c = [k for k in CUT if k in d.index]; v = d.values; n = len(v); t = d[c].mean()-d.drop(c).mean(); tot = v.sum(); m = len(c)
    s = np.array([v[list(i)].sum() for i in itertools.combinations(range(n),m)]); sim = s/m-(tot-s)/(n-m); return n, t, (abs(sim)>=abs(t)-1e-12).mean(), np.quantile(abs(sim),.95), c
n,t,p,det,c = did("whey_2024","whey_2026"); O.append(("Q","Coverage cutoff and whey searches, gap in log change",n,t,p)); X.append((f"Q smallest gap we could detect; cutoff states used {c}",n,det,np.nan)); n,t,p,det,c = did("multi_2024","multi_2026"); X.append(("Q same check on multivitamins (should be zero)",n,t,p))
# R: peptides and whey before 2023
G = pd.read_csv(PROC/"google_monthly.csv", index_col=0, parse_dates=True); L = np.log(G.replace(0,np.nan)).diff(12)
O.append(("R","Peptide and whey searches, yearly growth by month, 2019 to 2022",*test(L["peptides"]["2019":"2022"],L["whey protein"]["2019":"2022"])))
for k in ("umbrella","ice cream","multivitamin","cookies"): X.append((f"R comparison: peptides and {k}, 2019 to 2022",*test(L["peptides"]["2019":"2022"],L[k]["2019":"2022"])))
# S: treats against the GLP-1 Index
T = pd.read_csv(RAW/"proxies/google_treats_monthly.csv", index_col=0, parse_dates=True); tr = T[["donuts","cupcakes","french fries","candy bars"]].sum(axis=1); q = tr.groupby(tr.index.to_period("Q")).mean(); q.index = q.index.astype(str); I = pd.read_csv(PROC/"glp1_index.csv", index_col=0).glp1_index
W = pd.DataFrame({"g":np.log(I).diff(4),"t":np.log(q).diff(4)}).dropna()["2020Q1":"2025Q4"]; O.append(("S","GLP-1 Index and classic treat searches, yearly growth by quarter",*test(W.g,W.t)))
O = pd.DataFrame(O, columns=["test","what","n","r","p"]); O["p_corrected"] = holm(O.p.values); O["p_all_36"] = np.minimum(1,O.p*36); O["passed"] = O.p_corrected<.05
X = pd.DataFrame(X, columns=["what","n","r","p"]); O.round(4).to_csv(PROC/"audit_tests.csv", index=False); X.round(4).to_csv(PROC/"audit_checks.csv", index=False)
# self-pay
def gap(p1,n1,p2,n2,k=1.7): n1,n2=n1/k,n2/k; m=(p1*n1+p2*n2)/(n1+n2); return erfc(abs(p2-p1)/sqrt(m*(1-m)*(1/n1+1/n2))/sqrt(2))
Z = [("KFF: insured users only, 19% of 171 to 27% of 227, chance of luck",gap(.19,171,.27,227)),("KFF: least favorable, 26% of 189 to 35% of 254, chance of luck",gap(.26,189,.35,254)),("KFF: most favorable, 17% of 189 to 35% of 254, chance of luck",gap(.17,189,.35,254))]
dkk = 5394/810                                                                  # kroner per dollar, from Novo's Q3 pill sales as reported in both
zep = np.array([.40,.45])*5.3e3; wi = 4.1*.35*np.array([199,349]); pill = 4178/dkk; fo = 184
lo, hi = (zep[0]+wi[0])*4/1e3, (zep[1]+wi[1]+pill+fo)*4/1e3
fills = 5.3e3*.425/424+4.1*.35+3.6; price = (5.3e3*.425+4.1*.35*349+pill)/fills  # $424 = middle of Zepbound's $399 and $449 doses
Z += [("Companies: self-pay sales a year, low, $B",lo),("Companies: self-pay sales a year, high (all pills counted), $B",hi),("Companies: average price per monthly fill, $",price),("Companies: self-pay fills a month, millions",fills/3)]
for nme,u in (("BCG 16M",16),("Ours 35M",35)):
    for s in (.09,.18): Z.append((f"Added by {s:.0%} more paying in full, {nme}, $B a year at $325",u*s*325*12/1e3))
    Z.append((f"All self-pay at 35%, {nme}, $B a year at $325",u*.35*325*12/1e3))
Z = pd.DataFrame(Z, columns=["what","value"]); Z.round(3).to_csv(PROC/"selfpay_size.csv", index=False)
if __name__ == "__main__": print(O.round(4).to_string()); print(X.round(4).to_string()); print(Z.round(3).to_string())
