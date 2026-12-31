"""Tries to break the peptide and whey lead, and records extra checks on the main tests -> data/processed/index_checks.csv"""
import numpy as np, pandas as pd
from common import PROC
from index_tests import P, test
W, M, V = P.search_whey_protein, P.search_multivitamin, P.x_peptides
def rest(y, z):                                                # what is left of y after removing its straight-line link with z
    d = pd.DataFrame({"y":y,"z":z}).dropna(); b = np.polyfit(d.z, d.y, 1); return d.y-np.polyval(b, d.z)
x = P.x_glp1_index; t = pd.Series(np.arange(len(P)), index=P.index, dtype=float); C = []
def add(group, name, a, b): C.append((group, name, *test(a, b)))
add("Peptides and whey searches","All quarters",V,W); add("Peptides and whey searches","Leaving out 2026",V[:"2025Q4"],W); add("Peptides and whey searches","After removing multivitamin searches",rest(V,M),rest(W,M))
add("Peptides and whey searches","Whey output instead of searches",V,P.out_hp_whey); add("Peptides and whey searches","EU whey price instead of searches",V,P.eu_whey_price)
for k,n in (("x_medicaid","Medicaid only"),("x_google","Google only"),("x_england","England's prescriptions")): add("Protein Tilt",n,P[k],P.tilt)
for k in (2,4): add("Protein Tilt",f"{k} quarters later",x.shift(k),P.tilt)
for k,n in (("out_cottage","Cottage cheese output"),("out_yogurt","Yogurt output"),("out_hp_whey","High-protein whey output"),("out_butter","Butter (comparison)"),("out_dry_whey","Dry whey (comparison)")):
    add("One food at a time",n,x,P[k]); add("One food at a time",n+", 4 quarters later",x.shift(4),P[k])
for k in ("beer","wine","spirits"): add("Alcohol",k.title(),x,P["alc_"+k]); add("Alcohol",k.title()+", steady trend removed",rest(x,t),rest(P["alc_"+k],t))
C = pd.DataFrame(C, columns=["group","check","n","r","p"]).round(4); C.to_csv(PROC/"index_checks.csv", index=False); print(C.to_string())
d = pd.read_csv(PROC/"dairy_monthly.csv", index_col=0, parse_dates=True); y = d.groupby(d.index.year).sum(); f = d[d.index.month<=10].groupby(d[d.index.month<=10].index.year).sum()
print((y.loc[2016:2025,["cottage","yogurt","hp_whey","ice_reg","ice_low","sherbet","butter"]]/1000).round(0).to_string()); print(((f.loc[2026]/f.loc[2025]-1)*100).round(1).to_dict())
