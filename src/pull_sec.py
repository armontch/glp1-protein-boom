"""Quarterly revenue, gross profit and inventory for US-listed protein peers from the SEC's free company facts API."""
import json, sys
import pandas as pd
from common import save, PROC, RAW
(RAW/"sec").mkdir(exist_ok=True)
CIK = {"bellring":"0001772016","simply_good":"0001702744","calmaine":"0000016160","vital_farms":"0001579733"}
TAGS = {"revenue":["RevenueFromContractWithCustomerExcludingAssessedTax","RevenueFromContractWithCustomerIncludingAssessedTax","SalesRevenueNet","Revenues"],"gross_profit":["GrossProfit"],"cogs":["CostOfGoodsAndServicesSold","CostOfRevenue"],"net_income":["NetIncomeLoss","ProfitLoss"]}
out = []
for n, c in CIK.items():
    d = save(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{c}.json", f"sec/{n}.json", timeout=60)
    if d is None: print(n, "failed"); continue
    g = json.loads(d.read_text(encoding="utf8"))["facts"]["us-gaap"]
    for k, ts in TAGS.items():
        for t in ts:
            if t not in g: continue
            x = pd.DataFrame(g[t]["units"]["USD"]); x = x[x.start.notna()] if "start" in x else x
            x["days"] = (pd.to_datetime(x.end)-pd.to_datetime(x.start)).dt.days
            x = x.sort_values("filed").drop_duplicates(["start","end"], keep="last"); x["company"], x["item"] = n, k
            out.append(x[["company","item","start","end","days","val"]])
    if "InventoryNet" in g:
        x = pd.DataFrame(g["InventoryNet"]["units"]["USD"]).sort_values("filed").drop_duplicates("end", keep="last"); x["company"], x["item"], x["days"], x["start"] = n, "inventory", 0, ""
        out.append(x[["company","item","start","end","days","val"]])
d = pd.concat(out).drop_duplicates(["company","item","start","end"]); d.to_csv(PROC/"sec_peers.csv", index=False)
q = d[d.days.between(80,100)&(d.end>="2023")].pivot_table(index=["company","end"], columns="item", values="val", aggfunc="first")
q["gm_pct"] = (q.gross_profit/q.revenue*100).round(1); print((q[["revenue","gm_pct"]]).to_string())
y = d[d.days.between(350,380)&(d.end>="2019")].pivot_table(index=["company","end"], columns="item", values="val", aggfunc="first"); y["gm"] = (y.gross_profit/y.revenue*100).round(1); print(y[["revenue","gm"]].to_string())
