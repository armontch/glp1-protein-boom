"""Puts the checked numbers from data/processed into src/dashboard_template.html and writes outputs/dashboard.html."""
import json
import pandas as pd
from pathlib import Path
from common import PROC, OUT, ROOT
R = lambda f, **k: pd.read_csv(PROC/f, **k)
m = R("buying_speed_margins.csv"); m = m.astype(object).where(m.notna(), None)
eu = R("trade_eu_monthly.csv").dropna(subset=["exp_eur_t"])
q = R("wpc80_quotes.csv"); q = q[q.source.eq("USDA Dairy Market News") & (q.date >= "2026")]
cc, a = R("dd_costco_prices.csv"), R("on_5lb_amazon_prices.csv").set_index("date").one_time_price_usd
PX = lambda d, prod, kind: float(cc[(cc.date==d)&cc["product"].str.startswith(prod)&(cc.kind==kind)].price_usd.iloc[0])
shelf = [["Optimum Nutrition 5 lb, Amazon","Jul 2025",float(a[a.index.str.startswith("2025-07")].iloc[-1]),"Dec 2026",float(a.iloc[-1])],
 ["Optimum Nutrition 5.64 lb, Costco regular","Dec 2025",PX("2025-12-22","Optimum","regular"),"Nov 2026",PX("2026-11-29","Optimum","regular")],
 ["Optimum Nutrition 5.64 lb, Costco sale","Dec 2025",PX("2025-12-22","Optimum","sale"),"Dec 2026",PX("2026-12-21","Optimum","sale")],
 ["Kirkland 5.4 lb, Costco","Jan 2026*",PX("2026-01-01","Kirkland","regular"),"Dec 2026",PX("2026-12-20","Kirkland","regular")]]
u = R("dd_us_use_monthly.csv"); u = u[u.month.str[5:7].astype(int) <= 9]; use = u.groupby(u.month.str[:4]).us_use.sum()/9*12  # Jan-Sep scaled to a year
D = dict(margins=m[["half","thg_margin","glanbia_margin","eu_whey_eur_t"]].values.tolist(),
 eu=[[d[:7],round(v/1000,2)] for d,v in zip(eu.month,eu.exp_eur_t)], us=q[["date","low_usd_lb","high_usd_lb"]].values.tolist(), shelf=shelf,
 cases=R("glanbia_scenarios.csv")[["case","pn_growth","pn_margin","dn_ebitda","pe","value_eur","eps_usc"]].values.tolist(),
 use=[[int(k),round(v)] for k,v in use.items()], score=R("glanbia_scorecard.csv").values.tolist(), days=R("glanbia_results_days.csv")[["date","kind","day_move_pct"]].values.tolist(),
 live=json.loads((ROOT/"data/tracker/latest.json").read_text(encoding="utf-8")), tests=[[r.test,round(r.result,2),round(r.p,2),bool(r.passed)] for r in R("backtests.csv").itertuples()],
 inp=R("glanbia_inputs.csv").set_index("input").value.to_dict())
