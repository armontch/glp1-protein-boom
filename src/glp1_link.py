"""Could GLP-1 users explain the rise in US high-protein whey use? A plausibility check, not proof. Also tallies the YouTube sample."""
import pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import PROC, OUT
u = pd.read_csv(PROC/"dd_us_use_monthly.csv", parse_dates=["month"]).set_index("month").us_use
j = u[u.index.month<=9]; y = j.groupby(j.index.year).sum()          # Jan-Sep, so every year is comparable
print((y/9*12).round(0).to_dict()); print("yearly growth %", (y.pct_change()*100).round(1).to_dict())
grow = (y[2026]-y[2024])/9*12
SERV = 31/453.6                                                       # one 31 g scoop, in lb
users = {"BCG active users, 11M to 16M":5.0, "Gallup, 3% to 11% of 268M adults":.08*268}
share = {"30% buy more (Acosta)":.30, "47% spend more or started (BCG)":.47}
R = [(a,b,frac,grow*frac/(n*s)/SERV/52) for a,n in users.items() for b,s in share.items() for frac in (.25,.5,1)]
R = pd.DataFrame(R, columns=["new_users","buy_more","share_of_growth_explained","extra_whey_servings_per_week"]).round(2)
R.to_csv(PROC/"glp1_whey_link.csv", index=False); print("growth in US use since 2024, M lb a year: %.0f" % grow); print(R.to_string(index=False))
v = pd.read_csv(PROC/"youtube_sample.csv"); print(v.groupby("group")[["protein","protein_drink","alcohol_change"]].agg(["sum","count"]).to_string())
e = pd.read_csv(PROC/"trade_eu_monthly.csv", index_col=0, parse_dates=True).exp_eur_t
h = lambda a,b: e[a:b].mean()
print("EU whey: H1 24 to H1 26 %.0f%%, H1 25 to H1 26 %.0f%%" % ((h("2026-01","2026-06")/h("2024-01","2024-06")-1)*100,(h("2026-01","2026-06")/h("2025-01","2025-06")-1)*100))
m = pd.read_csv(PROC/"buying_speed_margins.csv").set_index("half"); m["gap"] = m.glanbia_margin-m.thg_margin; print(m[["thg_margin","glanbia_margin","gap"]].T.to_string())
# Looking ahead: what could one more year of new users add, and what is it worth to Glanbia?
use26 = y[2026]/9*12; F = []
for who,n in (("BCG pace, 16M to 23M over two years",3.5),("Gallup pace, 8 points over two years",.04*268)):
    for scoops in (1,2,3): lb = n*.47*scoops*52*SERV; F.append((who,round(n,1),scoops,round(lb,1),round(lb/use26*100,1)))
F = pd.DataFrame(F, columns=["pace","new_users_m","extra_scoops_week","extra_whey_m_lb","pct_of_us_use"]); F.to_csv(PROC/"glp1_forward.csv", index=False); print(F.to_string(index=False))
i = pd.read_csv(PROC/"glanbia_inputs.csv").set_index("input").value
per = lambda usd_m: usd_m*(1-i.tax)/i.shares_m*100/i.eps26*100
S = pd.DataFrame([("one point more brand sales growth, at 14.25% margin",per(i.rev26*.01*.1425)),("one point more brand margin, sales up 4%",per(i.rev26*1.04*.01))],columns=["change","pct_of_2026_eps"]).round(2)
S.to_csv(PROC/"glanbia_sensitivity_points.csv",index=False); print(S.to_string(index=False))
