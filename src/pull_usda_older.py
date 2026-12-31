"""Older USDA Dairy Products reports, so the history starts before GLP-1s took off. Saves to data/raw/nass_old."""
import re
from concurrent.futures import ThreadPoolExecutor
from common import RAW, get, save
(RAW/"nass_old").mkdir(exist_ok=True); B = "https://esmis.nal.usda.gov"
def page(p):
    r = get(f"{B}/publication/dairy-products?page={p}"); return set(re.findall(r'/[^"\s>]*/(?:dary|DairProd)[^"\s>]*\.txt', r.text)) if r else set()
with ThreadPoolExecutor(4) as ex: L = set().union(*ex.map(page, range(6,13)))
with ThreadPoolExecutor(4) as ex: ok = list(ex.map(lambda l: save(B+l, "nass_old/"+l.split("/")[-1]), sorted(L)))
print(len(L), sum(map(bool,ok)), sorted(l.split("/")[-1] for l in L)[:60])
