"""Free monthly and quarterly series for the GLP-1 against protein tests -> data/raw/proxies. Sources: BLS, Wikimedia, OpenPrescribing (NHS), SEC filings (Lilly), Medicaid by state."""
import json, re, sys
from concurrent.futures import ThreadPoolExecutor
import requests
from common import RAW, UA, get, log, save
D = RAW/"proxies"; D.mkdir(exist_ok=True)
CPI = {"chicken":"SEFF","beef":"SEFC","pork":"SEFD","fish":"SEFG","eggs":"SEFH","milk":"SEFJ01","cheese":"SEFJ02","other_dairy":"SEFJ04","sweets":"SEFR","bakery":"SEFB","cereal":"SEFA","fats_oils":"SEFS","soft_drinks":"SEFN","coffee":"SEFP","fresh_fruit":"SEFK","fresh_veg":"SEFL","alcohol":"SAF116","food_home":"SAF11"}
def bls():
    ids = ["CUUR0000"+v for v in CPI.values()]
    for a,b in ((2008,2016),(2017,2026)):
        p = D/f"bls_cpi_{a}_{b}.json"
        if p.exists(): continue
        r = requests.post("https://api.bls.gov/publicAPI/v2/timeseries/data/", json={"seriesid":ids,"startyear":str(a),"endyear":str(b)}, headers=UA, timeout=60)
        assert r.json()["status"]=="REQUEST_SUCCEEDED", r.text[:200]; p.write_bytes(r.content); log(p, r.url)
    return "bls ok"
def wiki():
    A = ["Semaglutide","Ozempic","Wegovy","Tirzepatide","Mounjaro","Zepbound","GLP-1_receptor_agonist","Liraglutide","Whey_protein","Protein_(nutrient)","Bodybuilding_supplement","Creatine","Greek_yogurt","Cottage_cheese","Chicken_as_food","Beef","Potato_chip","Chocolate","Soft_drink","Cookie","Metformin","Insulin"]
    o = [(a, save(f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/{a}/monthly/2015070100/2026120100", f"proxies/wiki_{a}.json", tries=2)) for a in A]
    return "wiki "+" ".join(f"{a}:{len(json.loads(p.read_text())['items']) if p else 'none'}" for a,p in o)
def nhs(): return "nhs "+str([bool(save(f"https://openprescribing.net/api/1.0/spending/?code={c}&format=csv", f"proxies/nhs_{c}.csv")) for c in ("0601023AW","0601023AZ","0601023")])
def lilly():
    """US sales of tirzepatide and Trulicity by quarter, from the tagged tables in each filing"""
    j = get("https://data.sec.gov/submissions/CIK0000059478.json").json()["filings"]["recent"]; n = 0
    F = [(a.replace("-",""),d) for a,f,d,t in zip(j["accessionNumber"],j["form"],j["primaryDocument"],j["filingDate"]) if f in ("10-Q","10-K") and t>"2019"]
    def one(x): return save(f"https://www.sec.gov/Archives/edgar/data/59478/{x[0]}/{x[1].replace('.htm','_htm.xml')}", f"proxies/{x[1][:-4]}.xml")
    with ThreadPoolExecutor(3) as ex: R = list(ex.map(one,F))
    return f"lilly {sum(map(bool,R))} of {len(F)}"
if __name__ == "__main__":
    with ThreadPoolExecutor(4) as ex:
        for f in [ex.submit(g) for g in (bls,wiki,nhs,lilly)]:
            try: print(f.result())
            except Exception as e: print("FAILED", e)
