"""The Coverage Cliff, tests I and J from docs/index-plan.md (2026-12-27) -> data/processed/cliff_tests.csv, cliff_checks.csv, cliff_states.csv, cliff_monthly.csv, cliff_rx.csv"""
import numpy as np, pandas as pd
from common import RAW, PROC
from index_tests import holm
CUT = ["CA","NH","PA","SC"]
def gap(s, cut=CUT, N=10000, seed=2029):        # four states minus the rest, against random picks of the same number of states
    s = s.dropna(); c = [x for x in cut if x in s.index]; k = s.index.isin(c); g = s[k].mean()-s[~k].mean()
    rng = np.random.default_rng(seed); v = s.values; n, m = len(v), k.sum(); I = rng.random((N,n)).argpartition(m,axis=1)[:,:m]
    a = v[I].sum(axis=1); d = a/m-(v.sum()-a)/(n-m)
    return dict(states=len(v), cut_states=int(m), cut_mean=s[k].mean(), other_mean=s[~k].mean(), gap=g, p=(1+(abs(d)>=abs(g)).sum())/(N+1), smallest_detectable=np.quantile(abs(d),.95))
C = pd.read_csv(RAW/"census/state_retail_yy.csv", dtype=str); M = [c for c in C if c.startswith("yy")]
def sales(naics):
    d = C[(C.naics==naics)&~C.stateabbr.isin(["USA","NC"])].set_index("stateabbr")[M].apply(pd.to_numeric, errors="coerce"); d.columns = [f"{c[2:6]}-{c[6:]}" for c in M]; return d
def change(naics, a=2025, b=2026):
    d = sales(naics); f = lambda y: d[[f"{y}-{m:02d}" for m in range(1,10)]].mean(axis=1, skipna=False); return f(b)-f(a)
if __name__ == "__main__":
    g = change("445"); T = [dict(name="Food store sales sped up in the four states?", key="groceries", **gap(g))]
    K = [dict(test="groceries", check="without "+s, **gap(g.drop(s), [x for x in CUT if x!=s])) for s in CUT]
    K += [dict(test="groceries", check=n, **gap(change(c))) for c,n in (("452","general merchandise (should not react)"),("444","building supplies (should not react)"))]
    K += [dict(test="groceries", check="one year earlier (nothing changed)", **gap(change("445",2024,2025)))]
    d = sales("445"); w = pd.DataFrame({"cut":d[d.index.isin(CUT)].mean(), "other":d[~d.index.isin(CUT)].mean()}); w[w.index>="2024-01"].round(2).to_csv(PROC/"cliff_monthly.csv", index_label="month")
    S = pd.DataFrame({"grocery_change":g})
    r = pd.read_csv(PROC/"glp1_medicaid_states.csv"); r = r[(r.year>=2025)&(r.state!="XX")]; r["q"] = r.year.astype(str)+"Q"+r.quarter.astype(str); r["group"] = np.where(r.state.isin(CUT),r.state,np.where(r.state=="NC","NC","other")); x = r.pivot_table(index="q",columns="group",values="total",aggfunc="sum"); x.to_csv(PROC/"cliff_rx.csv"); print(x)
    for period in ("search_online","search_brand"):
        f = RAW/"proxies/google_cliff_states.csv"
        if not f.exists(): break
        t = pd.read_csv(f, index_col=0); t = t[t.index!="NC"]; b,a = t[period+"_2025"], t[period+"_2026"]; ok = (a>0)&(b>0); s = np.log(a[ok]/b[ok]); S[period] = s
        res = gap(s)
        if period=="search_online":
            T.append(dict(name="Searches for buying online rose more in the four states?", key="online", **res)); K += [dict(test="online", check="without "+z, **gap(s.drop(z,errors="ignore"), [q for q in CUT if q!=z])) for z in CUT if z in s.index]
        else: K.append(dict(test="online", check="brand names (ozempic, wegovy, zepbound)", **res))
    if "search_online" in S:                    # added after the run: Wyoming (and Kansas) have an odd jump in early-2026 Google data, already flagged in the decision log
        K.append(dict(test="online", check="without Wyoming and Kansas (added afterwards)", **gap(S.search_online.drop(["WY","KS"]))))
    # how big could the grocery effect be? users lost = change in quarterly prescriptions / 3 monthly fills; Cornell: groceries down 5.3% per household while on the drug
    H = {"CA":13548091,"NH":555822,"PA":5274853,"SC":2117989}    # Census QuickFacts households, as quoted in a search result
    lost = (x.loc["2025Q4"]-x.loc["2026Q2"])/3; z = pd.DataFrame({"users_lost":lost[CUT],"households":pd.Series(H)}); z.loc["all four"] = z.sum(); z["share_pct"] = z.users_lost/z.households*100; z["expected_grocery_change_pct"] = z.share_pct*.053; z.round(4).to_csv(PROC/"cliff_size.csv", index_label="state"); print(z)
    T = pd.DataFrame(T); T["p_corrected"] = holm(T.p.values); T["passed"] = (T.p_corrected<.05)&(T.gap>0); T.round(4).to_csv(PROC/"cliff_tests.csv", index=False); K = pd.DataFrame(K); K.round(4).to_csv(PROC/"cliff_checks.csv", index=False); S.round(3).to_csv(PROC/"cliff_states.csv", index_label="state")
    print(T.round(3).to_string(), K.round(3).to_string(), sep="\n")
