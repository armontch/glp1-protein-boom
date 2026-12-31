"""The one-try confirmation test on new state data, and predictions to check later -> data/processed/index_confirm.csv, index_predictions.csv"""
import numpy as np, pandas as pd
from common import RAW, PROC
from index_tests import P
rng = np.random.default_rng(2026)
def perm(x, y): r = np.corrcoef(x,y)[0,1]; s = np.array([np.corrcoef(rng.permutation(x),y)[0,1] for _ in range(10000)]); return r, (1+(abs(s)>=abs(r)).sum())/10001
rest = lambda y, z: y-np.polyval(np.polyfit(z,y,1),z)
S = pd.read_csv(RAW/"proxies/google_states_2026.csv", index_col=0); O = []
for name, s in (("All 51 (the rule)",S),("Without Wyoming",S.drop("Wyoming"))):
    d = {k:np.log(s[k+"_2026"]/s[k+"_2024"]).values for k in ("peptides","whey","multi")}
    O += [(name,"as it is",*perm(d["peptides"],d["whey"])),(name,"multivitamins removed",*perm(rest(d["peptides"],d["multi"]),rest(d["whey"],d["multi"])))]
O = pd.DataFrame(O, columns=["states","check","r","p"]).round(4); O.to_csv(PROC/"index_confirm.csv", index=False); print(O.to_string())
R = []
for key,name,k,t in (("tilt","Protein Tilt",2,"2026Q4"),("out_cottage","Cottage cheese output growth",4,"2027Q1")):
    z = pd.DataFrame({"x":P.x_glp1_index.shift(k),"y":P[key]}).dropna(); b,a = np.polyfit(z.x,z.y,1); x = P.x_glp1_index[pd.Period(t)-k]; e = (z.y-a-b*z.x).std(ddof=2); f = a+b*x; R.append((name,t,k,round(x,1),round(f,1),round(f-e,1),round(f+e,1),round(z.y.mean(),1)))
R = pd.DataFrame(R, columns=["what","quarter","delay","index_change","predicted","low","high","average_so_far"]); R.to_csv(PROC/"index_predictions.csv", index=False); print(R.to_string())
print("average tilt 2016Q1-2019Q4 %.1f, 2020Q1-2022Q2 %.1f, 2022Q3-2026Q3 %.1f" % tuple(P.tilt[a:b].mean() for a,b in (("2016Q1","2019Q4"),("2020Q1","2022Q2"),("2022Q3","2026Q3"))))
