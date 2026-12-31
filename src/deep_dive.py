"""Second-round research: hand-collected tables (with sources), tests and charts. Writes data/processed/dd_*.csv and outputs/dd_*.png"""
import io
import numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import PROC, OUT
R = lambda n: pd.read_csv(PROC/n, index_col=0, parse_dates=True)
def table(name, txt): d = pd.read_csv(io.StringIO(txt.strip()), sep="|"); d.to_csv(PROC/f"dd_{name}.csv", index=False); return d
LB = 2.20462
cap = table("capacity", """company|site|grade|new_m_lb_per_year|start|status|source
Hilmar|Dodge City KS|whey protein, grade not stated||2025-03|open|Mordor Intelligence 2026-12-10
FrieslandCampina|Wisconsin Whey Protein WI|WPI|13|2026-02|due early 2026; completion not confirmed|DairyReporter 2026-01-16
FrieslandCampina|Borculo NL|WPI (doubled)||2026-03|open|Dairy News 2026-10-14
Actus Nutrition|Fond du Lac WI|whey powder, grade not stated|40|2026-08|open|Nutraceuticals World 2026-12-08
Leprino|Lubbock TX|microparticulated WPC80, uses bought-in whey solids|20|2026-10|open|FoodNavigator 2026-11-16
Arla|Videbaek DK|milk and whey protein||2027-01|test production|DairyReporter 2026-01-16
Glanbia joint venture|Clovis NM|WPI|10|2027|planned|DairyReporter 2026-01-16
Tirlan|Ballyragget IE|clear whey, EUR 126m||2027-06|planned|Nutraceuticals World 2026-12-08
FrieslandCampina|three Dutch sites|WPC80 and other, over 90m||2028|planned|Dairy News 2026-10-14
Arla|Felinfach UK|WPI, EUR 95m||2029-09|planned|Supplement Factory 2026-11-27
Saputo|Ripon WI|WPC80 +35%, over CA$180m|||not stated|FoodNavigator 2026-06-30
DMK|Edewecht DE|WPC80|15.4||building|FoodNavigator 2026-06-30 (7,000 tonnes)""")
costco = table("costco_prices", """date|product|channel|kind|price_usd|source
2024-08-13|Optimum Nutrition 5.64 lb|online|sale|55.99|slickdeals.net/f/17688879
2025-12-22|Optimum Nutrition 5.64 lb|warehouse|regular|64.99|slickdeals.net/f/18965932 (49.99 after 15 off)
2025-12-22|Optimum Nutrition 5.64 lb|warehouse|sale|49.99|slickdeals.net/f/18965932
2026-11-29|Optimum Nutrition 5.64 lb|warehouse|regular|84.99|costcodrops.com/blog/costco-protein-powder-worth-it
2026-12-21|Optimum Nutrition 5.64 lb|warehouse|sale|65.99|costcodrops.com/blog/costco-supplement-deals-december-2026-january-2027
2024-07-01|Kirkland 5.4 lb|warehouse|regular|47.99|best-proteinpowder.com (secondhand)
2026-01-01|Kirkland 5.4 lb|warehouse|regular|49.99|best-proteinpowder.com (shopper post)
2026-12-20|Kirkland 5.4 lb|warehouse|regular|64.99|costcodrops.com""")
shelf = table("shelf_prices_nov_dec_2026", """product|retailer|price_usd|protein_g|kind|date
Optimum Nutrition Gold Standard|Costco (holiday sale)|65.99|1920|sale|2026-12-21
Kirkland Signature|Costco|64.99|1750|regular|2026-12-20
Levels|Costco|74.99|1920|regular|2026-11-29
Optimum Nutrition Gold Standard|Costco|84.99|1920|regular|2026-11-29
Ascent|Costco|69.99|1550|regular|2026-11-29
Ghost|Costco|59.99|1250|regular|2026-11-29
Optimum Nutrition Gold Standard|Amazon|105.99|1776|regular|2026-11-30
Optimum Nutrition Gold Standard|Walmart|114.99|1776|regular|2026-11-30
Optimum Nutrition Gold Standard|Vitamin Shoppe|124.99|1776|regular|2026-11-30
Dymatize ISO100|Amazon|132.21|1775|regular|2026-11-30""")
shelf["usd_per_100g"] = (shelf.price_usd/shelf.protein_g*100).round(2); shelf.to_csv(PROC/"dd_shelf_prices_nov_dec_2026.csv", index=False)
peer = table("peer_volume_price", """brand|quarter|volume_pct|price_pct|source
Optimum Nutrition|Jul-Sep 2026|0.8|26.1|Glanbia Q3 2026 statement
Glanbia all brands|Jul-Sep 2026|-4.7|24.5|Glanbia Q3 2026 presentation
Dymatize|Jan-Mar 2026|-6.8|4.9|BellRing Q2 FY26 release
Dymatize|Apr-Jun 2026|6.0|20.7|BellRing Q3 FY26 release
Dymatize|Jul-Sep 2026|-14.6|18.2|BellRing Q4 FY26 release""")
table("deals", """date|deal|headline_value|sales|note|source
2025-04|Selkirk bid for Myprotein, rejected|up to GBP 600m||rejected as undervaluing the business|MarketScreener
2026-03|Danone to buy Huel|EUR 1bn||multiple not found|search result only, not opened
2026-12-03|Hershey to buy BUILT|USD 2.8bn plus up to 0.4bn|about USD 500m in 2026, +17%|about USD 2.3bn after tax benefits|Hershey release, SEC
2026-12-23|Actus Nutrition continuation fund|USD 2.1bn fund|about USD 3bn|fund size, not a company valuation|Nutrition Insight""")
m = pd.DataFrame({"year":range(2014,2024),"ebita_margin_pct":[12.0,14.7,16.1,15.1,14.7,10.7,8.0,11.1,11.2,14.2]})
m["source"] = ["Farmers Journal (rounded)"]*2+["Glanbia FY17 presentation"]*2+["Glanbia FY18, FY19 results"]*2+["Glanbia annual report 2020"]+["Glanbia annual report 2022"]*2+["Glanbia FY23 results"]; m.to_csv(PROC/"dd_glanbia_margin_long.csv", index=False)
# --- prices and US use
eu = R("trade_eu_monthly.csv").exp_eur_t
w, t = R("whey_monthly.csv"), R("trade_us_monthly.csv")
u = pd.DataFrame({"prod":w.wpc50_89_prod+w.wpi_prod,"stock_change":(w.wpc50_89_stocks+w.wpi_stocks).diff(),"exports":t.hp_whey_exp_kg*LB/1000,"imports":t.hp_whey_imp_kg*LB/1000}).dropna()/1000
u["us_use"] = u["prod"]-u.stock_change-u.exports+u.imports; u.round(2).to_csv(PROC/"dd_us_use_monthly.csv")
y = u[u.index.month<=9].groupby(u[u.index.month<=9].index.year).sum(); y = y[y.index>=2023]; print("Jan-Sep, M lb\n", y.round(0), "\n", (y.pct_change()*100).round(1))
a25 = y.exports[2026]/(1-.166); alt = y.us_use[2026]/(y.us_use[2025]+y.exports[2025]-a25)-1; print("2026 US-use growth if exports fell 16.6%% (USDEC, adjusted): %.1f%%" % (alt*100))
g = (y.us_use[2026]-y.us_use[2024])/9*12; new = .08*268; print("US use up %.0fM lb/yr since 2024; new GLP-1 users about %.0fM; needed per user %.1f lb = %.0f scoops; if only 30%% buy more, %.0f scoops" % (g,new,g/new,g/new*453.6/31,g/new*453.6/31/.3))
print("sized US projects: %.0fM lb = %.0f%% of 2025 output" % (83, 83/(u["prod"]["2025"].sum())*100))
tub = 74*24/.80/453.6; print("WPC80-equivalent in a 5 lb tub: %.1f lb; ingredient cost at 5.80, 12.75, 6.25: " % tub, [round(tub*p) for p in (5.8,12.75,6.25)])
ev = (237.6*18.49*1.0691+704); e12 = 499.1-241.3+275.4; print("Glanbia EV $%.0fm, trailing EBITDA %.1f, EV/EBITDA %.1f" % (ev,e12,ev/e12))
# --- share reactions: move beyond what the market move explains (beta from the prior 250 days)
px = R("universe_daily.csv"); px = px[px.index.day_of_week<5]; r = px.ffill(limit=5).pct_change(fill_method=None); out=[]
for n,b,d,l in [("glanbia","stoxx600","2025-02-26","2025 profit warning on whey costs"),("glanbia","stoxx600","2025-08-13","Half-year results 2025"),("glanbia","stoxx600","2026-08-06","Guidance raised"),("glanbia","stoxx600","2026-09-17","Bank of America: sell on whey reversal"),("glanbia","stoxx600","2026-11-04","Guidance raised again"),("glanbia","stoxx600","2026-11-06","Morgan Stanley downgrade"),("glanbia","stoxx600","2026-11-23","Kirkland and hedging worries"),("bellring","sp500","2026-05-05","BellRing cuts guidance"),("bellring","sp500","2026-11-18","BellRing FY27 outlook"),("thg_myprotein","stoxx600","2026-10-15","THG (Myprotein): cheaper whey, upgrade")]:
    s = px[n].dropna(); i = s.index.get_loc(pd.Timestamp(d)); pre = r.loc[:s.index[i-6],[n,b]].dropna().tail(250); beta = pre[n].cov(pre[b])/pre[b].var()
    bs = px[b].reindex(s.index).ffill(); move = (s.iloc[i]/s.iloc[i-1]-1)*100; out.append((n,d,l,round(move,1),round(move-beta*(bs.iloc[i]/bs.iloc[i-1]-1)*100,1)))
