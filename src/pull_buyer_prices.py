"""Daily prices for listed whey buyers not in the first universe (Yahoo chart API, free)."""
import pandas as pd
from common import get, PROC
d={}
for n,t in {"applied_nutrition":"APN.L","thg_myprotein":"THG.L","glanbia":"GL9.IR","bellring":"BRBR"}.items():
    r=get(f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?period1=1609459200&period2=1798156800&interval=1d")
    if not r: print("failed",t); continue
    j=r.json()["chart"]["result"][0]; q=j["indicators"].get("adjclose",[{}])[0].get("adjclose") or j["indicators"]["quote"][0]["close"]
    d[n]=pd.Series(q,index=pd.to_datetime(j["timestamp"],unit="s").normalize()).groupby(level=0).last(); print(n,j["meta"].get("currency"),len(q),d[n].dropna().index[-1].date())
pd.DataFrame(d).round(4).to_csv(PROC/"buyer_prices_daily.csv")
