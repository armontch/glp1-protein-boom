"""Every weekly USDA Dairy Market News issue for the given years (Friday dates; Thursday if missing)."""
import datetime as d, sys
from concurrent.futures import ThreadPoolExecutor
from common import RAW, save
def wk(t):
    for x in (t, t-d.timedelta(1)):
        if save(f"https://s3.amazonaws.com/barchart-news-store-prod/external_links/USDA/{x:%Y%m%d}-dywweeklyreport.pdf", f"dmn/{x}.pdf", tries=2): return t, True
    return t, False
for y in map(int, sys.argv[1:]):
    f = [d.date(y,1,1)+d.timedelta(i) for i in range(366)]; f = [t for t in f if t.year==y and t.weekday()==4 and t<=d.date.today()]
    with ThreadPoolExecutor(4) as ex: r = list(ex.map(wk, f))
    print(y, sum(o for _,o in r), "of", len(r), "missing:", [str(t) for t,o in r if not o])
