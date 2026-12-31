"""The big scan set out in docs/index-plan.md (2026-12-27): every monthly trend against every other, searched on early data and checked on later data.
-> data/processed/scan_hits.csv (every pair that reached the check), scan_summary.csv, scan_states.csv"""
import numpy as np, pandas as pd
from scipy import stats
from common import RAW, PROC
from index_tests import holm
R = lambda f: pd.read_csv(PROC/f, index_col=0, parse_dates=True)
def load():
    S, topic, src = {}, {}, {}
    def add(d, t, s, names=None):
        for c in d.columns:
            n = (names or {}).get(c, c); S[n] = pd.to_numeric(d[c], errors="coerce").where(lambda v: v>0); topic[n] = t; src[n] = s
    g = R("google_monthly.csv"); G = {"GLP-1 searches":["ozempic","wegovy","zepbound","mounjaro","glp 1","semaglutide"], "Peptide searches":["peptides","retatrutide","bpc 157"],
      "Protein searches":["protein powder","whey protein","high protein","cottage cheese","greek yogurt","protein bar","protein shake","chicken breast","ground beef","eggs"],
      "Treat searches":["potato chips","ice cream","cookies","candy","soda"], "Supplement searches":["creatine","vitamin c","multivitamin"], "Alcohol searches":["mocktail","quit drinking"], "Unrelated search":["umbrella"]}
    for t,k in G.items(): add(g[k], t, "Google", {c:"search: "+c for c in k})
    s = R("supplement_groups_monthly.csv").drop(columns="creatine"); add(s, "Supplement searches", "Google", {c:"search: "+c for c in s})
    d = R("dairy_monthly.csv"); P = ["cottage","yogurt","wpc","wpi","hp_whey"]; T = ["ice_reg","ice_low","sherbet"]; O = ["butter","sour_cream","dry_whey"]
    for t,k in (("Protein dairy output",P),("Treat dairy output",T),("Other dairy output",O)): add(d[k], t, "USDA output", {c:"output: "+c for c in k})
    c = R("cpi_monthly.csv"); add(c, "Food prices", "BLS prices", {k:"price: "+k[4:] for k in c})
    a = R("alcohol_monthly.csv"); add(a, "Alcohol volume", "TTB", {k:"volume: "+k for k in a})
    m = R("markets_monthly.csv"); K = {"Alcohol and tobacco shares":["ab_inbev","altria","brown_forman","constellation","diageo","molson"], "GLP-1 maker shares":["lilly","novo"], "Whey prices":["dry_whey"], "Dairy shares and NZD":["fonterra_fund","glanbia","nzdusd"]}
    for t,k in K.items(): add(m[k], t, "Markets", {x:("price: dry whey futures" if x=="dry_whey" else "share: "+x) for x in k})
    global MKT; MKT = m["sp500"]
    e = R("trade_eu_monthly.csv")[["exp_eur_t","x_QUANTITY_IN_100KG"]]; add(e[["exp_eur_t"]], "Whey prices", "Eurostat", {"exp_eur_t":"price: EU high-protein whey"}); add(e[["x_QUANTITY_IN_100KG"]], "Whey trade", "Eurostat", {"x_QUANTITY_IN_100KG":"exports: EU high-protein whey"})
    u = R("trade_us_monthly.csv"); add(u[["hp_whey_exp_usd_lb"]], "Whey prices", "US trade", {"hp_whey_exp_usd_lb":"price: US high-protein whey exports"}); add(u[["hp_whey_exp_kg","whey_exp_kg","hp_whey_imp_kg"]], "Whey trade", "US trade", {"hp_whey_exp_kg":"exports: US high-protein whey","whey_exp_kg":"exports: US ordinary whey","hp_whey_imp_kg":"imports: US high-protein whey"})
    w = R("wpc34_monthly.csv"); add(w, "Whey prices", "USDA prices", {w.columns[0]:"price: WPC34"})
    k = R("whey_monthly.csv")[["dry_whey_stocks","wpc50_89_stocks","wpi_stocks"]]; add(k, "Whey stocks", "USDA output", {c:"stocks: "+c[:-7] for c in k})
    for f,n in (("nhs_0601023","England: diabetes drugs incl. GLP-1"),("nhs_0601023AW","England: semaglutide"),("nhs_0601023AZ","England: tirzepatide")):
        q = pd.read_csv(RAW/f"proxies/{f}.csv", index_col="date", parse_dates=True)[["items"]]; add(q, "GLP-1 prescriptions", "NHS", {"items":n})
    D = pd.DataFrame(S).sort_index(); D = D[(D.index>="2017-01-01")&(D.index.day==1)]
    thin = [c for c in D if c.startswith("search:") and D[c]["2022":].mean()<5]; print("left out, too few searches:", thin); return D.drop(columns=thin), topic, src
