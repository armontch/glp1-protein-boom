"""How often would our quarterly test notice a real link of a given strength? -> data/processed/index_power.csv"""
import numpy as np, pandas as pd
from common import PROC
from index_tests import P, ar, fake
rng = np.random.default_rng(5); z = P[["x_glp1_index","tilt"]].dropna(); n = len(z); a, b = ar(z.x_glp1_index.values), ar(z.tilt.values); f = (a+b)/2
def corr(X,Y): X = X-X.mean(1,keepdims=True); Y = Y-Y.mean(1,keepdims=True); return (X*Y).sum(1)/np.sqrt((X**2).sum(1)*(Y**2).sum(1))
cut = np.quantile(abs(corr(fake(f,n),fake(f,n))), .95); O = []
for r in (.2,.3,.4,.5,.6,.7,.8):
    X, E = fake(f,n), fake(f,n); O.append((r, n, round(cut,2), round((corr(X, r*X+np.sqrt(1-r*r)*E)>cut).mean()*100)))
O = pd.DataFrame(O, columns=["true_link","quarters","needed_to_pass","caught_pct"]); O.to_csv(PROC/"index_power.csv", index=False); print(round(a,2),round(b,2)); print(O.to_string())
