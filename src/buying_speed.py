"""Lead analysis: does whey cost reach Myprotein (THG) before Glanbia? Then Glanbia 2027 scenarios for the pitch."""
import io
import pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import PROC, OUT
# --- 1. Half-year margins. H2 = full year minus H1. GBP m for THG Nutrition, USD m for Glanbia Performance Nutrition (PN)
T = pd.read_csv(io.StringIO("""half,rev,ebitda,source
H1 22,332.1,27.4,THG H1 2023 presentation
H2 22,330.6,24.3,FY23 results (662.7; 51.7) less H1
H1 23,340.7,47.1,THG H1 2023 presentation
H2 23,317.2,41.8,FY23 results (657.9; 88.9) less H1
H1 24,300.3,19.6,THG H1 2024 presentation
H2 24,280.0,14.8,FY25 results comparative (580.3; 34.4) less H1
H1 25,303.6,12.0,THG H1 2025 presentation (includes Claremont)
H2 25,305.5,16.8,FY25 results (609.1; 28.8) less H1
H1 26,328.5,26.0,THG H1 2026 presentation"""))
T["thg_margin"] = T.ebitda/T.rev*100
g = pd.read_csv(PROC/"glanbia_pn_margin.csv").set_index("period").eval("m=pn_ebitda_usd_m/pn_revenue_usd_m*100").m
T["glanbia_margin"] = T.half.map(g)
eu = pd.read_csv(PROC/"trade_eu_monthly.csv", index_col=0, parse_dates=True).exp_eur_t
T["eu_whey_eur_t"] = [eu["20%s"%h[3:]][lambda s: (s.index.month<=6)==(h[1]=="1")].mean() for h in T.half]
T["thg_change"], T["glanbia_change"] = T.thg_margin.diff(), T.glanbia_margin.diff()
T.loc[T.half=="H1 23","glanbia_change"] = g["H1 23"]-g["FY22"]      # Glanbia's 2022 is only available as a full year
T.round(1).to_csv(PROC/"buying_speed_margins.csv", index=False); print(T.drop(columns=["source","rev","ebitda"]).round(1).to_string(index=False)); print("Glanbia FY22", round(g["FY22"],1))
e22, r22 = 82.3*1.093, 794.1*1.093
print("Glanbia EBITA margin: H1 22 10.4, H2 22 ~%.1f, H1 23 12.1, H2 23 %.1f" % ((191.9-e22)/(1712.5-r22)*100, (255.4-107.8)/906.7*100))
# --- 2. Share prices
p = pd.read_csv(PROC/"buyer_prices_daily.csv", index_col=0, parse_dates=True).ffill()
for a in ("2026-09-10","2026-11-04"): print("since",a,((p.iloc[-1]/p[:a].iloc[-1]-1)*100).round(0).to_dict())
q = pd.read_csv(PROC/"universe_daily.csv", index_col=0, parse_dates=True); PX = p.glanbia.dropna().iloc[-1]; FX = q.eurusd.dropna().iloc[-1]; print("price",PX,p.glanbia.dropna().index[-1].date(),"fx",FX)
# --- 3. Glanbia 2027 scenarios. EPS = 2026 guide midpoint + change in segment EBITDA after 15% tax, per share
EPS26, SH, TAX = 134.93*1.23, 237.6, .15
REV26 = 1801.1*(1+.165-.09); M26, DN26 = .133, 177.5; PN26 = REV26*M26
print("2026 base: PN rev %.0f, EBITDA %.0f, EPS %.1fc, P/E %.1f" % (REV26,PN26,EPS26,PX*FX*100/EPS26))
S = pd.DataFrame([("Recovery",.06,.155,160,13.5),("Middle",.04,.1425,155,12),("Squeeze",-.05,.115,150,10)], columns=["case","pn_growth","pn_margin","dn_ebitda","pe"])
S["pn_ebitda"] = REV26*(1+S.pn_growth)*S.pn_margin
S["eps_usc"] = EPS26 + (S.pn_ebitda-PN26+S.dn_ebitda-DN26)*(1-TAX)/SH*100
S["value_eur"] = S.eps_usc*S.pe/100/FX; S["vs_price_pct"] = (S.value_eur/PX-1)*100
S["value_same_pe"] = S.eps_usc*(PX*FX*100/EPS26)/100/FX
S.round(4).to_csv(PROC/"glanbia_scenarios.csv", index=False); print(S.round(2).to_string(index=False))
u, d = S.value_eur[0]-PX, PX-S.value_eur[2]; print("upside/downside %.2f; if only Recovery or Squeeze, break-even chance of Recovery %.0f%%" % (u/d, d/(u+d)*100))
be = (PN26+DN26-155)/(REV26*1.04); print("PN margin that keeps EPS flat in 2027 (sales +4%%, DN $155m): %.1f%%" % (be*100))
sw = lambda m,k: (EPS26+(REV26*1.04*m-PN26+155-DN26)*.85/SH*100)*k/100/FX
W = pd.DataFrame({f"{k}x":[sw(m,k) for m in (.115,.125,.135,.145,.155)] for k in (10,12,13.5)}, index=["11.5%","12.5%","13.5%","14.5%","15.5%"]); W.round(1).to_csv(PROC/"glanbia_sensitivity.csv"); print(W.round(1))
# --- charts
plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,"axes.titleweight":"bold","axes.titlelocation":"left"}); B,O,G="#2a6fbb","#d9722e","#8a8f98"
f,(x,y) = plt.subplots(2,1,figsize=(9,6.4),sharex=True,height_ratios=[1,1.7]); k = range(len(T))
x.plot(k,T.eu_whey_eur_t/1000,color=G,lw=2,marker="o"); x.set_ylim(0,18); x.set_ylabel("EUR thousand\nper tonne"); x.set_title("Myprotein's margin turned before Glanbia's, both up and down"); x.text(0,15.5,"High-protein whey, EU export value",color="#444")
y.plot(k,T.thg_margin,color=O,lw=2,marker="o"); y.plot(k[2:],T.glanbia_margin[2:],color=B,lw=2,marker="o"); y.plot([.5],[g["FY22"]],color=B,marker="o",ls=""); y.plot([.5,2],[g["FY22"],g["H1 23"]],color=B,lw=1.5,ls=":")
y.set_ylim(0,20); y.set_ylabel("EBITDA margin, %"); y.set_xticks(k,T.half)
y.text(.5,g["FY22"]+.9,"Glanbia brands\n(2022 is a full year)",ha="center",color="#333"); y.text(4.15,T.thg_margin[4]+.8,"Myprotein (THG Nutrition)",color="#333")
for i,v,dy in ((2,T.thg_margin[2],-1.9),(4,T.thg_margin[4],-1.7),(3,T.glanbia_margin[3],.8),(6,T.glanbia_margin[6],.9)): y.text(i,v+dy,f"{v:.1f}%",ha="center",fontsize=9)
f.text(.01,.01,"Source: THG and Glanbia results (H2 = full year minus H1); Eurostat HS 350220. Other factors also moved both margins; see note.",fontsize=7.5,color="#555"); f.tight_layout(rect=(0,.03,1,1)); f.savefig(OUT/"lead_buying_speed.png",dpi=150); plt.close(f)
f,x = plt.subplots(figsize=(8,3.2)); z=S.iloc[::-1].reset_index(drop=True); x.barh(z.index,z.value_eur,color=[O,G,B],height=.6); x.axvline(PX,ymax=.86,color="#333",lw=1.2,ls="--"); x.text(PX,2.55,f"Price €{PX:.2f}",ha="center",fontsize=9)
for i,r in z.iterrows(): x.text(r.value_eur+.3,i,f"€{r.value_eur:.1f} ({r.vs_price_pct:+.0f}%)",va="center",fontsize=9)
x.set_yticks(z.index,z.case); x.set_xlim(0,31); x.set_ylim(-.5,2.9); x.set_xlabel("Value per share, EUR"); x.set_title("What Glanbia could be worth in three 2027 cases",pad=14)
f.text(.01,.01,"Our scenarios, not forecasts. Assumptions are in docs/pitch-glanbia.md.",fontsize=7.5,color="#555"); f.tight_layout(rect=(0,.05,1,1)); f.savefig(OUT/"glanbia_scenarios.png",dpi=150)
# --- 4. Triggers for the Feb 24, 2027 results. EPS guide: halfway from Middle to each outer case. Price: at least 2 of reward per 1 of risk
v, e = S.value_eur, S.eps_usc
growth = lambda x: (x/EPS26-1)*100
K = pd.DataFrame([("EPS growth in case, Recovery/Middle/Squeeze", "%.1f / %.1f / %.1f %%" % tuple(growth(x) for x in e)),
  ("buy: 2027 EPS guide at least", "%.1f %%" % growth((e[0]+e[1])/2)), ("sell: 2027 EPS guide at most", "%.1f %%" % growth((e[1]+e[2])/2)),
  ("buy only below, EUR", "%.2f" % ((v[0]+2*v[1])/3)), ("sell only above, EUR", "%.2f" % ((v[2]+2*v[1])/3))], columns=["trigger","level"])
d = pd.read_csv(PROC/"glanbia_daily.csv", index_col=0, parse_dates=True).iloc[:,0].dropna().pct_change()*100
for day in ("2023-03-01","2024-02-28","2025-02-26","2026-02-25"): K.loc[len(K)] = ("share move on full-year results day "+day, "%.1f %%" % d[day])
K.to_csv(PROC/"glanbia_triggers.csv", index=False); print(K.to_string(index=False))
# --- 5. Inputs the dashboard calculator uses, so the page and this script can never disagree
pd.Series({"price_eur":PX,"eurusd":FX,"rev26":REV26,"pn26":PN26,"dn26":DN26,"eps26":EPS26,"shares_m":SH,"tax":TAX,"glanbia_fy22_margin":g["FY22"]}).rename("value").to_csv(PROC/"glanbia_inputs.csv", index_label="input")
