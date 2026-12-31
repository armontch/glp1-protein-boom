"""Shared helpers: polite downloads into data/raw, with a log of every source."""
import csv, datetime, pathlib, threading, time
import requests
ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW, OUT, PROC = ROOT/"data/raw", ROOT/"outputs", ROOT/"data/processed"
_lock = threading.Lock()
UA = {"User-Agent": "Mozilla/5.0 (research script)"}

def get(url, tries=3, **kw):
    kw.setdefault("timeout", 45)
    for i in range(tries):
        try:
            r = requests.get(url, headers=UA, **kw)
            if r.status_code == 200: return r
            if r.status_code == 404: return None
        except requests.RequestException: pass
        time.sleep(2*(i+1))
    return None

def save(url, dest, **kw):
    """Download once; never overwrite an existing raw file."""
    dest = RAW/dest
    if dest.exists(): return dest
    r = get(url, **kw)
    if r is None: return None
    dest.write_bytes(r.content)
    log(dest, r.url)
    return dest

def log(dest, url):
    with _lock, open(RAW/"SOURCES.csv", "a", newline="", encoding="utf8") as f:
        csv.writer(f).writerow([datetime.date.today(), dest.relative_to(RAW).as_posix(), url])
