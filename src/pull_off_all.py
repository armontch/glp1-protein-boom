"""Reads the full Open Food Facts export (free, open licence) and keeps US products and a few columns -> data/raw/openfoodfacts/us_all.csv.gz"""
import csv, gzip, io
from common import RAW, log
csv.field_size_limit(10**8); U = "https://static.openfoodfacts.org/data/en.openfoodfacts.org.products.csv.gz"; K = ["code","creator","created_t","product_name","brands","categories_en","main_category_en","energy-kcal_100g","proteins_100g"]; PARTS = sorted((RAW/"openfoodfacts/parts").iterdir())   # downloaded in eight byte ranges, joined here
class Joined(io.RawIOBase):                      # reads the parts as one file
    def __init__(self): self.f = [open(q,"rb") for q in PARTS]; self.i = 0
    def readable(self): return True
    def readinto(self, b):
        while self.i<len(self.f):
            n = self.f[self.i].readinto(b)
            if n: return n
            self.i += 1
        return 0
def lines(): yield from gzip.GzipFile(fileobj=io.BufferedReader(Joined(),1<<20))
it = lines(); H = next(it).decode("utf8").rstrip("\r\n").split("\t"); ix = [H.index(k) for k in K]; ci = H.index("countries_en"); p = RAW/"openfoodfacts/us_all.csv.gz"; n = m = 0
with gzip.open(p,"wt",encoding="utf8",newline="") as f:
    w = csv.writer(f); w.writerow(K)
    for l in it:
        n += 1
        if b"United States" not in l: continue
        v = l.decode("utf8","replace").rstrip("\r\n").split("\t")
        if len(v)==len(H) and "United States" in v[ci]: w.writerow([v[i] for i in ix]); m += 1
        if n%500000==0: print(n,m,flush=True)
log(p,U+" (US products, selected columns)"); print("rows",n,"US",m)
