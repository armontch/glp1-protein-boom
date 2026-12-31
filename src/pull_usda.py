"""USDA Dairy Products (monthly) and Dairy Market News (one weekly issue per month)."""
import datetime as d, re, sys
from concurrent.futures import ThreadPoolExecutor
from common import get, save
def nass():
    base, links = "https://esmis.nal.usda.gov", set()
    for p in range(0, 6):
        r = get(f"{base}/publication/dairy-products?page={p}")
        links |= set(re.findall(r'/[^"\s>]*/dary\d{4}\.txt', r.text))
    with ThreadPoolExecutor(4) as ex: ok = list(ex.map(lambda l: save(l if l.startswith('http') else base+l, "nass/"+l.split("/")[-1]), sorted(links)))
    print("nass", len(links), "found", sum(x is not None for x in ok), "saved")
def dmn():
    def month(ym):
        y, m = ym
        for day in range(8, 29):          # first Friday-dated issue on/after the 8th
            t = d.date(y, m, day)
            if t.weekday() == 4 and t <= d.date.today():
                if save(f"https://s3.amazonaws.com/barchart-news-store-prod/external_links/USDA/{t:%Y%m%d}-dywweeklyreport.pdf", f"dmn/{t}.pdf"): return ym, True
        return ym, False
    months = [(y, m) for y in (2023,2024,2025,2026) for m in range(1,13)]
    with ThreadPoolExecutor(4) as ex: res = list(ex.map(month, months))
    print("dmn missing:", [k for k, v in res if not v])
    save("https://ams-prod.azureedge.us/mnreports/dymawpc.pdf", "dmn/wpc34_monthly.pdf")
{"nass": nass, "dmn": dmn}[sys.argv[1]]()