v = pd.DataFrame(out,columns=["company","date","event","move_pct","move_vs_market_pct"]); v.to_csv(PROC/"dd_share_reactions.csv",index=False); print(v.to_string(index=False))
# --- charts
plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,"axes.titleweight":"bold","axes.titlelocation":"left"}); B,O,G="#2a6fbb","#d9722e","#8a8f98"
def fin(f,n,s): f.text(.01,.01,"Source: "+s,fontsize=7.5,color="#555"); f.tight_layout(rect=(0,.04,1,1)); f.savefig(OUT/n,dpi=150); plt.close(f)
f,x=plt.subplots(figsize=(9,4.3)); e3=eu.rolling(3).mean()/1000; x.plot(e3,color=B,lw=2); x.set_ylim(0,25); x.set_ylabel("EUR thousand per tonne"); x.set_title("High-protein whey has boomed and fallen three times since 2010")
for d0,txt,dy in (("2012-12-01","late 2012",1),("2016-03-01","-43%",-1.8),("2017-07-01","mid-2017",1),("2018-06-01","-38%",-1.8),("2022-08-01","Aug 2022",1),("2023-09-01","-49%",-1.8)): x.text(pd.Timestamp(d0),e3[d0]+dy,txt,ha="center",fontsize=8.5)
x.text(pd.Timestamp("2026-08-01"),23,"Oct 2026: still\nrising in EU data",ha="right",fontsize=8.5); fin(f,"dd_whey_price_cycles.png","Eurostat, EU exports of whey protein over 80% (HS 350220), value / weight, 3-month average. Lags spot prices.")
for a,b in (("2012-12-01","2016-03-01"),("2017-07-01","2018-06-01"),("2022-08-01","2023-09-01")): print(a,b,"%.0f%%"%((e3[b]/e3[a]-1)*100))
print("troughs/peaks", {k:str(e3[k:j].idxmin().date()) for k,j in (("2013","2016"),("2017-08","2019"),("2022-09","2024"))}, {k:str(e3[k:j].idxmax().date()) for k,j in (("2011","2014"),("2016","2018"),("2021","2023"))})
f,x=plt.subplots(figsize=(8,4.2)); k=np.arange(len(y)); x.bar(k-.2,y.us_use,.38,color=B); x.bar(k+.2,y.exports,.38,color=O); x.set_xticks(k,y.index)
for i,c in enumerate(y.index): x.text(i-.2,y.us_use[c]+4,f"{y.us_use[c]:.0f}",ha="center",fontsize=9); x.text(i+.2,y.exports[c]+4,f"{y.exports[c]:.0f}",ha="center",fontsize=9)
x.legend(["US use","Exports"],frameon=False,loc="upper left"); x.set_ylim(0,420); x.set_ylabel("Million lb, January to September"); x.set_title("US buyers kept more high-protein whey at home in 2026"); fin(f,"dd_us_use_vs_exports.png","USDA NASS; US Census via UN Comtrade. Raw exports for Mar 2024-May 2026 include some misclassified product.")
f,x=plt.subplots(figsize=(9,4.8)); z=shelf.sort_values("usd_per_100g",ascending=False); x.barh(range(len(z)),z.usd_per_100g,color=[B if "Optimum" in q else G for q in z["product"]],height=.7); x.set_yticks(range(len(z)),[f"{p.replace(' Gold Standard','').replace(' Signature','')}, {q}" for p,q in zip(z["product"],z.retailer)])
for i,q in enumerate(z.usd_per_100g): x.text(q+.08,i,f"${q:.2f}",va="center",fontsize=9)
x.set_xlabel("$ per 100 g of protein"); x.set_title("Optimum Nutrition costs far more outside Costco"); fin(f,"dd_shelf_prices.png","CostcoDrops price checks, Nov 29 to Dec 21, 2026. Blue = Optimum Nutrition.")
f,x=plt.subplots(figsize=(8,4.3)); z=v.iloc[::-1]; x.barh(range(len(z)),z.move_vs_market_pct,color=[B if q>0 else O for q in z.move_vs_market_pct],height=.7); x.axvline(0,color="#444",lw=.8); x.set_yticks(range(len(z)),[f"{l} ({d[2:7]})" for l,d in zip(z.event,z.date)],fontsize=8.5)
for i,q in enumerate(z.move_vs_market_pct): x.text(q+(1 if q>0 else -1),i,f"{q:+.0f}%",va="center",ha="left" if q>0 else "right",fontsize=8.5)
x.set_xlim(-50,34); x.set_xlabel("One-day share move beyond the market's, %"); x.set_title("Whey and earnings news moves these shares sharply"); fin(f,"dd_share_reactions.png","Yahoo Finance; our calculation. Unlabelled company names are Glanbia.")
