"""H5: regular (non-sale) shelf prices from archived pages vs WPC80 cost."""
import csv, html, re
import pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import RAW, PROC, OUT
rows=[]
for f in sorted((RAW/"retail").glob("*.html")):
    n,d=f.stem.rsplit("_",1); t=html.unescape(f.read_text(encoding="utf8",errors="ignore"))
    if n=="legion_whey":
        m=re.search(r'"_price":\[([^\]]*)\]',t); c=[float(x) for x in re.findall(r"[\d.]+",m[1])] if m else []
        c=[x for x in c if 45<=x<=75]            # 30-serving tub; other sizes fall outside this band
        if c: rows.append((n,d,max(c)))           # highest = regular price, lower = discount/subscription
    if n=="truenutrition_wpc":
        m=re.search(r'"name":"Whey Protein Concentrate \(1lb\.\)".{0,200}?"price":(\d+)',t)
        if m: rows.append((n,d,int(m[1])/100))
r=pd.DataFrame(rows,columns=["product","date","price"]); r["date"]=pd.to_datetime(r.date); r.to_csv(PROC/"retail_prices.csv",index=False)
if __name__=="__main__":
    for n,g in r.groupby("product"): g=g.set_index("date").price; print(n,len(g),"\n",g[g.diff().ne(0)].to_dict())
    q=pd.read_csv(PROC/"wpc80_quotes.csv"); q.index=pd.to_datetime(q.date); mid=(q.low_usd_lb+q.high_usd_lb)/2
    f,x=plt.subplots(figsize=(8,4.4)); T=r[r["product"]=="truenutrition_wpc"].set_index("date").price
    A=pd.read_csv(PROC/"on_5lb_amazon_prices.csv",index_col=0,parse_dates=True).one_time_price_usd/5
    x.plot(T,color="#2a6fbb",marker="o",ms=4,lw=2); x.plot(A,color="#3b8f5a",marker="o",ms=4,lw=2); [x.plot(mid[k],color="#d9722e",marker="o",ms=3,lw=2) for k in (q.index.year==2023,q.index.year>=2025)]; x.set_ylim(0,24); x.set_ylabel("$ per lb")
    x.text(pd.Timestamp("2023-01-01"),13.6,"Retail: True Nutrition concentrate, 1 lb",color="#2a6fbb"); x.text(pd.Timestamp("2023-06-01"),21.5,"Retail: Optimum Nutrition 5 lb, Amazon, per lb of powder",color="#3b8f5a"); x.text(pd.Timestamp("2023-10-01"),2.4,"Ingredient: WPC80 quotes (none found for 2024)",color="#d9722e")
    x.set_title("H5: retail prices rose late and have not followed whey back down",loc="left",fontweight="bold"); x.spines[["top","right"]].set_visible(False)
    f.text(.01,.01,"Source: Internet Archive copies of truenutrition.com and amazon.com; USDA Dairy Market News and trade press. Lines join sparse observations.",fontsize=7.5); f.tight_layout(rect=(0,.04,1,1)); f.savefig(OUT/"h5_passthrough.png",dpi=150)
