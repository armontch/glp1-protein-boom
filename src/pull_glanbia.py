"""Download Glanbia's own results documents into data/raw/glanbia and extract their text to data/processed/glanbia_text."""
import re, sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin
import pdfplumber
from bs4 import BeautifulSoup
from common import get, save, RAW, PROC
B = "https://www.glanbia.com"
P = B + "/sites/glanbia-plc/files/glanbia/investors/results-presentations/2026/"
URLS = [P+"Glanbia-Q3-IMS-2026.pdf", P+"Glanbia-Q3-IMS-2026-Presentation.pdf", P+"Glanbia-HY26-Results.pdf"]
def run(u):
    d = save(u, "glanbia/" + u.split("/")[-1].split("?")[0], timeout=40)
    if d is None: return u, "FAILED"
    t = PROC/"glanbia_text"/(d.stem + ".txt"); t.parent.mkdir(exist_ok=True)
    if not t.exists():
        with pdfplumber.open(d) as p:
            t.write_text("\n".join(f"[p{i}]\n{g.extract_text() or ''}" for i, g in enumerate(p.pages, 1)), encoding="utf8")
    return d.name, t.stat().st_size
if __name__ == "__main__":
    r = get(B + "/investors/results-reports-and-presentations")
    if r is not None:
        for a in BeautifulSoup(r.text, "html.parser").select("a[href]"):
            if ".pdf" in a["href"]: print("LINK", a.get_text(" ", strip=True)[:70], "|", urljoin(B, a["href"]))
    with ThreadPoolExecutor(4) as ex:
        for x in ex.map(run, URLS + sys.argv[1:]): print(x)
