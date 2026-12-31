"""Turn raw files into tidy monthly/quarterly tables in data/processed."""
import json, re
import pandas as pd, pdfplumber
from common import RAW, PROC
MON = {m:i for i,m in enumerate("January February March April May June July August September October November December".split(),1)}
num = lambda s: float(s.replace(",","")) if re.fullmatch(r"[\d,.]+", s) else None

def parse_dairy(t):
    """One USDA Dairy Products report -> {(month, series): thousand lb}"""
    rec = {}
    i = [m.start() for m in re.finditer(r"Whey and Modified Whey Products Production, Stocks, and Prices - United States", t)][-1]
    L = t[i:i+9000].splitlines()
    h = next(k for k,l in enumerate(L) if "Product " in l)
    months = re.findall("|".join(MON), L[h-1])[:3]; years = re.findall(r"20\d\d", L[h])[:3]
    dates = [pd.Timestamp(int(y), MON[m], 1) for m,y in zip(months, years)]
    assert len(dates) == 3, "unexpected report layout"
    sect, grp = "prod", ""
    for l in L[h:]:
        if "stocks end of month" in l: sect = "stocks"
        if "selling price" in l: break
        name, _, vals = l.partition(":")
        if not vals.strip(): grp = name.strip(); continue
        n = name.strip()
        key = ("dry_whey" if n.startswith("Dry whey, total") else "wpc25_49" if n.startswith("25.0") else
               "wpc50_89" if n.startswith("50.0") else "wpi" if n.startswith("Whey protein isolates") else None)
        if key:
            for d, v in zip(dates, vals.split()[:3]):
                if num(v) is not None: rec[(d, f"{key}_{sect}")] = num(v)
    return rec

def whey():
    """Each report shows year-ago, last month and this month. Later reports override earlier ones (revisions)."""
    rec = {}
    files = sorted((RAW/"nass").glob("dary*.txt"), key=lambda p: (p.stem[6:8], p.stem[4:6]))
    for f in files:
        rec.update(parse_dairy(f.read_text(encoding="latin-1")))
    s = pd.Series(rec).unstack().sort_index(); s.index.name = "month"
    s.to_csv(PROC/"whey_monthly.csv"); return s

def wpc34():
    t = pdfplumber.open(RAW/"dmn/wpc34_monthly.pdf").pages[0].extract_text(); r = {}
    for y, v in re.findall(r"^(20\d\d) ((?:[\d.]+|#N/A)(?: (?:[\d.]+|#N/A)){11})$", t, re.M):
        for m, x in enumerate(v.split(), 1):
            if x != "#N/A": r[pd.Timestamp(int(y), m, 1)] = float(x)
    s = pd.Series(r, name="wpc34_usd_lb"); s.index.name = "month"; s.to_csv(PROC/"wpc34_monthly.csv"); return s

def alcohol():
    spec = {"beer":("2-Removals","2-Taxable*"), "spirits":("2-Withdrawals","2-Taxable"), "wine":("2-Withdrawals","2-Taxable Withdrawals")}
    out = {}
    for k,(g,d) in spec.items():
        x = pd.read_csv(RAW/f"ttb/{k}_monthly.csv", encoding="utf-8-sig", dtype=str)
        x = x[(x.Statistical_Group==g)&(x.Statistical_Category=="0-Category Total")&(x.Statistical_Detail==d)]
        ix = pd.to_datetime(dict(year=x.Year.astype(int), month=x.CY_Month_Number.astype(int), day=1))
        out[k] = pd.Series(pd.to_numeric(x.Value, errors="coerce").values, index=ix)
        print(k, "missing/flagged since 2024:", [f"{a:%y-%m}" for a,b in out[k].sort_index()["2024":].items() if not b > 0], "redacted:", (x.Stat_Redaction!="FALSE").sum())
    s = pd.DataFrame(out).sort_index(); s.index.name="month"
    # blank any month more than 60% above the median of the surrounding year (reporting errors), and say so
    bad = s > 1.6*s.rolling(13, center=True, min_periods=7).median()
    for k in s: print(k, "outlier months blanked:", {f"{d:%Y-%m}": s.at[d,k] for d in s.index[bad[k]]})
    s = s.mask(bad); s.to_csv(PROC/"alcohol_monthly.csv"); return s

def glp1():
    x = pd.read_csv(RAW/"medicaid/glp1_national.csv")
    x["drug"] = x.product_name.str.split().str[0]
    s = x.groupby(["year","quarter","drug"]).number_of_prescriptions.sum().unstack().fillna(0)
    s["total"] = s.sum(axis=1); s.to_csv(PROC/"glp1_medicaid_quarterly.csv"); return s

def markets():
    o = {}
    for f in (RAW/"markets").glob("*.json"):
        r = json.loads(f.read_text())["chart"]["result"][0]
        ix = pd.to_datetime(r["timestamp"], unit="s") + pd.Timedelta(hours=14)
        q = r["indicators"]; v = q.get("adjclose", [{}])[0].get("adjclose") or q["quote"][0]["close"]
        s = pd.Series(v, index=ix.to_period("M").to_timestamp()); o[f.stem] = s[~s.index.duplicated(keep="last")]
        print(f.stem, r["meta"].get("longName"), r["meta"]["currency"], len(s))
    s = pd.DataFrame(o).sort_index(); s.index.name="month"; s.to_csv(PROC/"markets_monthly.csv"); return s

if __name__ == "__main__":
    pd.set_option("display.width", 220, "display.max_columns", 30, "display.max_rows", 200)
    w = whey(); print(w.iloc[[0,1,12,24,36,-3,-2,-1]], len(w), "missing months:", [f"{d:%y-%m}" for d in pd.date_range(w.index[0], w.index[-1], freq="MS").difference(w.index)])
    print(wpc34().tail(3)); a = alcohol(); print(a.groupby(a.index.year).agg(["sum","count"]).tail(5))
    print(glp1().tail(14)); print(markets().tail(3).T)
