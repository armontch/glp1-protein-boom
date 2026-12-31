"""Second round of the scan (rules in docs/index-plan.md, 2026-12-27) -> data/processed/scan_topics.csv, scan_states.csv, cliff_rx_test.csv, cliff_rx_states.csv"""
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from common import RAW, PROC
from big_scan import load, change
from index_tests import test, holm
from coverage_cliff import gap, change as sales_change, CUT
rng = np.random.default_rng(2031); pd.set_option("display.width",220)
def bh(p): p = np.asarray(p); o = p.argsort(); q = np.empty(len(p)); q[o] = np.minimum(1,(p[o]*len(p)/np.arange(1,len(p)+1))[::-1]).cumsum()*0+np.minimum.accumulate((p[o]*len(p)/np.arange(1,len(p)+1))[::-1])[::-1]; return q
# 1. topics
D, topic, src = load(); goog = [c for c in D if src[c]=="Google"]; D.loc["2026":, goog] = np.nan; O = []
def topics(h,a,b): X = change(D,h,a,b); X = X/X.std(); return pd.DataFrame({t:X[[c for c in X if topic[c]==t]].mean(axis=1) for t in sorted(set(topic[c] for c in D))})
for h in (1,12):
    E, L = topics(h,"2018-01" if h==12 else "2017-02","2023-12"), topics(h,"2024-01","2026-12"); C = list(E)
    for i,x in enumerate(C):
        for y in C[i+1:]:
            if E[[x,y]].dropna().shape[0]<24 or L[[x,y]].dropna().shape[0]<20: continue
            n,r,p = test(E[x],E[y],4000); m,s,q = test(L[x],L[y],4000); O.append(("monthly" if h==1 else "yearly",x,y,n,r,p,m,s,q))
T = pd.DataFrame(O, columns=["change","a","b","n_search","r_search","p_search","n_check","r_check","p_check"]); T["q_search"] = bh(T.p_search); k = T.q_search<.05
T["p_corrected"] = np.nan; T.loc[k,"p_corrected"] = holm(T[k].p_check.values); T["passed"] = (T.p_corrected<.05)&(np.sign(T.r_search)==np.sign(T.r_check)); T = T.sort_values("p_search"); T.round(4).to_csv(PROC/"scan_topics.csv", index=False)
print(len(T),"topic pairs;",int((T.p_search<.05).sum()),"under 5%;",int(k.sum()),"reached the check;",int(T.passed.sum()),"passed"); print(T.head(22).round(3).to_string())
# 2. states
ab = pd.read_csv(PROC/"cdc_states.csv", index_col=0); g = pd.read_csv(RAW/"proxies/google_states.csv", index_col=0); g6 = pd.read_csv(RAW/"proxies/google_states_2026.csv", index_col=0); med = pd.read_csv(PROC/"glp1_medicaid_states.csv")
N = {"Alabama":"AL","Alaska":"AK","Arizona":"AZ","Arkansas":"AR","California":"CA","Colorado":"CO","Connecticut":"CT","Delaware":"DE","District of Columbia":"DC","Florida":"FL","Georgia":"GA","Hawaii":"HI","Idaho":"ID","Illinois":"IL","Indiana":"IN","Iowa":"IA","Kansas":"KS","Kentucky":"KY","Louisiana":"LA","Maine":"ME","Maryland":"MD","Massachusetts":"MA","Michigan":"MI","Minnesota":"MN","Mississippi":"MS","Missouri":"MO","Montana":"MT","Nebraska":"NE","Nevada":"NV","New Hampshire":"NH","New Jersey":"NJ","New Mexico":"NM","New York":"NY","North Carolina":"NC","North Dakota":"ND","Ohio":"OH","Oklahoma":"OK","Oregon":"OR","Pennsylvania":"PA","Rhode Island":"RI","South Carolina":"SC","South Dakota":"SD","Tennessee":"TN","Texas":"TX","Utah":"UT","Vermont":"VT","Virginia":"VA","Washington":"WA","West Virginia":"WV","Wisconsin":"WI","Wyoming":"WY"}
for d in (ab,g,g6): d.index = [N.get(x,x) for x in d.index]
S = pd.DataFrame(index=sorted(N.values())); lv = lambda x: np.log(x.replace(0,np.nan)); wo = lambda y,x: (lambda z: y-np.polyval(np.polyfit(z.iloc[:,0],z.iloc[:,1],1),x))(pd.concat([x,y],axis=1).dropna())
S["GLP-1 searches 2025"] = lv(g.glp1_2025); S["Protein searches 2025"] = lv(g.protein_2025); S["Treat searches 2025"] = lv(g.treat_2025); S["Peptide searches 2024"] = lv(g6.peptides_2024); S["Whey searches 2024"] = lv(g6.whey_2024)
S["Obesity 2025"] = ab.obese_2025; S["Drinking 2025"] = ab.drink_2025
o0, d0 = ab[["obese_2021","obese_2022"]].mean(axis=1), ab[["drink_2021","drink_2022"]].mean(axis=1); S["Change in obesity since 2021-22"] = wo(ab.obese_2025-o0,o0); S["Change in drinking since 2021-22"] = wo(ab.drink_2025-d0,d0)
pc, tc = lv(g.protein_2018_19), lv(g.treat_2018_19); S["Change in protein searches since 2018-19"] = wo(lv(g.protein_2025)-pc,pc); S["Change in treat searches since 2018-19"] = wo(lv(g.treat_2025)-tc,tc)
y = med[med.state!="XX"].groupby(["state","year"]).total.sum().unstack(); m0 = lv(y[2022]); S["Growth in Medicaid GLP-1 use 2022-25"] = lv(y[2025])-m0
for c,n in (("445","Food store sales growth 2025"),("446","Health store sales growth 2025")): 
    from coverage_cliff import sales; S[n] = sales(c)[[f"2025-{i:02d}" for i in range(1,13)]].mean(axis=1)