def change(D, h, a, b):                          # log change over h months, usual calendar-month pattern removed inside the stretch only
    x = np.log(D).diff(h)[a:b]; return x-x.groupby(x.index.month).transform("mean")
def drift(X):
    Z = X-X.mean(); A = Z[1:]; B = Z[:-1]; return pd.Series({c:np.nansum(Z[c].values[1:]*Z[c].values[:-1])/np.nansum(Z[c].values**2) if Z[c].notna().sum()>5 else 0 for c in Z}).clip(-.95,.95).values
def corr(X, Y):                                  # all columns against all columns, gaps allowed
    a, b = np.isfinite(X).astype(float), np.isfinite(Y).astype(float); x, y = np.nan_to_num(X), np.nan_to_num(Y); n = a.T@b
    with np.errstate(all="ignore"):
        sx, sy = x.T@b, a.T@y; c = x.T@y-sx*sy/n; v = ((x**2).T@b-sx**2/n)*(a.T@(y**2)-sy**2/n); return n, np.clip(c/np.sqrt(v),-.9999,.9999)
def shift(X, k): 
    Z = np.full_like(X, np.nan); 
    if k>0: Z[k:] = X[:-k]
    elif k<0: Z[:k] = X[-k:]
    else: Z = X.copy()
    return Z
def pmat(X, Y, dx, dy, k, lose=11):              # p-values, with fewer effective points when both series drift, and 11 lost to the calendar pattern
    n, r = corr(shift(X,k), Y); q = np.outer(dx,dy); q = np.clip(q,0,.9); m = (n-lose)*(1-q)/(1+q)
    with np.errstate(all="ignore"): p = 2*stats.t.sf(abs(r)*np.sqrt((m-2)/(1-r*r)), np.maximum(m-2,1))
    p[(n<24)|(m<5)] = np.nan; return r, p, n
def scan(E, L, ok, lags, fdr=.05):               # E = search stretch, L = check stretch, ok = pairs allowed
    dx, dl = drift(E), drift(L); e, l = E.values, L.values; Rr, Pp = zip(*[pmat(e,e,dx,dx,k)[:2] for k in lags]); Rr, Pp = np.array(Rr), np.array(Pp); Pp[:,~ok] = np.nan
    f = np.sort(Pp[np.isfinite(Pp)]); t = len(f); w = np.where(f<=fdr*np.arange(1,t+1)/t)[0]; cut = f[w[-1]] if len(w) else -1
    P0 = np.where(np.isfinite(Pp),Pp,9); b = P0.argmin(0); H = []
    for i,j in zip(*np.where(P0.min(0)<=cut)):
        k = lags[b[i,j]]; r2,p2,n2 = pmat(l[:,[i]],l[:,[j]],dl[[i]],dl[[j]],k); H.append((E.columns[i],E.columns[j],k,Rr[b[i,j],i,j],P0[b[i,j],i,j],int(n2[0,0]),r2[0,0],p2[0,0]))
    H = pd.DataFrame(H, columns=["a","b","delay_months","r_search","p_search","n_check","r_check","p_check"]).dropna(subset=["p_check"]); H["p_corrected"] = holm(H.p_check.values) if len(H) else []
    H["passed"] = (H.p_corrected<.05)&(np.sign(H.r_search)==np.sign(H.r_check)); return t, int((f<.05).sum()), H.sort_values("p_check")