from build_indexes import PROTEIN, TREAT, tilt3
import numpy as np
dm = R("dairy_monthly.csv", index_col=0, parse_dates=True); dm.index.name = None; T3 = tilt3(dm).dropna(); P = R("index_panel.csv", index_col=0); r12 = dm.rolling(12).sum().dropna(); y = dm.groupby(dm.index.year).sum()
bk = pd.DataFrame({k:np.exp(np.log(r12[c]/r12.loc["2019-12-01",c]).mean(axis=1))*100 for k,c in (("Protein foods",PROTEIN),("Treats",TREAT))})
al = R("alcohol_monthly.csv", index_col=0, parse_dates=True).interpolate(limit=2).rolling(12).sum(); al = (al/al.loc["2019-12-01"]*100)["2019":][["beer","spirits","wine"]]
g4 = R("google_four_states.csv", index_col=0, parse_dates=True)["2022":"2026-11"]; c = R("cpi_monthly.csv", index_col=0, parse_dates=True); c = ((c.iloc[-1]/c.loc["2022"].mean()-1)*100)
rows = lambda d: dict(names=[str(x).capitalize() for x in d], rows=[[f"{i:%Y-%m}",*map(lambda v: round(v,1),v)] for i,v in zip(d.index,d.values.tolist())])
nm = {"cpi_beef":"Beef","cpi_sweets":"Sugar and sweets","cpi_bakery":"Bakery","cpi_food_home":"All groceries","cpi_fish":"Fish","cpi_other_dairy":"Other dairy, with yogurt","cpi_chicken":"Chicken","cpi_ice_cream":"Ice cream","cpi_pork":"Pork","cpi_cheese":"Cheese","cpi_eggs":"Eggs"}; gi = R("glp1_index.csv"); it = R("index_tests.csv"); pr = R("index_predictions.csv")
D["nw"] = dict(index=[[a,*[None if pd.isna(v) else round(v,1) for v in b]] for a,*b in gi[["quarter","medicaid","google","glp1_index"]].values.tolist()], tilt=[f"{T3.index[-1]:%Y-%m}",round(T3.iloc[-1],1)],
 era=[[n,round(P.tilt[a:b].mean(),1)] for n,a,b in (("2016 to 2019","2016Q1","2019Q4"),("2020 to mid-2022","2020Q1","2022Q2"),("Mid-2022 to now","2022Q3","2026Q3"))], basket=rows(bk["2016":]), alc=rows(al), pep=rows(g4),
 foods=[[n,round((y.loc[2025,k]/y.loc[2022,k]-1)*100,1)] for n,k in (("Cottage cheese","cottage"),("High-protein whey","hp_whey"),("Yogurt","yogurt"),("Ice cream","ice_reg"),("Low-fat ice cream","ice_low"),("Sherbet","sherbet"))],
 cpi=sorted([[n,round(c[k],1)] for k,n in nm.items()], key=lambda r:-r[1]), tests=it[["name","expected","r","p_corrected"]].values.tolist(), pred=pr[["what","quarter","predicted","low","high","average_so_far"]].values.tolist())
