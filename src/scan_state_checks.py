"""Checks on the state leads (docs/index-plan.md) -> data/processed/scan_state_checks.csv"""
import numpy as np, pandas as pd, xlrd
from common import RAW, PROC, save
rng = np.random.default_rng(2032); S = pd.read_csv(PROC/"scan_states_data.csv", index_col=0)
f = next((x for y in (2024,2023) if (x:=save(f"https://www2.census.gov/programs-surveys/saipe/datasets/{y}/{y}-state-and-county/est{y%100}all.xls", f"census/saipe_{y}.xls"))), None); b = xlrd.open_workbook(f).sheet_by_index(0)
h = next(i for i in range(8) if "Postal Code" in b.row_values(i)); H = b.row_values(h); ic = next(i for i,c in enumerate(H) if str(c).startswith("Median Household Income")); inc = {r[H.index("Postal Code")]:float(r[ic]) for r in (b.row_values(i) for i in range(h+1,b.nrows)) if str(r[1]).strip() in ("000","0","0.0")}
S["income"] = np.log(pd.Series(inc)); print(f.name, len(inc), "states; missing", S.index[S.income.isna()].tolist())
SOUTH = "AL AR DE DC FL GA KY LA MD MS NC OK SC TN TX VA WV".split()
def p(x,y,N=20000): x=x-x.mean(); y=y-y.mean(); d=np.sqrt((x@x)*(y@y)); r=x@y/d; s=x[rng.random((N,len(x))).argsort(1)]@y/d; return r,(1+(abs(s)>=abs(r)).sum())/(N+1)
res = lambda v,m: v-np.polyval(np.polyfit(m,v,1),m); O = []
g6 = pd.read_csv(RAW/"proxies/google_states_2026.csv", index_col=0); import scan_names; g6.index=[scan_names.N[x] for x in g6.index]; c = pd.read_csv(PROC/"cdc_states.csv", index_col=0); c = c[c.index.isin(scan_names.N)]; c.index=[scan_names.N[x] for x in c.index]
A = dict(ob19=c.obese_2019, dr19=c.drink_2019, g26=np.log(g6.glp1_2026.replace(0,np.nan)), p26=np.log(g6.peptides_2026.replace(0,np.nan)), w26=np.log(g6.whey_2026.replace(0,np.nan)))
for x,y,alt in (("Whey searches 2024","Obesity 2025",("whey 2026, obesity 2025","w26",None)),("GLP-1 searches 2025","Peptide searches 2024",("both in 2026","g26","p26")),("Obesity 2025","Drinking 2025",("both in 2019","ob19","dr19"))):
    z = S[[x,y,"income"]].dropna(); X, Y = z[x].values, z[y].values; O.append((x,y,"as it is",len(z),*p(X,Y)))
    O.append((x,y,"income removed",len(z),*p(res(X,z.income.values),res(Y,z.income.values)))); q = z[~z.index.isin(SOUTH)]; O.append((x,y,"without the South",len(q),*p(q[x].values,q[y].values)))
    k = ((X-X.mean())*(Y-Y.mean())*np.sign(np.corrcoef(X,Y)[0,1])).argsort()[:-5]; O.append((x,y,"without the 5 most helpful states",len(k),*p(X[k],Y[k])))
    n,a,d = alt; w = pd.concat([A[a], A[d] if d else S[y]],axis=1).dropna(); O.append((x,y,"other year: "+n,len(w),*p(w.iloc[:,0].values,w.iloc[:,1].values)))
O = pd.DataFrame(O, columns=["a","b","check","states","r","p"]).round(4); O.to_csv(PROC/"scan_state_checks.csv", index=False); print(O.to_string())
for v in ("Whey searches 2024","Obesity 2025","GLP-1 searches 2025","Peptide searches 2024"): print(v, S[v].dropna().sort_values().index[:6].tolist(), S[v].dropna().sort_values().index[-6:].tolist())