def scramble(X, topic, rng):
    Z = X.copy()
    for t in set(topic[c] for c in X): c = [q for q in X if topic[q]==t]; Z[c] = np.roll(X[c].values, rng.integers(3,len(X)-2), axis=0)
    return Z
def sturdy(D, h, a, b, r, src):                  # step 4, on the check stretch
    X = change(D,h,a,b); x = X[r.a].shift(r.delay_months); z = pd.DataFrame({"x":x,"y":X[r.b]}).dropna(); s = np.sign(r.r_check); o = {}
    big = ((z-z.mean())/z.std()).abs().max(axis=1).nlargest(3).index; t = z.drop(big); pv = lambda c,n: 2*stats.t.sf(abs(c)*np.sqrt((n-13)/(1-c*c)), n-13)
    c = t.corr().iloc[0,1]; o["r_drop3"], o["p_drop3"] = c, pv(c,len(t)); c = z.corr("spearman").iloc[0,1]; o["r_rank"], o["p_rank"] = c, pv(c,len(z))
    C = {"Google":"search: umbrella"}.get(src[r.a] if src[r.a]==src[r.b] else ""); base = change(D[[C]],h,a,b)[C] if C else None
    if src[r.a]=="Markets" or src[r.b]=="Markets": base = change(MKT.to_frame("m").loc["2017":],h,a,b)["m"]
    if base is not None:
        q = z.assign(m=base).dropna(); res = lambda v: v-np.polyval(np.polyfit(q.m,v,1),q.m); c = np.corrcoef(res(q.x),res(q.y))[0,1]; o["r_control"], o["p_control"] = c, pv(c,len(q)-1)
    o["sturdy"] = all(np.sign(o[k])==s for k in o if k.startswith("r_")) and all(o[k]<.05 for k in o if k.startswith("p_")); return o
if __name__ == "__main__":
    D, topic, src = load(); cols = list(D); print(D.shape[1], "series,", len(set(topic[c] for c in cols)), "topics"); rng = np.random.default_rng(2030); A, S = [], []
    T = np.array([topic[c] for c in cols]); glp = np.isin(T, ["GLP-1 searches","GLP-1 prescriptions","GLP-1 maker shares","Peptide searches"]); diff = T[:,None]!=T[None,:]; up = np.triu(np.ones((len(T),)*2,bool))
    for name,a,b,c,ok in (("All trends","2017-02","2023-12","2024-01",diff&up),("GLP-1 and peptides","2022-01","2024-06","2024-07",diff&up&(glp[:,None]|glp[None,:]))):
        for h,lags in ((1,list(range(-6,7))),(12,[-6,-3,0,3,6])):
            E, L = change(D,h,a,b), change(D,h,c,"2026-12"); t, u, H = scan(E,L,ok,lags); luck = [scan(scramble(E,topic,rng),scramble(L,topic,rng),ok,lags)[2].passed.sum() for _ in range(200)]
            if len(H): H = pd.concat([H.reset_index(drop=True), pd.DataFrame([sturdy(D,h,c,"2026-12",r,src) if r.passed else {} for r in H.itertuples()])], axis=1)
            H.insert(0,"scan",name); H.insert(1,"change","monthly" if h==1 else "yearly"); H["source_a"] = H.a.map(src); H["source_b"] = H.b.map(src); A.append(H)
            S.append(dict(scan=name,change="monthly" if h==1 else "yearly",comparisons=t,under_5pct=u,reached_check=len(H),passed=int(H.passed.sum()),luck_average=np.mean(luck),luck_95th=np.quantile(luck,.95))); print(S[-1], flush=True)
    A = pd.concat(A); A.round(5).to_csv(PROC/"scan_hits.csv", index=False); pd.DataFrame(S).round(2).to_csv(PROC/"scan_summary.csv", index=False)
    pd.set_option("display.width",250); print(A[A.passed].drop(columns=["scan"]).round(3).to_string())
