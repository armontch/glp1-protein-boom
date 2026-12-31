"""One chart per hypothesis, from data/processed."""
import pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import PROC, OUT
R = lambda n: pd.read_csv(PROC/n, index_col=0, parse_dates=True)
plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,"axes.titleweight":"bold","axes.titlelocation":"left"})
B,O,G = "#2a6fbb","#d9722e","#8a8f98"
w,a,p34 = R("whey_monthly.csv")/1000, R("alcohol_monthly.csv")/1e6, R("wpc34_monthly.csv").iloc[:,0]
def out(f,n,src): f.text(.01,.01,"Source: "+src,fontsize=7.5,color="#555"); f.tight_layout(rect=(0,.04,1,1)); f.savefig(OUT/n,dpi=150); plt.close(f)
use = pd.DataFrame({"hp":.8*(w.wpc50_89_prod-w.wpc50_89_stocks.diff())+.9*(w.wpi_prod-w.wpi_stocks.diff()),"dw":w.dry_whey_prod-w.dry_whey_stocks.diff()}).rolling(12).sum().dropna()
use = use/use.loc["2021-12"].iloc[0]*100
f,x=plt.subplots(figsize=(8,4.2)); x.plot(use.hp,color=B,lw=2); x.plot(use.dw,color=G,lw=2); x.set_title("H1: high-protein whey use grew while ordinary dry whey did not"); x.set_ylabel("Implied use, trailing 12 months (2021 = 100)")
x.text(use.index[-1],use.hp.iloc[-1]," High-protein",color=B,va="center"); x.text(use.index[-1],use.dw.iloc[-1]," Dry whey",color=G,va="center"); x.margins(x=.13); out(f,"h1_protein_use.png","USDA NASS Dairy Products. Production minus stock change; includes exports.")
s=a.rolling(12,min_periods=11).mean().dropna().loc["2015":]; s=s/s.loc["2019-12"].iloc[0]*100
f,x=plt.subplots(figsize=(8,4.2))
for k,c in zip(("beer","spirits","wine"),(O,B,G)): x.plot(s[k],color=c,lw=2); x.text(s.index[-1],s[k].iloc[-1]," "+k.title(),color=c,va="center")
x.axvline(pd.Timestamp("2024-02-01"),color="k",ls=":",lw=1); x.text(pd.Timestamp("2024-03-01"),x.get_ylim()[1]*.99,"Early 2024: about 3%\nof adults on GLP-1s",fontsize=8,va="top")
x.set_title("H2: alcohol was already falling before GLP-1s were common"); x.set_ylabel("Taxable volume, trailing 12 months (2019 = 100)"); x.margins(x=.09); out(f,"h2_alcohol.png","TTB national reports to Sep 2026 (some spirits removals under review); Gallup 2026.")
q=pd.read_csv(PROC/"wpc80_quotes.csv"); q.index=pd.to_datetime(q.date); mid=(q.low_usd_lb+q.high_usd_lb)/2
f,(x,y)=plt.subplots(2,1,figsize=(8,6),sharex=True); [x.errorbar(q[k].index,mid[k],yerr=((q.high_usd_lb-q.low_usd_lb)/2)[k],color=O,marker="o",ms=3,lw=1.3,capsize=1.5) for k in (q.index.year==2023,q.index.year>=2025)]; x.plot(p34,color=G,lw=2)
x.set_title("H3: WPC80 price has roughly halved as stocks built up"); x.set_ylabel("$ per lb"); x.text(pd.Timestamp("2025-05-01"),9.5,"WPC80 quotes",color=O); x.text(pd.Timestamp("2022-02-01"),2.6,"WPC34 monthly average",color=G)
y.plot(w.wpc50_89_stocks["2023":],color=B,lw=2); y.set_ylabel("WPC 50-89.9% stocks, M lb"); y.set_ylim(0); out(f,"h3_whey_price_stocks.png","USDA Dairy Market News and NASS; Jul 2023 and Oct-Nov 2025 WPC80 from trade press; no 2024 quotes..")
d=pd.read_csv(PROC/"products_classified.csv",parse_dates=["added"]); d=d[d.has_text&(d.main!="none found")&(d.added>="2020")]
d["period"]=pd.cut(d.added.dt.year,[2019,2022,2024,2025,2026],labels=["2020-22","2023-24","2025","2026"])
f,ax=plt.subplots(1,2,figsize=(9,4),sharey=True)
for x,(c,g) in zip(ax,d.groupby("cat")):
    z=g.groupby("period",observed=False).any_whey.agg(["mean","size"]); se=1.96*(z["mean"]*(1-z["mean"])/z["size"])**.5*100
    x.bar(z.index.astype(str),z["mean"]*100,yerr=se,color=B,capsize=4); x.set_title(c.replace("-"," ").capitalize()); x.set_xticks(range(4),[f"{i}\nn={n}" for i,n in zip(z.index,z["size"])])
ax[0].set_ylabel("% of products containing any whey"); f.suptitle("H4: no clear move away from whey in this sample",fontweight="bold",x=.02,ha="left"); out(f,"h4_whey_share.png","Open Food Facts, US. Year = date added to database, not launch date. Bars show 95% ranges.")
print("ok")
