"""US and EU trade in high-protein whey (HS 350220: whey protein over 80%) and ordinary whey (HS 040410).
US: UN Comtrade public preview. EU: Eurostat Comext. Output: data/processed/trade_us_monthly.csv, trade_eu_monthly.csv
Usage: pull_trade.py us 2024 2025 | pull_trade.py eu | pull_trade.py build"""
import json, sys, time
import pandas as pd
from common import save, RAW, PROC
(RAW/"trade").mkdir(exist_ok=True)
C = "https://comtradeapi.un.org/public/v1/preview/C/M/HS"
E = "https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data/ds-045409"
def us(year):
    for m in range(1, 11 if year == 2026 else 13):          # the free preview allows one month per request
        d = save(C, f"trade/us_{year}{m:02d}.json", params={"reporterCode":842,"period":f"{year}{m:02d}","partnerCode":0,"cmdCode":"350220,040410","flowCode":"X,M"}, timeout=60, tries=3)
        print(year, m, bool(d), flush=True); time.sleep(1.5)
def eu():
    for flow, n in ((2,"x"),(1,"m")):
        for ind in ("QUANTITY_IN_100KG","VALUE_IN_EUROS"):
            d = save(E, f"trade/eu_350220_{n}_{ind}.json", params={"freq":"M","reporter":"EU27_2020","partner":"EXT_EU27_2020","product":"350220","flow":flow,"indicators":ind,"sinceTimePeriod":"2010-01"}, timeout=60)
            print(n, ind, d and d.stat().st_size, flush=True)
def build():
    r = []
    for f in (RAW/"trade").glob("us_*.json"): r += json.loads(f.read_text())["data"]
    d = pd.DataFrame(r); print(d.groupby(["cmdCode","flowCode"]).size().to_dict())
    d = d[(d.partner2Code==0)&(d.motCode==0)&(d.customsCode=="C00")] if "customsCode" in d else d
    d["month"] = d.period.astype(str).str[:4]+"-"+d.period.astype(str).str[4:]+"-01"
    d["kg"] = d.netWgt.where(d.netWgt>0, d.altQty)   # Jun 2025 weight sits in altQty
    # Caution: USDEC says US data for Mar 2024-May 2026 contain misclassified shipments; do not use US unit values as prices
    p = d.pivot_table(index="month", columns=["cmdCode","flowCode"], values=["kg","primaryValue"], aggfunc="first")
    out = pd.DataFrame({f"{n}_{k}": p[(v, c, fl)] for c,n0 in (("350220","hp_whey"),("040410","whey")) for fl,n1 in (("X","exp"),("M","imp")) for v,k in (("kg","kg"),("primaryValue","usd")) for n in (f"{n0}_{n1}",) if (v,c,fl) in p.columns})
    out["hp_whey_exp_usd_lb"] = out.hp_whey_exp_usd/out.hp_whey_exp_kg/2.20462; out["hp_whey_imp_usd_lb"] = out.hp_whey_imp_usd/out.hp_whey_imp_kg/2.20462
    out.round(3).to_csv(PROC/"trade_us_monthly.csv"); print(len(out), out.isna().sum().sum())
    s = {}
    for f in (RAW/"trade").glob("eu_*.json"):
        j = json.loads(f.read_text()); t = {v:k for k,v in j["dimension"]["time"]["category"]["index"].items()}
        s[f.stem[10:]] = pd.Series({t[int(k)]+"-01":v for k,v in j["value"].items()})
    if s:
        e = pd.DataFrame(s).sort_index(); e["exp_eur_t"] = e.x_VALUE_IN_EUROS/(e.x_QUANTITY_IN_100KG/10); e.round(1).to_csv(PROC/"trade_eu_monthly.csv", index_label="month"); print(e.exp_eur_t.iloc[::12].round(0).to_dict(), e.tail(3))
if __name__ == "__main__":
    a = sys.argv[1]
    if a == "us": [us(int(y)) for y in sys.argv[2:]]
    else: {"eu":eu,"build":build}[a]()
