"""Builds the quarterly panel, the GLP-1 Index and the Protein Tilt, following docs/index-plan.md -> data/processed/index_panel.csv, glp1_index.csv, google_monthly.csv, google_states.csv"""
import json, re
import numpy as np, pandas as pd
from common import RAW, PROC
D = RAW/"proxies"; OUT4 = ["CA","PA","SC","NH","XX","PR"]
def google():
    g = pd.read_csv(D/"google_monthly.csv", index_col=0, parse_dates=True); return g[g.index<"2026-12-01"]      # December 2026 is a part month
FOODS = {"cottage_cream":r"Cottage cheese, cream","cottage_low":r"Cottage cheese, lowfat","yogurt":r"Yogurt, plain and flavored","ice_reg":r"\s*Ice cream, regular, hard","ice_low":r"\s*Ice cream, lowfat, total","sherbet":r"\s*Sherbet, hard","butter":r"Butter \.","sour_cream":r"Sour cream","dry_whey":r"\s*Dry whey, total","wpc":r"\s*50\.0-89\.9 percent","wpi":r"Whey protein isolates"}
MON = {m:i for i,m in enumerate("January February March April May June July August September October November December".split(),1)}
PROTEIN, TREAT = ["cottage","yogurt","hp_whey"], ["ice_reg","ice_low","sherbet"]
def parse_foods(t):
    """One USDA Dairy Products report -> {(month, food): output}. The first row with numbers is production."""
    L = t.splitlines(); rec = {}
    for k,pat in FOODS.items():
        for n,l in enumerate(L):
            m = re.match(pat+r"[^:]*:\s*([\d,]+)\s+([\d,]+)\s+([\d,]+)\s", l)
            if m:
                h = next(i for i in range(n,0,-1) if len(re.findall(r"20\d\d", L[i]))>=3 and re.search("|".join(MON), L[i-1])); mo = re.findall("|".join(MON), L[h-1])[:3]; yr = re.findall(r"20\d\d", L[h])[:3]
                for a,b,v in zip(mo,yr,m.groups()): rec[(pd.Timestamp(int(b),MON[a],1),k)] = float(v.replace(",",""))
                break
    return rec
def groups(d): d = d.copy(); d["cottage"] = d.cottage_cream+d.cottage_low; d["hp_whey"] = d.wpc+d.wpi; return d
def tilt3(d):
    """Protein Tilt for each month: the last three months against the same three a year earlier, in points"""
    y = np.log(d.rolling(3).sum()).diff(12)*100; return y[PROTEIN].mean(axis=1, skipna=False)-y[TREAT].mean(axis=1, skipna=False)
def dairy():
    rec = {}; when = lambda p: (2000+int(p.stem[6:8]),int(p.stem[4:6])) if p.name.startswith("dary") else (int(p.stem[-4:]),int(p.stem[9:11]))
    for f in sorted([*(RAW/"nass_old").glob("*.txt"), *(RAW/"nass").glob("*.txt")], key=when): rec.update(parse_foods(f.read_text(encoding="latin-1")))
    return pd.Series(rec).unstack().sort_index()
def cpi():
    from pull_proxies import CPI
    o = {}
    for f in D.glob("bls_cpi_*.json"):
        for s in json.loads(f.read_text())["Results"]["series"]:
            for r in s["data"]:
                if r["period"]!="M13" and r["value"] not in ("-",""): o[(pd.Timestamp(int(r["year"]),int(r["period"][1:]),1),s["seriesID"][8:])] = float(r["value"])
    n = {v:k for k,v in CPI.items()}|{"SEFJ03":"ice_cream"}; return pd.Series(o).unstack().rename(columns=n).sort_index().interpolate(limit=2).add_prefix("cpi_")   # October 2025 was not collected during the shutdown
def main():
    q = lambda d, how="mean": getattr(d.groupby(d.index.to_period("Q")), how)()
    full = lambda d: d[d.groupby(d.index.to_period("Q")).transform("count").iloc[:,0].eq(3).values]
    g = google(); m = pd.read_csv(PROC/"glp1_medicaid_states.csv"); m = m[~m.state.isin(OUT4)].groupby(["year","quarter"]).total.sum(); m.index = pd.PeriodIndex([f"{y}Q{k}" for y,k in m.index], freq="Q")
    G = q(full(g)); drug = G[["ozempic","wegovy","zepbound","mounjaro"]].sum(axis=1); base = lambda s: s/s["2025Q1":"2025Q4"].mean()*100
    I = pd.DataFrame({"medicaid":base(m), "google":base(drug)}); I["glp1_index"] = I[["medicaid","google"]].mean(axis=1, skipna=False)
    e = pd.concat([pd.read_csv(D/f"nhs_{c}.csv", parse_dates=["date"]).set_index("date")["items"] for c in ("0601023AW","0601023AZ")], axis=1).fillna(0).sum(axis=1).to_frame(); I["england"] = base(q(full(e),"sum").iloc[:,0])
    I["peptides"] = base(G.peptides); I["retatrutide"] = base(G.retatrutide); I.round(2).to_csv(PROC/"glp1_index.csv", index_label="quarter")
    d = groups(dairy()); miss = pd.date_range(d.index[0],d.index[-1],freq="MS").difference(d.index); print("dairy", d.index[0].date(), d.index[-1].date(), "missing months", list(miss.strftime("%Y-%m")), "gaps", d.isna().sum().sum())
    d.to_csv(PROC/"dairy_monthly.csv", index_label="month"); L4 = lambda s: np.log(s).diff(4)*100
    Y = L4(q(full(d),"sum")); P = pd.DataFrame({f"out_{k}":Y[k] for k in ("cottage","yogurt","hp_whey","ice_reg","ice_low","sherbet","butter","sour_cream","dry_whey")})
    P["tilt"] = Y[["cottage","yogurt","hp_whey"]].mean(axis=1)-Y[["ice_reg","ice_low","sherbet"]].mean(axis=1)
    c = cpi(); c.to_csv(PROC/"cpi_monthly.csv", index_label="month"); C = L4(q(c)); P["price_tilt"] = C.cpi_other_dairy-C.cpi_ice_cream
    for k in C: P["rel_"+k[4:]] = C[k]-C.cpi_food_home
    P = P.drop(columns="rel_food_home"); from backtests import eurostat; w = eurostat().dropna(); P["eu_whey_price"] = L4(q(full(w.to_frame())).iloc[:,0])
    a = pd.read_csv(PROC/"alcohol_monthly.csv", index_col=0, parse_dates=True); A = L4(q(a)); A.columns = ["alc_"+x for x in A]; P = P.join(A); P["alcohol"] = A.mean(axis=1, skipna=False)
    for k in ("protein powder","whey protein","high protein","cottage cheese","greek yogurt","creatine","protein bar","protein shake","chicken breast","ground beef","ice cream","cookies","candy","soda","multivitamin","vitamin c","mocktail"): P["search_"+k.replace(" ","_")] = L4(G[k].replace(0,np.nan))
    for k in I: P["x_"+k] = I[k].diff(4)
    P = P["2016Q1":]; P.round(3).to_csv(PROC/"index_panel.csv", index_label="quarter"); print(I.round(0).iloc[::4].to_string()); print(P[["tilt","price_tilt","alcohol","eu_whey_price","x_glp1_index"]].count().to_dict())
if __name__ == "__main__": main()
