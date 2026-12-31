"""Checks that a bad or missing source never replaces a good number. Run: python tests/test_tracker.py"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/"src"))
import update_tracker as u
def boom(): raise RuntimeError("down")
old = {"value":18.55,"date":"2026-12-24","checked":"x","problem":""}
def run(f, old=old): u.S["glanbia_eur"] = (f,3,80,35,7); return u.fresh("glanbia_eur", old)
r = run(lambda:(19,"2026-12-28")); assert r["value"]==19 and not r["problem"]
for f,why in ((boom,"down"),(lambda:(1855,"2026-12-28"),"outside"),(lambda:(30,"2026-12-28"),"more than"),(lambda:(18,"2026-12-01"),"older"),(lambda:(None,"2026-12-28"),"float")):
    r = run(f); assert r["value"]==18.55 and r["date"]=="2026-12-24" and why in r["problem"], (why,r)
r = run(boom, None); assert r["value"] is None and r["problem"]
v = {x["case"]:x for x in u.valuation(18.55)}; print({k:x["gap_pct"] for k,x in v.items()}); assert len(v)==3
import pandas as pd
from build_indexes import tilt3
d = pd.read_csv(u.PROC/"dairy_monthly.csv", index_col=0, parse_dates=True); a = tilt3(d).dropna(); assert len(a)>120 and a.abs().max()<40
u.usda_report = lambda: "a report with a new layout"
r = (u.S.__setitem__("protein_tilt",(u.tilt,-40,60,None,120)), u.fresh("protein_tilt", {"value":10.8,"date":"2026-10"}))[1]; assert r["value"]==10.8 and r["problem"]
assert pd.read_csv(u.PROC/"dairy_monthly.csv", index_col=0, parse_dates=True).equals(d)
print("all tracker checks passed")
