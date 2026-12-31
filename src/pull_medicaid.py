"""GLP-1 prescriptions paid by Medicaid (national totals, quarterly). Source: data.medicaid.gov."""
import csv, re
from concurrent.futures import ThreadPoolExecutor
from common import RAW, get, log
DRUGS = ["OZEMPIC","WEGOVY","RYBELSUS","MOUNJARO","ZEPBOUND","TRULICITY","VICTOZA","SAXENDA","FOUNDAYO"]
META = "https://data.medicaid.gov/api/1/metastore/schemas/dataset/items?show-reference-ids=false"
ids = {m[1]: d["identifier"] for d in get(META).json()
       if (m := re.match(r"State Drug Utilization Data (20(?:19|2\d))", d["title"]))}
def pull(job):
    (year, i), drug = job
    url, rows, off = f"https://data.medicaid.gov/api/1/datastore/query/{i}/0", [], 0
    while True:
        r = get(url, params={"limit":500,"offset":off,
            "conditions[0][property]":"state","conditions[0][value]":"XX","conditions[0][operator]":"=",
            "conditions[1][property]":"product_name","conditions[1][value]":drug+"%","conditions[1][operator]":"like"})
        if r is None: raise SystemExit(f"FAILED {year} {drug}")
        got = r.json()["results"]; rows += got; off += 500
        if len(got) < 500: return url, rows
jobs = [(y, d) for y in ids.items() for d in DRUGS]
with ThreadPoolExecutor(4) as ex: res = list(ex.map(pull, jobs))
rows = [x for _, r in res for x in r]
p = RAW/"medicaid/glp1_national.csv"
with open(p, "w", newline="", encoding="utf8") as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
for y, i in ids.items(): log(p, f"https://data.medicaid.gov/dataset/{i}")
print(len(rows), "rows", sorted(ids))
