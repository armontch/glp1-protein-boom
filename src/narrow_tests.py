"""The narrower tests set out in docs/index-plan.md (2026-12-27) -> data/processed/narrow_tests.csv. Pass --pull to fetch the CDC data first."""
import sys, numpy as np, pandas as pd, requests
from common import RAW, PROC
from index_tests import P, test, holm, fake, ar
rng = np.random.default_rng(2027); N = 10000; F = PROC/"cdc_states.csv"
def pull():
    get = lambda w: pd.DataFrame(requests.get("https://data.cdc.gov/resource/dttw-5yxu.json", params={"$select":"year,locationdesc,response,data_value","$where":f"break_out='Overall' and year>='2019' and {w}","$limit":50000}, timeout=90).json())
    a = get("topic='Alcohol Consumption' and response='Yes'").assign(k="drink"); b = get("topic='BMI Categories' and response like 'Obese%'").assign(k="obese")
    d = pd.concat([a,b]); d["data_value"] = pd.to_numeric(d.data_value, errors="coerce"); d.to_csv(RAW/"cdc/brfss_states.csv", index=False); d.pivot_table(index="locationdesc", columns=["k","year"], values="data_value").pipe(lambda t: t.set_axis([f"{k}_{y}" for k,y in t.columns], axis=1)).to_csv(F)
def perm(x, y): r = np.corrcoef(x,y)[0,1]; s = np.array([np.corrcoef(rng.permutation(x),y)[0,1] for _ in range(N)]); return len(x), r, (1+(abs(s)>=abs(r)).sum())/(N+1)
rest = lambda y, z: y-np.polyval(np.polyfit(z,y,1),z)
def bystate(k):
    S = pd.read_csv(F, index_col=0); last = max(c for c in S if c.startswith(k)); base = (S[k+"_2021"]+S[k+"_2022"])/2; G = np.log(pd.read_csv(RAW/"proxies/google_states.csv", index_col=0).glp1_2025)
    d = pd.DataFrame({"g":G,"b":base,"c":S[last]-base}).dropna(); print(k, last, "average change", round(d.c.mean(),2), "as it is", [round(v,4) for v in perm(d.g.values,d.c.values)]); return perm(rest(d.g.values,d.b.values), rest(d.c.values,d.b.values))
def biggest(Y):                                                # largest jump in the average at any date, scaled by the spread around it
    n = Y.shape[1]; return np.max([abs(Y[:,k:].mean(1)-Y[:,:k].mean(1))/np.sqrt(((Y[:,:k]-Y[:,:k].mean(1,keepdims=True))**2).sum(1)+((Y[:,k:]-Y[:,k:].mean(1,keepdims=True))**2).sum(1))*np.sqrt(k*(n-k)/n) for k in range(6,n-5)], axis=0)
def shift():
    y = P.tilt.dropna(); v = y.values; n = len(v); s = biggest(fake(ar(v),n,N)); b = biggest(v[None])[0]
    k = max(range(6,n-5), key=lambda k: abs(v[k:].mean()-v[:k].mean())/np.sqrt(((v[:k]-v[:k].mean())**2).sum()+((v[k:]-v[k:].mean())**2).sum())*np.sqrt(k*(n-k)/n)); print("best date", y.index[k], "before %.1f after %.1f, drift %.2f"%(v[:k].mean(),v[k:].mean(),ar(v))); return n, v[k:].mean()-v[:k].mean(), (1+(s>=b).sum())/(N+1)
if __name__ == "__main__":
    if "--pull" in sys.argv: pull()
    R = [("Medicaid prescriptions against Google searches","index",1,*test(P.x_medicaid,P.x_google)),("States: GLP-1 searches against change in obesity","obese",-1,*bystate("obese")),("States: GLP-1 searches against change in drinking","drink",-1,*bystate("drink"))]
    if (RAW/"proxies/google_states_dairy.csv").exists():
        d = pd.read_csv(RAW/"proxies/google_states_dairy.csv", index_col=0); g = np.log(pd.read_csv(RAW/"proxies/google_states.csv", index_col=0).glp1_2025).reindex(d.index); d = pd.DataFrame({"g":g,"b":np.log(d.old),"c":np.log(d.new/d.old)}).replace([np.inf,-np.inf],np.nan).dropna(); R.append(("States: GLP-1 searches against yogurt and cottage cheese searches","dairy",1,*perm(rest(d.g.values,d.b.values),rest(d.c.values,d.b.values))))
    R.append(("Protein Tilt: a real jump at any date","shift",1,*shift()))
    R = pd.DataFrame(R, columns=["name","key","expected","n","r","p"]); R["p_corrected"] = holm(R.p.values); R["passed"] = (R.p_corrected<.05)&(np.sign(R.r)==R.expected); R.round(4).to_csv(PROC/"narrow_tests.csv", index=False); print(R.round(4).to_string())
