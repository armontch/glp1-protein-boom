"""Small checks from the December 28 review round (rules in docs/index-plan.md): online buying (test O), self-pay, cheese against whey, rates and prices -> data/processed/review_checks.csv"""
import numpy as np, pandas as pd
from math import sqrt, erfc
from common import PROC, ROOT
F = lambda k: pd.read_csv(ROOT/f"data/raw/fred/{k}.csv", index_col=0, parse_dates=True).iloc[:,0].astype(float)
def gap(p1,n1,p2,n2,deff=1.7):      # two-sided test of two shares; design effect shrinks the samples
    n1, n2 = n1/deff, n2/deff; p = (p1*n1+p2*n2)/(n1+n2); return erfc(abs(p2-p1)/sqrt(p*(1-p)*(1/n1+1/n2))/sqrt(2))
out = [["Test O: online share, 11% of 189 to 17% of 239 (KFF, May 2024 to Nov 2025), p", gap(.11,189,.17,239)],
       ["Not planned: all users paying in full, 17% of 189 to 35% of 254 (KFF, May 2024 to Mar 2026), p", gap(.17,189,.35,254)]]
c = pd.read_csv(PROC/"cheese_monthly.csv"); ch = c.groupby(c.month.str[:4]).total_cheese_1000lb.sum()
d = pd.read_csv(PROC/"dairy_monthly.csv", index_col=0, parse_dates=True); y = d.groupby(d.index.year).sum()
out += [["Cheese output 2022 to 2025, %", (ch["2025"]/ch["2022"]-1)*100], ["High-protein whey output 2022 to 2025, %", (y.hp_whey[2025]/y.hp_whey[2022]-1)*100]]
for n,k in (("All prices","CPIAUCSL"),("Groceries","CUSR0000SAF11"),("Hourly pay","AHETPI"),("Cocoa","PCOCOUSDM"),("Sugar","PSUGAUSAUSDM"),("Corn","PMAIZMTUSDM")):
    s = F(k).dropna(); out += [[f"{n}, {s.index[-1]:%b %Y} against 2022 average, %", (s.iloc[-1]/s["2022"].mean()-1)*100]]
    if k[0] in "CA": out += [[f"{n}, last 12 months, %", (s.iloc[-1]/s[s.index[-1]-pd.DateOffset(years=1)]-1)*100]]
g, r = F("CUSR0000SAF11"), F("FEDFUNDS")
for yr in ("2022","2024"): out += [[f"Groceries {yr} average against year before, %", (g[yr].mean()/g[str(int(yr)-1)].mean()-1)*100], [f"Fed rate {yr} average, %", r[yr].mean()]]
o = pd.DataFrame(out, columns=["check","value"]); o.to_csv(PROC/"review_checks.csv", index=False, float_format="%.3f"); print(o.round(3).to_string())
