"""Whey Squeeze: how tight high-protein whey is (recipe in docs/index-plan.md) -> data/processed/whey_squeeze.csv (monthly), whey_capacity.csv"""
import numpy as np, pandas as pd
from common import PROC
R = lambda f: pd.read_csv(PROC/f, index_col=0, parse_dates=True)
eu, mk, wm, dm = R("trade_eu_monthly.csv").exp_eur_t, R("markets_monthly.csv").dry_whey, R("whey_monthly.csv"), R("dairy_monthly.csv").hp_whey
eu = eu.where(eu.index!="2020-07-01"); prem = np.log(eu/2204.6/(mk/100)).dropna()                                              # both per lb (futures are in cents); euro against dollar, so small currency moves are left in
out = dm.where(dm>0); days = (out/out.index.days_in_month*30.4); s3 = days.rolling(3,min_periods=2).mean(); cover = ((wm.wpc50_89_stocks+wm.wpi_stocks)/s3).dropna()
full = (s3/s3.rolling(24,min_periods=18).max()).dropna()
X = pd.DataFrame({"premium":prem,"cover":cover,"full":full})["2020-10":]; Z = pd.DataFrame({"z_premium":X.premium,"z_thin_stocks":-X.cover,"z_full_plants":X.full}); Z = (Z-Z.mean())/Z.std()
O = X.join(Z); O["premium"] = np.exp(O.premium); O["squeeze"] = Z.mean(axis=1, skipna=False); O.round(3).to_csv(PROC/"whey_squeeze.csv", index_label="month")
if __name__ == "__main__":
    print(O["squeeze"].dropna().resample("QS").mean().round(2).to_string()); print(O.tail(8).round(2).to_string()); print(Z.corr().round(2).to_string())
    c = pd.read_csv(PROC/"dd_capacity.csv"); us = out["2025"].sum()/1000; print("US 2025 output m lb",round(us,1), out.groupby(out.index.year).sum().div(1000).round(0).to_dict()); print(c[["company","site","new_m_lb_per_year","start","status"]].to_string())
