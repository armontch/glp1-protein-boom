"""Archived retail pages for protein powder (Internet Archive), at most one per month per product."""
import sys, time
from concurrent.futures import ThreadPoolExecutor
from common import RAW, get, save
P = {"legion_whey":"legionathletics.com/products/supplements/whey-protein-powder/",
     "truenutrition_wpc":"truenutrition.com/products/whey-protein-concentrate",
     "on_5lb_amazon":"amazon.com/dp/B000QSNYGI", "on_2lb_amazon":"amazon.com/dp/B000GISTZ4"}
def snaps(name):
    r = get("https://web.archive.org/cdx/search/cdx", params={"url":P[name],"from":"2022","filter":"statuscode:200",
            "collapse":"timestamp:6","fl":"timestamp,original","limit":100}, tries=5)
    return [(name, *l.split(" ",1)) for l in r.text.strip().splitlines()] if r and r.text.strip() else []
def grab(s):
    n, t, u = s; time.sleep(1)
    return bool(save(f"https://web.archive.org/web/{t}id_/{u}", f"retail/{n}_{t[:8]}.html", tries=4, timeout=60))
for name in sys.argv[1:] or P:
    s = snaps(name)
    with ThreadPoolExecutor(3) as ex: ok = list(ex.map(grab, s))
    print(name, sum(ok), "of", len(s))
