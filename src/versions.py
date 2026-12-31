"""Is a link between our three measures hiding in how we built them? Every reasonable version, every delay (rules in docs/index-plan.md, 2026-12-28) -> data/processed/versions.csv"""
import sys, itertools, numpy as np, pandas as pd
from common import RAW, PROC
from index_tests import test
q = lambda s: s.groupby(s.index.to_period("Q")).mean(); R = lambda f: pd.read_csv(PROC/f, index_col=0, parse_dates=True)
G = pd.read_csv(PROC/"glp1_index.csv"); G.index = pd.PeriodIndex(G.quarter, freq="Q"); C = R("creep_search.csv"); T = pd.read_csv(RAW/"proxies/google_treats_monthly.csv", index_col=0, parse_dates=True); W = R("whey_squeeze.csv")
tr = T[["donuts","cupcakes","french fries","candy bars"]].sum(axis=1); L = lambda s: np.log(s).diff(4)*100; D = lambda s: s.asfreq("Q").diff(4)
if __name__ == "__main__":
    print(G.columns.tolist())
    med, sea = [c for c in G if "medicaid" in c.lower() and "index" not in c.lower()], [c for c in G if "search" in c.lower() or "google" in c.lower()]; print(med, sea)
    P = pd.read_csv(PROC/"own_tilts.csv", index_col=0); P.index = pd.PeriodIndex(P.index, freq="Q")
    g = {"index":D(G.glp1_index),"Medicaid only":D(G[med[0]]),"searches only":D(G[sea[0]])}
    p = {"Protein Creep":D(q(C.creep)),"everyday foods against treats":L(q(C.everyday/tr)),"everyday foods alone":L(q(C.everyday)),"Protein Tilt":P.tilt}
    w = {"score":D(q(W["squeeze"].dropna())),"price premium":D(q(W.z_premium.dropna())),"thin stocks":D(q(W.z_thin_stocks.dropna())),"full plants":D(q(W.z_full_plants.dropna()))}
    O = [(k,a,b,d,*test(A[a].shift(d),B[b],2000)) for k,A,B in (("GLP-1 and protein",g,p),("protein and whey",p,w),("GLP-1 and whey",g,w)) for a,b,d in itertools.product(A,B,range(5))]
    O = pd.DataFrame(O, columns=["pair","a","b","delay","n","r","p"]); O.round(4).to_csv(PROC/"versions.csv", index=False)
    print(O.groupby("pair").agg(versions=("p","size"),under5=("p",lambda s:(s<.05).sum()),under10=("p",lambda s:(s<.1).sum()),median_r=("r","median"),share_positive=("r",lambda s:(s>0).mean())).round(2).to_string()); print(O.sort_values("p").head(16).round(3).to_string())
