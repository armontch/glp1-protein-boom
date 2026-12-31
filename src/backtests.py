"""Runs the five backtests set out in docs/backtest-plan.md. Writes data/processed/backtests.csv, backtest_controls.csv and backtest_rule_monthly.csv"""
import datetime, itertools, json, sys
import numpy as np, pandas as pd
from common import save, RAW, PROC
rng = np.random.default_rng(2026); (RAW/"backtest").mkdir(exist_ok=True); END = "2026-12-26"
def yahoo(t, n):
    p2 = int(pd.Timestamp(END, tz="UTC").timestamp())
    d = save(f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?period1=946684800&period2={p2}&interval=1d", f"backtest/{n}_{END}.json", timeout=25)
    r = json.loads(d.read_text())["chart"]["result"][0]; q = r["indicators"]; v = q.get("adjclose",[{}])[0].get("adjclose") or q["quote"][0]["close"]
    s = pd.Series(v, index=pd.to_datetime(r["timestamp"], unit="s").normalize()).dropna(); return s[~s.index.duplicated(keep="last")]
def eurostat():
    out = {}
    for ind in ("QUANTITY_IN_100KG","VALUE_IN_EUROS"):
        d = save("https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data/ds-045409", f"backtest/eu_350220_x_{ind}.json", timeout=90,
                 params={"freq":"M","reporter":"EU27_2020","partner":"EXT_EU27_2020","product":"350220","flow":2,"indicators":ind,"sinceTimePeriod":"2002-01"})
        j = json.loads(d.read_text()); t = {v:k for k,v in j["dimension"]["time"]["category"]["index"].items()}
        out[ind] = pd.Series({pd.Timestamp(t[int(k)]+"-01"):v for k,v in j["value"].items()})
    d = pd.DataFrame(out).sort_index(); p = d.VALUE_IN_EUROS/(d.QUANTITY_IN_100KG/10); p[pd.Timestamp("2020-07-01")] = np.nan   # apparent reporting error, see decision log
    p = p.interpolate(); return p.reindex(pd.date_range(p.index[0], p.index[-1]+pd.DateOffset(months=4), freq="MS"))   # room for the reporting delay
corr = lambda x, y: np.corrcoef(x, y)[0,1]
def slide(stat, x, y, gap=12):
    """p-value: slide x around y to every other start at least a year away; share of slides as extreme as the real one"""
    real = stat(x, y); sims = np.array([stat(np.roll(x,k), y) for k in range(gap, len(x)-gap+1)]); return real, (1+(abs(sims)>=abs(real)).sum())/(1+len(sims))
def shuffle(x, y, n=10000):
    real = corr(x,y); sims = np.array([corr(rng.permutation(x),y) for _ in range(n)]); return real, (1+(abs(sims)>=abs(real)).sum())/(n+1)
def holm(p):
    o = np.argsort(p); a = np.empty(len(p)); m = 0
    for r,i in enumerate(o): m = max(m, min(1,(len(p)-r)*p[i])); a[i] = m
    return a
def onoff(x, y): on = x<0; return (y[on].mean()-y[~on].mean())*100 if 0<on.sum()<len(x) else 0.
def main():
    whey = eurostat(); px = {n: yahoo(t,n) for n,t in {"glanbia":"GL9.IR","stoxx600":"^STOXX","nestle":"NESN.SW","danone":"BN.PA","kerry":"KYGA.L"}.items()}
    M = pd.DataFrame({n: s.resample("MS").last() for n,s in px.items()}).loc[:"2026-11"].dropna(); R = M.pct_change()
    known = whey.shift(2)                                                       # what an investor could know at month end
    def testA(n):
        f = (M[n].shift(-3)/M[n]-1)-(M.stoxx600.shift(-3)/M.stoxx600-1); z = pd.DataFrame({"x":known.pct_change(3, fill_method=None),"y":f}).dropna(); return z
    def testB(n, k=6):
        z = pd.DataFrame({"x":(known/known.shift(k)-1).shift(1),"y":R[n]-R.stoxx600}).dropna(); return z      # signal at the end of last month, return this month
    h = lambda z, st: [round(float(st(q.x.values,q.y.values)),2) for q in (z.iloc[:len(z)//2], z.iloc[len(z)//2:])]
    rows, ctl = [], []
    a = testA("glanbia"); r,p = slide(corr, a.x.values, a.y.values); rows.append(["A","Whey as a forecast",len(a),"months","correlation",r,p,-1,h(a,corr),f"{a.index[0]:%b %Y} to {a.index[-1]:%b %Y}"])
    b = testB("glanbia"); r,p = slide(onoff, b.x.values, b.y.values); rows.append(["B","A trading rule",len(b),"months","points a month",r,p,1,h(b,onoff),f"{b.index[0]:%b %Y} to {b.index[-1]:%b %Y}"])
    # rule after costs: Glanbia when whey is cheaper than 6 months ago, otherwise the index
    on = (b.x<0).astype(int); chg = on.diff().fillna(on.iloc[0]); cost = np.where(chg>0,.011,np.where(chg<0,.001,0)); g, m = R.glanbia.reindex(b.index), R.stoxx600.reindex(b.index)
    T = pd.DataFrame({"rule":np.where(on==1,g,m)-cost,"glanbia":g,"stoxx600":m,"in_glanbia":on}, index=b.index); T.round(5).to_csv(PROC/"backtest_rule_monthly.csv", index_label="month")
    yr = len(T)/12; W = (1+T[["rule","glanbia","stoxx600"]]).cumprod(); print("yearly return %", ((W.iloc[-1]**(1/yr)-1)*100).round(1).to_dict(), "worst fall %", ((W/W.cummax()-1).min()*100).round(0).to_dict(), "switches", int((chg!=0).sum()), "months in", on.sum())
    # C
    E = pd.read_csv(PROC/"glanbia_results_days.csv", parse_dates=["date"]); D = pd.DataFrame({"g":px["glanbia"],"m":px["stoxx600"]}).dropna().loc["2016-12-28":]; rel = (D.g.shift(-60)/D.g-1)-(D.m.shift(-60)/D.m-1); ok = rel.dropna()
    ev = ok.reindex(E.date[E.day_move_pct>5]).dropna(); sims = np.array([ok.sample(len(ev), random_state=int(s)).mean() for s in rng.integers(0,2**31,10000)]); base = ok.mean(); r = ev.mean()-base
    rows.append(["C","Results days",len(ev),"jumps","points over 60 days",r*100,(1+(abs(sims-base)>=abs(r)).sum())/10001,1,None,"2017 to 2026"]); print("C beat the market in", int((ev>0).sum()), "of", len(ev))
    # D
    B = pd.read_csv(PROC/"buying_speed_margins.csv"); z = pd.DataFrame({"x":B.thg_change.shift(1),"y":B.glanbia_change}).dropna(); r = corr(z.x,z.y)
    s = np.array([corr(np.array(q),z.y.values) for q in itertools.permutations(z.x.values)]); rows.append(["D","Who moves first",len(z),"half-years","correlation",r,(abs(s)>=abs(r)-1e-9).mean(),1,None,"H1 2023 to H1 2026"])
    same = B[["thg_change","glanbia_change"]].dropna(); ctl.append(["D","same half, no lead","correlation",corr(same.thg_change,same.glanbia_change),None])
    # E
    q = pd.read_csv(PROC/"glp1_medicaid_quarterly.csv"); G = pd.Series(q.total.values, index=pd.PeriodIndex([f"{y}Q{k}" for y,k in zip(q.year,q.quarter)],freq="Q")).pct_change(4)
    w = pd.read_csv(PROC/"whey_monthly.csv", index_col=0, parse_dates=True); hp = w.wpc50_89_prod+w.wpi_prod-(w.wpc50_89_stocks+w.wpi_stocks).diff(); dry = w.dry_whey_prod-w.dry_whey_stocks.diff()
    Q = lambda s: s["2021":"2025"].groupby(s["2021":"2025"].index.to_period("Q")).sum().pct_change(4)
    z = pd.DataFrame({"x":G,"y":Q(hp),"c":Q(dry)}).dropna(); r,p = shuffle(z.x.values,z.y.values); rows.append(["E","GLP-1s and whey",len(z),"quarters","correlation",r,p,1,None,f"{z.index[0]} to {z.index[-1]}"])
    r,p = shuffle(z.x.values,z.c.values); ctl.append(["E","ordinary dry whey","correlation",r,p]); print(z.round(3).to_string())
    for n in ("nestle","danone","kerry"):
        for t,f,st,u in (("A",testA,corr,"correlation"),("B",testB,onoff,"points a month")): k = f(n); r,p = slide(st,k.x.values,k.y.values); ctl.append([t,n.title(),u,r,p])
    for k in (3,12): y = testB("glanbia",k); r,p = slide(onoff,y.x.values,y.y.values); ctl.append(["B",f"Glanbia, {k} months","points a month",r,p])
    O = pd.DataFrame(rows, columns=["test","name","n","unit","measure","result","p","expected_sign","halves","period"]); O["p_corrected"] = holm(O.p.values)
    O["direction_ok"] = np.sign(O.result)==O.expected_sign; O["both_halves"] = [None if v is None else all(np.sign(i)==e for i in v) for v,e in zip(O.halves,O.expected_sign)]
    O["passed"] = (O.p_corrected<.05)&O.direction_ok&(O.both_halves!=False)
    O.round(4).to_csv(PROC/"backtests.csv", index=False); C = pd.DataFrame(ctl, columns=["test","control","measure","result","p"]).round(4); C.to_csv(PROC/"backtest_controls.csv", index=False)
    print(O.round(3).to_string(index=False)); print(C.to_string(index=False))
if __name__ == "__main__": main()
