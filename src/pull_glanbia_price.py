"""Daily Glanbia share price (Dublin, euro) from Yahoo -> data/processed/glanbia_daily.csv"""
import datetime, json
import pandas as pd
from common import save, RAW, PROC
day = datetime.date.today().isoformat()
d = save("https://query1.finance.yahoo.com/v8/finance/chart/GL9.IR?range=5y&interval=1d", f"glanbia/yahoo_GL9_{day}.json")
r = json.loads(d.read_text())["chart"]["result"][0]
s = pd.Series(r["indicators"]["quote"][0]["close"], index=pd.to_datetime(r["timestamp"], unit="s").strftime("%Y-%m-%d"), name="close_eur").dropna()
s.round(2).to_csv(PROC/"glanbia_daily.csv", index_label="date")
print(r["meta"]["currency"], s["2026-09-14":"2026-09-22"].round(2).to_dict()); print(s["2026-10-28":].round(2).to_dict())
print("high", s["2026":].idxmax(), s["2026":].max(), "low", s["2026-09":].idxmin(), s["2026-09":].min())
print("Feb25", s["2025-02-24":"2025-02-28"].round(2).to_dict())