SKIP = [("Obesity 2025","Change in obesity since 2021-22"),("Drinking 2025","Change in drinking since 2021-22"),("Protein searches 2025","Change in protein searches since 2018-19"),("Treat searches 2025","Change in treat searches since 2018-19")]
O = []; C = list(S)
for i,x in enumerate(C):
    for w in C[i+1:]:
        if (x,w) in SKIP: continue
        z = S[[x,w]].dropna(); a = z[x].rank().values; b = z[w].rank().values; r = np.corrcoef(z[x],z[w])[0,1]; rk = np.corrcoef(a,b)[0,1]; X = (z[x]-z[x].mean()).values; Y = (z[w]-z[w].mean()).values
        I = rng.random((10000,len(z))).argsort(axis=1); s = (X[I]*Y).sum(1)/np.sqrt((X**2).sum()*(Y**2).sum()); jk = [np.corrcoef(np.delete(X,j),np.delete(Y,j))[0,1] for j in range(len(z))]
        O.append((x,w,len(z),r,rk,min(jk,key=abs),(1+(abs(s)>=abs(r)).sum())/10001))
Q = pd.DataFrame(O, columns=["a","b","states","r","r_rank","weakest_dropping_one","p"]); Q["q"] = bh(Q.p); Q["lead"] = Q.q<.05; Q = Q.sort_values("p"); Q.round(4).to_csv(PROC/"scan_states.csv", index=False); S.round(4).to_csv(PROC/"scan_states_data.csv", index_label="state")
print(len(Q),"state pairs;",int((Q.p<.05).sum()),"under 5%;",int(Q.lead.sum()),"leads"); print(Q.head(26).round(4).to_string())
# 3. test K
p = med[~med.state.isin(["XX","NC"])].copy(); p["q"] = p.year.astype(str)+"Q"+p.quarter.astype(str); p = p.pivot_table(index="state",columns="q",values="total",aggfunc="sum"); f = lambda a,b: np.log(p[b].replace(0,np.nan)/p[a].replace(0,np.nan)).dropna()
s = f("2025Q4","2026Q2"); K = [dict(check="Test K: Q4 2025 to Q2 2026",**gap(s))]+[dict(check="without "+c,**gap(s.drop(c),[x for x in CUT if x!=c])) for c in CUT]+[dict(check="a year earlier: Q4 2024 to Q2 2025",**gap(f("2024Q4","2025Q2")))]
K = pd.DataFrame(K); K["pct_cut"] = 100*(np.exp(K.cut_mean)-1); K["pct_other"] = 100*(np.exp(K.other_mean)-1); K.round(5).to_csv(PROC/"cliff_rx_test.csv", index=False); print(K.round(4).to_string()); s.round(4).to_csv(PROC/"cliff_rx_states.csv", header=["log_change"]); print(s.sort_values().head(9).round(2).to_dict(), s.sort_values().tail(3).round(2).to_dict())