nt = R("narrow_tests.csv").set_index("key"); sg = lambda v: f"{v:+.2f}"
D["nw"]["narrow"] = [["Do the two halves of the GLP-1 Index move together?",f"Yes, {sg(nt.r['index'])}, but not surely",nt.p_corrected["index"]],["States with more GLP-1 searches: did obesity fall more?",f"No link ({sg(nt.r['obese'])})",nt.p_corrected["obese"]],["States with more GLP-1 searches: did drinking fall more?",f"No, slightly the other way ({sg(nt.r['drink'])})",nt.p_corrected["drink"]],["Protein Tilt: was there a real jump at any date?",f"Up {nt.r['shift']:.1f} points from spring 2021",nt.p_corrected["shift"]]]
D["nw"]["power"] = [[f"Link of {r.true_link}",int(r.caught_pct)] for r in R("index_power.csv").itertuples() if r.true_link in (.2,.4,.6,.8)]
ow = R("own_tests.csv").set_index("key")
D["nw"]["own"] = [["Stock Tilt: do protein stocks beat treat stocks when GLP-1 makers rise?",f"Slightly ({ow.value['stock']:+.2f}, {ow.n['stock']:,} days)",ow.p_corrected["stock"],"All of it comes from the 10 biggest days, and from BellRing. Treat stocks did not react"],["Protein Tilt: is it really above zero?",f"{ow.value['tilt']:+.1f} points a year on average",ow.p_corrected["tilt"],"It drifts slowly, so ten years is not enough to be sure"],["Protein Tilt: does it follow what people search for (the Search Tilt)?",f"Weakly ({ow.value['search']:+.2f})",ow.p_corrected["search"],"Factory output does not track searches quarter by quarter"]]
av = lambda k,a,b: round(P.loc[a:b,["out_"+x for x in k]].mean().mean(),1)
D["nw"]["split"] = [[n,av(PROTEIN,a,b),av(["butter","sour_cream"],a,b),av(TREAT,a,b)] for n,a,b in (("2016 to 2019","2016Q1","2019Q4"),("2020 to mid-2022","2020Q1","2022Q2"),("Mid-2022 to now","2022Q3","2026Q3"))]
gm = R("google_monthly.csv", index_col=0, parse_dates=True)[["peptides","whey protein"]]; D["nw"]["link"] = rows(((gm/gm.shift(12)-1)*100)["2023":"2025"])
D["nw"]["users"] = R("glp1_users.csv")[["quarter","users_m","low_m","high_m"]].values.tolist(); D["nw"]["src"] = pd.read_csv(ROOT/"docs/sources.csv").values.tolist(); D["nw"]["asm"] = pd.read_csv(ROOT/"docs/assumptions.csv").values.tolist(); D["nw"]["sen"] = R("sensitivity.csv")[["change","spring_2024_m","mid_2026_m"]].values.tolist()
at = R("audit_tests.csv").set_index("test"); pc = lambda k: ("Over 99%" if at.p_corrected[k]>.99 else f"{at.p_corrected[k]*100:.{1 if at.p_corrected[k]<.1 else 0}f}%")+(", <b>leaning</b>" if .05<=at.p_corrected[k]<.1 else ", not significant")
D["nw"]["aud"] = [["Does the whey and obesity pattern survive age as well as income?",f"{at.r['P']:+.2f}",pc("P"),"Age changes nothing. Income is what weakens the link"],["Where Medicaid cut coverage, did whey searches fall?",f"{(np.exp(at.r['Q'])-1)*100:.0f}% against other states",pc("Q"),"Our only direct test of cause. Only 1 to 2 homes in 100 were affected, and we could only have seen a fall of about 44%"],["Were peptides and whey already linked in 2019 to 2022?",f"{at.r['R']:+.2f}",pc("R"),"No. The link that passed is new since 2023"],["Do donut, cupcake, fries and candy bar searches slow as GLP-1 use speeds up?",f"{at.r['S']:+.2f}",pc("S"),"No sign of it, in 24 quarters"]]
D["nw"]["uparts"] = R("glp1_users_parts.csv").values.tolist()
tr = R("treat_searches.csv").set_index("word").change_no_2026; D["nw"]["treats"] = [["Everyday protein foods",tr["protein foods"]]]+[[k.capitalize(),tr[k],"neg" if tr[k]<0 else "ref"] for k in ("french fries","candy bars","donuts","cupcakes")]
ch_ = R("cheese_monthly.csv"); ch_ = ch_.groupby(ch_.month.str[:4]).total_cheese_1000lb.sum(); D["nw"]["supply"] = [["High-protein whey",round((y.loc[2025,"hp_whey"]/y.loc[2022,"hp_whey"]-1)*100,1)],["All cheese",round((ch_["2025"]/ch_["2022"]-1)*100,1),"ref"],["Ordinary dry whey",round((y.loc[2025,"dry_whey"]/y.loc[2022,"dry_whey"]-1)*100,1)]]
gr = g4.groupby(g4.index.year).mean(); D["nw"]["pepratio"] = [[str(k),str(round(100*gr.peptides[k]/gr["whey protein"][k]))] for k in (2022,2023,2024,2025)]
D["nw"]["cpi"] = sorted([c for c in D["nw"]["cpi"] if c[0] in ("Beef","Sugar and sweets","All groceries","Chicken","Eggs","Cheese","Other dairy, with yogurt","Ice cream","Fish")]+[["Whey powder tub*",round((shelf[0][4]/shelf[0][2]-1)*100,1)]], key=lambda r:-r[1])
ht = R("healthy_treats.csv").set_index("searches"); D["nw"]["healthy"] = [[k.capitalize(),ht.r[k],ht.change_2022_to_2025_pct[k]] for k in ("healthy ice cream","regular ice cream","healthy soda","regular soda") if k in ht.index]
D["nw"]["hnote"] = ("" if "regular ice cream" in ht.index else "Google did not return the regular ice cream series, so that half is unfinished. ")+"Monthly growth on a year earlier, 2023 to 2025. Neither healthy match passed: luck alone would do as well 11% of the time for ice cream and 30% for soda, after allowing for two tests. Healthy: words such as protein, low calorie, keto, diet, zero sugar, prebiotic and Olipop. Regular soda leaves out baking soda and club soda. Source: Google Trends."
cl, cr, cz = R("cliff_tests.csv").set_index("key"), R("cliff_rx.csv", index_col=0), R("cliff_size.csv", index_col=0); f4 = cr[["CA","NH","PA","SC"]].sum(axis=1); b = "2025Q4"; ch = lambda p: "Over 99%" if p>.99 else f"{p*100:.0f}%"
D["nw"]["cliff"] = dict(rx=[[k,round(f4[k]/f4[b]*100,1),round(cr.other[k]/cr.other[b]*100,1)] for k in cr.index], drop=round((1-f4.iloc[-1]/f4[b])*100), expected=float(cz.expected_grocery_change_pct["all four"]), seen=float(cl.smallest_detectable["groceries"]),
 tests=[["Did food store sales pick up as people came off the drugs?",f"No. Growth was {abs(cl.gap['groceries']):.1f} points {'lower' if cl.gap['groceries']<0 else 'higher'} than in other states",ch(cl.p_corrected["groceries"]),f"This could not have shown up. Only 1 to 2 homes in 100 were affected, so we would expect sales to move about {cz.expected_grocery_change_pct['all four']:.2f}%. The test only sees gaps of about {cl.smallest_detectable['groceries']:.1f} points"],
 ["Did people search more for buying online without insurance?","No clear difference",ch(cl.p_corrected["online"]),"No sign of a move to telehealth. Google's early-2026 state data is noisy, and leaving out two odd states did not change the answer"]])
