"""Glanbia whey exposure: half-year margins, the 2022-23 test, and a break-even. All inputs are from Glanbia's own filings."""
import pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import PROC, OUT
FX, PRICE = 1.0691, 18.43          # EUR/USD on 2026-12-24 and GL9.IR close on 2026-12-22, both Yahoo
FY23, PF, FY24, HY25, FY25, HY26 = ("2023-full-year-results.pdf", "pro-forma-financial-tables-FY23-FY22-HY23.pdf", "2024-full-year-results.pdf",
                                    "2025-half-year-results.pdf", "Glanbia-Full-Year-25-Results.pdf", "Glanbia-HY26-Results.pdf")
# Performance Nutrition, $m: period, start, months, revenue, EBITDA, source. H2 = full year minus H1.
rows = [("FY22","2022-01",12,1712.5,216.0,PF), ("H1 23","2023-01",6,888.9,120.2,PF), ("H2 23","2023-07",6,1795.6-888.9,282.3-120.2,PF+" (FY-H1)"),
        ("H1 24","2024-01",6,882.1,156.4,HY25), ("H2 24","2024-07",6,1806.7-882.1,305.4-156.4,FY25+"; "+HY25+" (FY-H1)"),
        ("H1 25","2025-01",6,850.0,108.2,HY25), ("H2 25","2025-07",6,1801.1-850.0,233.8-108.2,FY25+"; "+HY25+" (FY-H1)"), ("H1 26","2026-01",6,917.2,115.2,HY26)]
d = pd.DataFrame(rows, columns=["period","start","months","pn_revenue_usd_m","pn_ebitda_usd_m","source"])
d["pn_margin_pct"] = (d.pn_ebitda_usd_m/d.pn_revenue_usd_m*100)
d.round(1).to_csv(PROC/"glanbia_pn_margin.csv", index=False); print(d.iloc[:,[0,3,4,6]].round(1).to_string(index=False))
print("2022->2023 EBITDA change: PN %+.1f, Nutritional Solutions %+.1f, US Cheese %+.1f" % (282.3-216, 157.3-171.2, 53.8-49.6))
print("2024->2025 EBITDA change: PN %+.1f, Dairy Nutrition %+.1f" % (233.8-305.4, 149.5-147.2))
rev = 1801.1*(1+.165-.09)          # 2026 guide +16-17% like-for-like, disposals about -9% (YTD -9.5%)
dn = 177.5-155                     # 2026 guide midpoint less midpoint of the medium-term $150-160m range
print("PN 2026 revenue est %.0f; 1 margin point = $%.1fm; DN drop $%.1fm offset by %.1f points" % (rev, rev/100, dn, dn/(rev/100)))
eps = [134.93*1.22, 134.93*1.24]; sh = 237.6
print("EPS 2026 guide %.1f-%.1fc; P/E %.1f-%.1f; 1 margin point = %.1fc = %.1f%% of EPS" % (*eps, PRICE*FX*100/eps[1], PRICE*FX*100/eps[0], rev/100*.85/sh*100, rev/100*.85/sh*100/eps[0]*100))
plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,"axes.titleweight":"bold","axes.titlelocation":"left"})
p = pd.read_csv(PROC/"wpc34_monthly.csv", index_col=0, parse_dates=True).iloc[:,0]["2022":]
f,(x,y) = plt.subplots(2,1,figsize=(8,6),sharex=True)
x.plot(p,color="#8a8f98",lw=2); x.set_ylim(0); x.set_ylabel("WPC34, $ per lb"); x.set_title("Glanbia's brand margin rose after whey fell, and fell after whey rose")
s = pd.to_datetime(d.start); y.bar(s+pd.to_timedelta(d.months*15.2,"D"), d.pn_margin_pct, width=d.months*30.4-14, color="#2a6fbb")
for i,r in d.iterrows(): y.text(s[i]+pd.Timedelta(days=r.months*15.2), r.pn_margin_pct+.4, f"{r.pn_margin_pct:.1f}%\n{r.period}", ha="center", fontsize=8.5)
y.set_ylim(0,22); y.set_ylabel("Performance Nutrition\nEBITDA margin, %")
f.text(.01,.01,"Source: USDA (WPC34, a lower-protein grade used as a stand-in; no full WPC80 series exists); Glanbia results. H2 = full year minus H1.",fontsize=7.5,color="#555")
f.tight_layout(rect=(0,.04,1,1)); f.savefig(OUT/"glanbia_margin_vs_whey.png",dpi=150)
