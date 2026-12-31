"""Protein Creep, version 2: everyday protein food searches for every 100 protein powder searches (docs/index-plan.md) -> data/processed/creep_search.csv, creep_search_checks.csv, creep_search_foods.csv, three_metrics.csv, three_tests.csv, three_delays.csv"""
import itertools, numpy as np, pandas as pd
from common import RAW, PROC
from index_tests import test, holm
a = pd.read_csv(RAW/"proxies/google_protein_creep_monthly.csv", index_col=0, parse_dates=True); f = pd.read_csv(RAW/"proxies/google_protein_creep_foods.csv", index_col=0, parse_dates=True)
C = pd.DataFrame({"creep":100*a[["group_a","group_b","group_c"]].sum(axis=1)/a["protein powder"],"control":100*a["gluten free foods"]/a["protein powder"],"everyday":a[["group_a","group_b","group_c"]].sum(axis=1),"powder":a["protein powder"],"gluten_free":a["gluten free foods"]}); C.round(1).to_csv(PROC/"creep_search.csv", index_label="month")
E, L = list(range(2018,2022)), list(range(2023,2027))
def rise(s):
    v = s.groupby(s.index.year).mean()[E+L]; g = v[L].mean()-v[E].mean(); p = np.mean([abs(v[list(z)].mean()-v.drop(list(z)).mean())>=abs(g)-1e-9 for z in itertools.combinations(v.index,4)]); return v[E].mean(), v[L].mean(), v[L].mean()/v[E].mean(), p
K = pd.DataFrame([(n,*rise(s)) for n,s in (("Protein Creep",C.creep),("Protein Creep without 2026",None),("Control: gluten free foods",C.control),("Everyday foods against gluten free foods",100*C.everyday/C.gluten_free)) if s is not None], columns=["measure","avg_2018_21","avg_2023_26","times","p"]); K.round(4).to_csv(PROC/"creep_search_checks.csv", index=False)
F = pd.DataFrame([(k,*rise(100*f[k]/f["protein powder"])[:3]) for k in f if k!="protein powder"], columns=["food","early","late","times"]).sort_values("late",ascending=False); F.round(2).to_csv(PROC/"creep_search_foods.csv", index=False)
if __name__ == "__main__":
    print(K.round(3).to_string()); print(F.round(2).to_string()); print("foods up:",int((F.late>F.early).sum()),"of 12"); print(C.creep.groupby(C.index.year).mean().round(0).to_dict(), C.control.groupby(C.index.year).mean().round(0).to_dict())
    w = pd.read_csv(PROC/"whey_squeeze.csv", index_col=0, parse_dates=True)["squeeze"].dropna(); q = lambda s: s.groupby(s.index.to_period("Q")).mean(); G = pd.read_csv(PROC/"glp1_index.csv"); U = pd.read_csv(PROC/"glp1_users.csv"); g = lambda d,c: pd.Series(d[c].values, index=pd.PeriodIndex(d.quarter,freq="Q"))
    M = pd.DataFrame({"glp1_index":g(G,"glp1_index"),"creep":q(C.creep),"squeeze":q(w),"users_m":g(U,"users_m")}).sort_index()["2018":]; M.round(3).to_csv(PROC/"three_metrics.csv", index_label="quarter"); X = M.asfreq("Q").diff(4)
    T = [("L2","glp1_index","creep"),("M2","creep","squeeze"),("N","glp1_index","squeeze")]; R = pd.DataFrame([(k,a,b,*test(X[a],X[b])) for k,a,b in T], columns=["test","a","b","n","r","p"]); R["p_corrected"] = holm(R.p.values); R["passed"] = (R.p_corrected<.05)&(R.r>0); R["level_match"] = [M[[a,b]].dropna().corr().iloc[0,1] for _,a,b in T]; R.round(4).to_csv(PROC/"three_tests.csv", index=False)
    D = pd.DataFrame([(k,a,b,d,*test(X[a].shift(d),X[b],4000)) for k,a,b in T for d in range(5)], columns=["test","a","b","delay_quarters","n","r","p"]); D.round(4).to_csv(PROC/"three_delays.csv", index=False); print(M.round(1).to_string()); print(R.round(3).to_string()); print(D.round(3).to_string())
