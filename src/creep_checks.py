"""Extra checks on Protein Creep, chosen after seeing it and labelled so -> data/processed/creep_checks.csv"""
import numpy as np, pandas as pd, protein_creep as c
from common import PROC
D = c.D; K = c.quarterly(D); K = K[~K.usual]; y = lambda X: X.q.dt.year; rng = np.random.default_rng(7); O = []
def row(n, X, N=3000):
    a, b = X[y(X).between(2020,2022)], X[y(X).between(2025,2026)]; o = []
    for Z in (a,b):
        g = Z.assign(k=Z.brands.fillna("?").str.lower()).groupby("k").protein.agg(["sum","size"]).values.astype(float); i = rng.integers(0,len(g),(N,len(g))); s = g[i].sum(1); o.append(s[:,0]/s[:,1])
    lo, hi = np.quantile(o[1]/o[0],[.025,.975]); O.append((n,len(a),len(b),100*a.protein.mean(),100*b.protein.mean(),b.protein.mean()/a.protein.mean(),lo,hi))
apps = ["macrofactor","municorn-calorie-counter-app","foodvisor"]
row("The recipe", K); row("Without diet-tracking apps", K[~K.creator.isin(apps)]); W = D[~D.usual]; row("Every contributor", W)
for s in ("kiliweb","openfoodfacts-contributors","macrofactor"): row("Only "+s, W[W.creator==s])
row("Named brands only", K[K.brands.notna()])
O = pd.DataFrame(O, columns=["check","n_2020_22","n_2025_26","share_2020_22","share_2025_26","times","low","high"]).round(2); O.to_csv(PROC/"creep_checks.csv", index=False); print(O.to_string()); print(K[y(K)>=2020].groupby([y(K),"creator"]).size().unstack(0).fillna(0).astype(int).sort_values(2026,ascending=False).head(8).to_string())
# same contributors, before and after: is it the food that changed, or who is scanning?
S = []; W["per"] = np.select([y(W).between(2020,2022),y(W).between(2025,2026)],["a","b"],""); T = W[W.per!=""]; g = T.groupby(["creator","per"]).protein.agg(["sum","size"]).unstack().fillna(0)
for m in (50,100,300):
    k = g[(g["size"]["a"]>=m)&(g["size"]["b"]>=m)]; a,na,b,nb = k["sum"]["a"].values,k["size"]["a"].values,k["sum"]["b"].values,k["size"]["b"].values; mh = lambda i:(b[i]*na[i]/(na[i]+nb[i])).sum()/max((a[i]*nb[i]/(na[i]+nb[i])).sum(),1e-9); i = np.arange(len(k)); q = np.quantile([mh(rng.choice(i,len(i))) for _ in range(3000)],[.025,.975]); up = (b/nb>a/na).sum(); S.append((f"Same contributors, {m}+ foods in both periods",len(k),int(na.sum()),int(nb.sum()),100*a.sum()/na.sum(),100*b.sum()/nb.sum(),mh(i),*q,int(up)))
S = pd.DataFrame(S, columns=["check","contributors","n_early","n_late","share_early","share_late","times","low","high","contributors_up"]).round(2); S.to_csv(PROC/"creep_same_contributors.csv", index=False); print(S.to_string()); k = g[(g["size"]["a"]>=100)&(g["size"]["b"]>=100)]; print(pd.DataFrame({"n0":k["size"]["a"],"p0":100*k["sum"]["a"]/k["size"]["a"],"n1":k["size"]["b"],"p1":100*k["sum"]["b"]/k["size"]["b"]}).round(2).to_string())
