"""The wide search from docs/index-plan.md: every GLP-1 and peptide measure against every outcome, 0 to 4 quarters later. False-discovery rate 10%. Survivors are leads, not findings."""
import numpy as np, pandas as pd
from scipy import stats
from common import PROC
from index_tests import P, ar, test
def quick(x, y):                                               # t-test with fewer effective data points when both series drift (Bartlett)
    z = pd.DataFrame({"x":x,"y":y}).dropna(); n = len(z)
    if n<14 or z.x.std()==0 or z.y.std()==0: return None
    r = np.corrcoef(z.x,z.y)[0,1]; a = ar(z.x.values)*ar(z.y.values); m = max(4,min(n,n*(1-a)/(1+a))); return n, r, m, 2*stats.t.sf(abs(r)*np.sqrt((m-2)/(1-r*r)), m-2)
if __name__ == "__main__":
    X = ["glp1_index","medicaid","google","england","peptides","retatrutide"]; Y = [c for c in P if not c.startswith("x_")]; R = []
    for a in X:
        for b in Y:
            for k in range(5):
                q = quick(P["x_"+a].shift(k), P[b])
                if q: R.append((a,b,k,*q))
    R = pd.DataFrame(R, columns=["measure","outcome","delay_quarters","n","r","effective_n","p"]).sort_values("p").reset_index(drop=True)
    m = len(R); R["q"] = (R.p*m/(R.index+1))[::-1].cummin()[::-1]; R["lead"] = R.q<.10; print(m, "pairs;", int((R.p<.05).sum()), "under 5% (luck alone would give about", round(m*.05), ");", int(R.lead.sum()), "leads at 10% false-discovery rate")
    R.round(5).to_csv(PROC/"index_search.csv", index=False); print(R.head(28).round(4).to_string())
    b = R[~R.outcome.str.startswith("search_")].drop_duplicates(["measure","outcome"]).head(14); print(b.round(4).to_string())
    for r in R.drop_duplicates("outcome").head(6).itertuples(): print(r.measure, r.outcome, r.delay_quarters, "simulated p", round(test(P["x_"+r.measure].shift(r.delay_quarters),P[r.outcome],20000)[2],5))
