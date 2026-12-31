"""First-pass tests for H1-H3 using simple growth rates and before/after comparisons."""
import numpy as np, pandas as pd
from common import PROC
R = lambda n: pd.read_csv(PROC/n, index_col=0, parse_dates=True)
w, a, m, p34 = R("whey_monthly.csv")/1000, R("alcohol_monthly.csv")/1e6, R("markets_monthly.csv"), R("wpc34_monthly.csv").iloc[:,0]
# --- H1: implied use = production minus stock build (includes exports), weighted to protein content (assumed mid-grade 80%, WPI 90%)
use = pd.DataFrame({"high_protein": .8*(w.wpc50_89_prod-w.wpc50_89_stocks.diff()) + .9*(w.wpi_prod-w.wpi_stocks.diff()),
                    "dry_whey_control": w.dry_whey_prod-w.dry_whey_stocks.diff()})
j = use[(use.index.month<=10)&(use.index.year>=2021)]; j = j.groupby(j.index.year).sum()
print("H1 implied use Jan-Oct (M lb) and % change\n", j.join((j.pct_change()*100).add_suffix("_yoy")).round(1))
# --- H2: did the decline get faster than its pre-GLP-1 trend? log-linear trends, split at 2023-01
print("\nH2 annualised trend, %/yr")
def tr(s):
    s = s.dropna()
    x = (s.index.year + s.index.month/12).values.astype(float); x = x - x[0]; seas = s.index.month
    X = np.column_stack([x]+[(seas==k).astype(float) for k in range(1,13)])
    return 100*(np.exp(np.linalg.lstsq(X, np.log(s.values), rcond=None)[0][0])-1)
for k in a:
    print(f"  {k:8} 2015-19 {tr(a[k]['2015':'2019']):6.1f} | 2021-22 {tr(a[k]['2021':'2022']):6.1f} | 2023-24 {tr(a[k]['2023':'2024']):6.1f} | 2025-26 {tr(a[k]['2025':'2026']):6.1f}")
# --- H3: stocks vs price, and grade divergence
q = pd.read_csv(PROC/"wpc80_quotes.csv"); q["mid"]=(q.low_usd_lb+q.high_usd_lb)/2; q = q.groupby(pd.to_datetime(q.date).dt.to_period("M").dt.to_timestamp())[["mid"]].mean()
t = pd.DataFrame({"wpc80_mid":q.mid,"wpc34":p34,"dry_whey_fut_c":m.dry_whey,"stocks_50_89":w.wpc50_89_stocks,"stocks_25_49":w.wpc25_49_stocks,"wpi_stocks":w.wpi_stocks}).loc["2025-10":]
print("\nH3\n", t.round(2))
b = pd.DataFrame({"stocks_yoy":np.log(w.wpc25_49_stocks).diff(12),"price_yoy":np.log(p34).diff(12)}).dropna()
print("WPC34: correlation of yoy stocks and yoy price", round(b.corr().iloc[0,1],2), "n", len(b))
for l in range(0,10,3): print("  stocks lead price by",l,"months:",round(b.stocks_yoy.shift(l).corr(b.price_yoy),2))
g = m.glanbia; print("\nGlanbia price, EUR:", g["2025-06":].round(2).to_dict())
r = np.log(m).diff().loc["2017":]; print("Monthly return correlation, Glanbia vs dry whey futures:", round(r.glanbia.corr(r.dry_whey),2), "n", r[["glanbia","dry_whey"]].dropna().shape[0])
