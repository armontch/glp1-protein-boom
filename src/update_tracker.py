"""Refreshes the live numbers. Each source can fail on its own: the old value stays and is marked. Writes data/tracker/latest.json and history.csv"""
import datetime, functools, io, json, re, sys
from concurrent.futures import ThreadPoolExecutor
import pandas as pd, requests
from build_indexes import groups, parse_foods, tilt3
from build_tables import parse_dairy
from common import ROOT, PROC, UA, get
T = ROOT/"data/tracker"; TODAY = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
def need(r, what):
    if r is None: raise RuntimeError(f"{what} did not answer")
    return r
def price(ticker, scale=1):
    r = need(get(f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?range=1mo&interval=1d", tries=2, timeout=20), "Yahoo").json()["chart"]["result"][0]
    s = [(d,c) for d,c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]) if c]
    return s[-1][1]*scale, datetime.datetime.fromtimestamp(s[-1][0], datetime.timezone.utc).date().isoformat()
def eu_whey():
    v = {}
    for ind in ("QUANTITY_IN_100KG","VALUE_IN_EUROS"):
        j = need(get("https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data/ds-045409", tries=2, timeout=40, params={"freq":"M","reporter":"EU27_2020","partner":"EXT_EU27_2020","product":"350220","flow":2,"indicators":ind,"sinceTimePeriod":f"{int(TODAY[:4])-1}-01"}), "Eurostat").json()
        t = {i:m for m,i in j["dimension"]["time"]["category"]["index"].items()}; v[ind] = {t[int(k)]:x for k,x in j["value"].items()}
    m = max(set(v["VALUE_IN_EUROS"]) & set(v["QUANTITY_IN_100KG"])); return v["VALUE_IN_EUROS"][m]/(v["QUANTITY_IN_100KG"][m]/10), m
@functools.cache
def usda_report():
    base = "https://esmis.nal.usda.gov"; L = set(re.findall(r'/[^"\s>]*/dary\d{4}\.txt', need(get(base+"/publication/dairy-products?page=0", tries=2), "USDA").text))
    return need(get(base+max(L, key=lambda s:(s[-6:-4],s[-8:-6])), tries=2), "USDA report").text
def us_whey():
    r = parse_dairy(usda_report()); m = max(d for d,_ in r); y = m-pd.DateOffset(years=1)
    f = lambda d: r[(d,"wpc50_89_prod")]+r[(d,"wpi_prod")]; return (f(m)/f(y)-1)*100, f"{m:%Y-%m}"
def tilt():
    """Adds the newest USDA months to dairy_monthly.csv, then works out the Protein Tilt"""
    p = PROC/"dairy_monthly.csv"; d = pd.read_csv(p, index_col=0, parse_dates=True); new = pd.Series(parse_foods(usda_report())).unstack()
    if new.shape[1]<11 or new.isna().any().any(): raise RuntimeError("USDA report layout changed; check by hand")
    d = groups(new.combine_first(d[new.columns])).sort_index(); t = tilt3(d).dropna()
    if not -40 <= t.iloc[-1] <= 60: raise RuntimeError(f"tilt of {t.iloc[-1]:.1f} is outside the believable range")
    d.to_csv(p, index_label="month"); return t.iloc[-1], f"{t.index[-1]:%Y-%m}"
def dry_whey():
    """Friday closing price of ordinary dry whey, $ per lb, from USDA's weekly Dairy Market News"""
    import pdfplumber
    t = pd.Timestamp(TODAY); fri = t-pd.Timedelta(days=(t.weekday()-4)%7)
    for k in range(5):
        d = fri-pd.Timedelta(weeks=k); r = get(f"https://s3.amazonaws.com/barchart-news-store-prod/external_links/USDA/{d:%Y%m%d}-dywweeklyreport.pdf", tries=1, timeout=40)
        if r is None: continue
        with pdfplumber.open(io.BytesIO(r.content)) as p: x = re.search(r"DRY WHEY:[^$]{0,60}closed at \$\s?(\d?\.\d{3,4})", p.pages[0].extract_text() or "")
        if x: return float(x[1]), f"{d:%Y-%m-%d}"
    raise RuntimeError("no recent weekly report could be read")
@functools.cache
def bls():
    r = requests.post("https://api.bls.gov/publicAPI/v2/timeseries/data/", headers=UA, timeout=40, json={"seriesid":["CUUR0000"+x for x in ("SEFF","SEFC","SAF11")],"startyear":str(int(TODAY[:4])-2),"endyear":TODAY[:4]}).json()
    if r["status"]!="REQUEST_SUCCEEDED": raise RuntimeError("BLS: "+str(r.get("message"))[:100])
    return {s["seriesID"][8:]:{f"{x['year']}-{x['period'][1:]}":float(x["value"]) for x in s["data"] if x["value"] not in ("-","") and x["period"]!="M13"} for s in r["Results"]["series"]}
def shop(code):
    v = bls()[code]; m = max(v); y = f"{int(m[:4])-1}{m[4:]}"
    return (v[m]/v[y]-1)*100, m
