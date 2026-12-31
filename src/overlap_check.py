"""Is the Protein Tilt and whey score link built in? (docs/index-plan.md, 2026-12-28) -> data/processed/overlap_check.csv"""
import numpy as np, pandas as pd
from common import PROC
from index_tests import P, test
from versions import q, W, D
R = lambda f: pd.read_csv(PROC/f, index_col=0, parse_dates=True)
gap = lambda a,b: P[["out_"+k for k in a]].mean(axis=1,skipna=False)-P[["out_"+k for k in b]].mean(axis=1,skipna=False)
TR = ["ice_reg","ice_low","sherbet"]; wm = R("whey_monthly.csv"); st = np.log(q(wm.wpc50_89_stocks+wm.wpi_stocks)).diff(4)*-100
A = {"Protein Tilt (as built)":gap(["cottage","yogurt","hp_whey"],TR),"Tilt without whey":gap(["cottage","yogurt"],TR),"cottage cheese and yogurt only":P[["out_cottage","out_yogurt"]].mean(axis=1),"treats only (falling)":-P[["out_"+k for k in TR]].mean(axis=1),"whey output only":P.out_hp_whey,"butter and sour cream against treats":gap(["butter","sour_cream"],TR)}
B = {"whey score":D(q(W["squeeze"].dropna())),"price premium":D(q(W.z_premium.dropna())),"stocks in pounds, falling":st,"score without output (premium and stocks)":None}
z = lambda s: (s-s.mean())/s.std(); B["score without output (premium and stocks)"] = (z(B["price premium"])+z(st))/2
O = pd.DataFrame([(a,b,*test(x,y,40000)) for a,x in A.items() for b,y in B.items()], columns=["a","b","n","r","p"]); O.round(5).to_csv(PROC/"overlap_check.csv", index=False); print(O.round(4).to_string())
