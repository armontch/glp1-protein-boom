"""Finds every dollar quote near 'WPC 80' in the USDA weekly reports; read by hand into data/processed/wpc80_quotes.csv."""
import glob, re, sys
from concurrent.futures import ProcessPoolExecutor
import pdfplumber
def scan(p):
    out, mentions = [], 0
    with pdfplumber.open(p) as pdf:
        for pg in pdf.pages[:16]:
            x0,y0,x1,y1 = pg.bbox; mid = (x0+x1)/2
            for b in ((x0,y0,mid,y1),(mid,y0,x1,y1),(x0,y0,x1,y1)):   # columns, then full-width pages
                t = (pg.crop(b).extract_text(x_tolerance=1.5) or "").replace("\n"," ")
                for m in re.finditer(r"(?:WPC|[Cc]oncentrates?)[^.$]{0,14}80", t):
                    mentions += 1; s = t[max(0,m.start()-160):m.end()+200]
                    s = re.sub(r"Price Range.*|Mostly Range.*","",s)
                    if re.search(r"\$\s?\d", s): out.append(s)
    return p[-14:-4], mentions, out
if __name__ == "__main__":
    lo, hi = sys.argv[1:3]
    fs = [p for p in sorted(glob.glob("data/raw/dmn/20*.pdf")) if lo <= p[-14:-4] < hi]
    with ProcessPoolExecutor(6) as ex: res = list(ex.map(scan, fs))
    print(len(fs), "reports,", sum(m>0 for _,m,_ in res), "mention WPC 80,", sum(bool(o) for *_,o in res), "with a dollar figure nearby")
    for d,_,o in res:
        for s in o[:int(sys.argv[3]) if len(sys.argv)>3 else 1]: print(d, "|", s)