TTB = {"beer":("2025-05/Beer_National_Report_Monthly_csv.csv","2-Removals","2-Taxable*"), "wine":("2024-08/Wine_monthly_data_csv.csv","2-Withdrawals","2-Taxable Withdrawals")}
def drink(k):
    """US volume, latest three months against the same three a year earlier"""
    f,g,d = TTB[k]; x = pd.read_csv(io.BytesIO(need(get("https://www.ttb.gov/system/files/"+f, tries=2), "TTB").content), encoding="utf-8-sig", dtype=str)
    x = x[(x.Statistical_Group==g)&(x.Statistical_Category=="0-Category Total")&(x.Statistical_Detail==d)]
    s = pd.Series(pd.to_numeric(x.Value, errors="coerce").values, index=pd.to_datetime(dict(year=x.Year.astype(int), month=x.CY_Month_Number.astype(int), day=1))).sort_index()
    s = s[:s[s>0].index[-1]]; a, b = s.iloc[-3:], s.iloc[-15:-12]
    if len(a)<3 or a.isna().any() or b.isna().any(): raise RuntimeError("a month is missing")
    return (a.sum()/b.sum()-1)*100, f"{s.index[-1]:%Y-%m}"
def medicaid():
    """GLP-1 prescriptions paid by Medicaid in the latest quarter, millions, without the four states that ended coverage"""
    from pull_medicaid_states import DRUGS, datasets, pull
    ids = datasets(); ys = sorted(ids)[-2:]
    with ThreadPoolExecutor(6) as ex: d = pd.DataFrame([r for o in ex.map(pull, [((y,ids[y]),g) for y in ys for g in DRUGS]) for r in o])
    d["rx"] = pd.to_numeric(d.number_of_prescriptions, errors="coerce"); s = d[~d.state.isin(["XX","CA","PA","SC","NH"])].groupby(["year","quarter"]).rx.sum(); (y,q) = max(s.index, key=lambda k:(int(k[0]),int(k[1])))
    return s[(y,q)]/1e6, f"{y}-{int(q)*3:02d}"
# name: (function, lowest and highest believable value, biggest believable change since last time in %, None = not checked, days before it counts as old)
S = {"glanbia_eur":(lambda: price("GL9.IR"),3,80,35,7), "thg_gbp":(lambda: price("THG.L",.01),.05,20,50,7), "bellring_usd":(lambda: price("BRBR"),2,300,50,7), "eurusd":(lambda: price("EURUSD=X"),.7,1.7,10,7),
     "eu_whey_eur_t":(eu_whey,3000,60000,40,120), "us_whey_output_yoy":(us_whey,-40,60,None,120), "protein_tilt":(tilt,-40,60,None,120),
     "dry_whey_usd_lb":(dry_whey,.1,2.5,40,21), "chicken_price_yoy":(lambda: shop("SEFF"),-30,50,None,75), "beef_price_yoy":(lambda: shop("SEFC"),-30,60,None,75), "groceries_price_yoy":(lambda: shop("SAF11"),-15,25,None,75),
     "beer_volume_yoy":(lambda: drink("beer"),-30,30,None,150), "wine_volume_yoy":(lambda: drink("wine"),-40,40,None,150), "medicaid_glp1_m":(medicaid,.3,10,50,300)}
WEEKLY = {"medicaid_glp1_m"}                                   # large download that changes four times a year: ask once a week
def fresh(name, old):
    f, lo, hi, jump, _ = S[name]
    if name in WEEKLY and old and not old["problem"] and (pd.Timestamp(TODAY)-pd.Timestamp(old["checked"])).days < 7: return dict(old)
    try:
        v, d = f(); v = round(float(v),4)
        if not lo <= v <= hi: raise RuntimeError(f"value {v} is outside the believable range")
        if old and d < old["date"]: raise RuntimeError("source returned older data")
        if old and jump and abs(v/old["value"]-1)*100 > jump: raise RuntimeError(f"moved more than {jump}% to {v}; check by hand")
        return {"value":v,"date":d,"checked":TODAY,"problem":""}
    except Exception as e: return {**(old or {"value":None,"date":""}), "checked":TODAY, "problem":str(e)[:140]}
def valuation(p):
    c = pd.read_csv(PROC/"glanbia_scenarios.csv"); return [{"case":r.case,"value_eur":round(r.value_eur,1),"gap_pct":round((r.value_eur/p-1)*100,1)} for r in c.itertuples()]
def main():
    f = T/"latest.json"; old = json.loads(f.read_text(encoding="utf-8"))["metrics"] if f.exists() else {}
    with ThreadPoolExecutor(8) as ex: M = dict(zip(S, ex.map(lambda n: fresh(n, old.get(n)), S)))
    for n,m in M.items(): m["old"] = bool(m["date"]) and (pd.Timestamp(TODAY)-pd.Period(m["date"], freq="D" if len(m["date"])>7 else "M").end_time.normalize()).days > S[n][4]
    C = pd.read_csv(T/"calls.csv"); p = M["glanbia_eur"]["value"]
    calls = [{**r, "since_pct":round((p/r["price_eur"]-1)*100,1) if p else None} for r in C.fillna("").to_dict("records")]
    f.write_text(json.dumps({"updated":TODAY,"metrics":M,"valuation":valuation(p) if p else [],"calls":calls}, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
    h = T/"history.csv"; row = {"date":TODAY, **{n:m["value"] for n,m in M.items()}}
    H = pd.read_csv(h) if h.exists() else pd.DataFrame(); H = pd.concat([H[H.date!=TODAY] if len(H) else H, pd.DataFrame([row])]).sort_values("date"); H.to_csv(h, index=False, lineterminator="\n")
    for n,m in M.items(): print(f"{n:20}{m['value']} ({m['date']}) {m['problem']}")
    if all(m["problem"] for m in M.values()): sys.exit("every source failed")
if __name__ == "__main__": main()
