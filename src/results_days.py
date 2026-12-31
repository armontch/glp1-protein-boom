"""How has Glanbia behaved around results days? Uses 10 years of Yahoo prices; every date is a company announcement date."""
import json, datetime
import pandas as pd
from common import save, RAW, PROC
d = save("https://query1.finance.yahoo.com/v8/finance/chart/GL9.IR?range=10y&interval=1d", "glanbia/yahoo_GL9_10y_2026-12-26.json")
r = json.loads(d.read_text())["chart"]["result"][0]; q = r["indicators"]["quote"][0]
p = pd.DataFrame({"c":q["close"],"v":q["volume"]}, index=pd.to_datetime(r["timestamp"],unit="s").normalize()).dropna()
# Dates: glanbia.com/investors/results-reports-and-presentations, year archive read 2026-12-26. Half-year 2020 is not listed there, so it is left out.
D = """2017-02-22 FY,2017-04-25 Q1,2017-08-10 HY,2017-10-31 Q3,2018-02-21 FY,2018-04-25 Q1,2018-08-09 HY,2018-11-01 Q3,2019-02-20 FY,2019-04-24 Q1,2019-07-31 HY,2019-10-31 Q3,
2020-02-26 FY,2020-04-22 Q1,2020-10-29 Q3,2021-02-24 FY,2021-05-06 Q1,2021-11-09 Q3,2022-03-03 FY,2022-05-05 Q1,2022-08-17 HY,2022-11-03 Q3,2023-03-01 FY,2023-05-04 Q1,2023-08-16 HY,2023-11-01 Q3,
2024-02-28 FY,2024-05-01 Q1,2024-08-14 HY,2024-11-06 Q3,2025-02-26 FY,2025-04-30 Q1,2025-08-13 HY,2025-11-05 Q3,2026-02-25 FY,2026-04-29 Q1,2026-08-06 HY,2026-11-04 Q3"""
rows = []
for x in D.replace("\n","").split(","):
    day, kind = x.split()
    if pd.Timestamp(day) not in p.index: print("no price that day, skipped:", day); continue
    i = p.index.get_loc(day)
    rows.append((day, kind, (p.c.iloc[i]/p.c.iloc[i-1]-1)*100, (p.c.iloc[i+60]/p.c.iloc[i]-1)*100 if i+60 < len(p) else None))
E = pd.DataFrame(rows, columns=["date","kind","day_move_pct","next_60_trading_days_pct"]).round(1); E.to_csv(PROC/"glanbia_results_days.csv", index=False)
b = (p.c.shift(-60)/p.c-1).dropna()*100
print(len(E), "results days; median size %.1f%%; moves over 5%%: %d" % (E.day_move_pct.abs().median(), (E.day_move_pct.abs()>5).sum()))
print("all days, next 60: mean %.1f median %.1f, share up %.0f%%" % (b.mean(), b.median(), (b>0).mean()*100))
for n,g in (("up over 5%",E[E.day_move_pct>5]),("down over 5%",E[E.day_move_pct<-5]),("smaller",E[E.day_move_pct.abs()<=5])):
    z = g.next_60_trading_days_pct.dropna(); print(n, len(g), "| next 60: n %d mean %.1f median %.1f up %d" % (len(z), z.mean(), z.median(), (z>0).sum()))
print(E.to_string(index=False))

