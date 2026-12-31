"""Second look at the backtests: rebuilds A, B and E a different way, and asks how big an effect each test could have found."""
import numpy as np, pandas as pd
from backtests import eurostat, yahoo, corr, onoff
from common import PROC
w = eurostat(); g, m = (yahoo(t,n).resample("MS").last() for n,t in (("glanbia","GL9.IR"),("stoxx600","^STOXX")))
ix = [d for d in g.index if d in m.index and d <= pd.Timestamp("2026-11-01")]; add = lambda d,k: d+pd.DateOffset(months=k); v = lambda s,d: s.get(d, np.nan)
A = np.array([(v(w,add(d,-2))/v(w,add(d,-5))-1, (v(g,add(d,3))/g[d]-1)-(v(m,add(d,3))/m[d]-1)) for d in ix if add(d,3) in ix]); A = A[~np.isnan(A).any(1)]
B = np.array([(v(w,add(d,-3))/v(w,add(d,-9))-1, (g[d]/v(g,add(d,-1)))-(m[d]/v(m,add(d,-1)))) for d in ix]); B = B[~np.isnan(B).any(1)]
print("A rebuilt", len(A), round(corr(*A.T),4), "| B rebuilt", len(B), round(onoff(*B.T),3))
o = pd.read_csv(PROC/"backtests.csv").set_index("test"); assert abs(corr(*A.T)-o.result.A)<2e-3 and abs(onoff(*B.T)-o.result.B)<2e-3 and len(B)==o.n.B; print("A and B match the main script")
out = {}
for n,st,z in (("A",corr,A),("B",onoff,B)):
    s = np.array([st(np.roll(z[:,0],k), z[:,1]) for k in range(12,len(z)-11)]); out[n] = np.quantile(abs(s),.95)
crit = lambda n: (lambda t: t/np.sqrt(n-2+t*t))({7:2.571,16:2.145}[n]); out["D"], out["E"] = crit(7), crit(16)
print("size needed for p<0.05 before correction:", {k:round(float(x),2) for k,x in out.items()})
pd.Series(out, name="needed").round(3).to_csv(PROC/"backtest_power.csv", index_label="test")