ga = R("gallup_drinking.csv"); D["nw"]["gallup"] = dict(names=["Drink alcohol","Say it is unhealthy"], rows=[[f"{r.year}-07",r.drink_pct,r.moderate_drinking_bad_pct] for r in ga.itertuples()])
# the big scan: rounds, and the state scatter
ss, tp, st = R("scan_summary.csv"), R("scan_topics.csv"), R("scan_states.csv")
sd = R("scan_states_data.csv", index_col=0); top = np.exp(sd["Whey searches 2024"]); z = pd.DataFrame({"o":sd["Obesity 2025"],"w":top}).dropna(); k = ss.scan.eq("All trends"); cm = lambda v: f"{int(v):,}"
D["nw"]["scan"] = dict(rounds=[["Every monthly trend against every other",cm(ss[k].comparisons.sum()),int(ss[k].reached_check.sum()),"1, then failed closer checks"],["GLP-1 and peptide trends, on their own dates",cm(ss[~k].comparisons.sum()),int(ss[~k].reached_check.sum()),str(int(ss[~k].passed.sum()))],["Whole topics, averaged to cut noise",cm(len(tp)),int(tp.q_search.lt(.05).sum()),str(int(tp.passed.sum()))],["State against state",cm(len(st)),"No later data to check on",f"{int(st.lead.sum())} leads, 1 of them sturdy"]],
 states=[[i,round(r.o,1),round(r.w)] for i,r in z.iterrows()], label=["CA","NJ","CO","AL","TX"])
# the three measures
cs, ws = R("creep_search.csv"), R("whey_squeeze.csv").dropna(subset=["squeeze"]); t3 = R("three_tests.csv").set_index("test"); e = ws[ws.month.str[:7].between("2023-01","2023-03")][["premium","cover","full"]].mean(); l = ws.iloc[-1]; n0 = {"L2":"GLP-1 use and protein foods","M2":"Protein foods and whey shortage","N":"GLP-1 use and whey shortage"}; tight = lambda z: "Points to a shortage" if z>.5 else "Points to plenty" if z<-.5 else "Near normal"
D["nw"]["three"] = dict(creep=[[m[:7],round(v,1)] for m,v in zip(cs.month,cs.creep)], creep26=round(cs[cs.month.str[:4].eq("2026")].creep.mean()), sq=[[m[:7],round(v,2)] for m,v in zip(ws.month,ws["squeeze"])],
 foods=[[r.food.capitalize(),r.early,r.late] for r in R("creep_search_foods.csv").query("early>=1").sort_values("times",ascending=False).head(4).itertuples()],
 signs=[["Price, against ordinary dry whey",f"{e.premium:.1f} times",f"{l.premium:.1f} times",tight(l.z_premium)],["US stocks, in months of output",f"{e.cover:.1f}",f"{l.cover:.1f}",tight(l.z_thin_stocks)],["US output, against its two-year high",f"{e.full*100:.0f}%",f"{l.full*100:.0f}%",tight(l.z_full_plants)]],
 tests=[[n0[k],f"{t3.level_match[k]:+.2f}",f"{t3.r[k]:+.2f}",f"{t3.p[k]*100:.0f}%, not significant"] for k in n0])
t = (Path(__file__).parent/"dashboard_template.html").read_text(encoding="utf-8")
(OUT/"dashboard.html").write_text(t.replace("/*DATA*/null", json.dumps(D, separators=(",",":"))), encoding="utf-8")
print(shelf, D["inp"], D["cases"], len(D["eu"]), len(D["us"]), sep="\n")
(ROOT/"index.html").write_bytes((ROOT/"outputs/dashboard.html").read_bytes())  # the copy GitHub Pages serves
