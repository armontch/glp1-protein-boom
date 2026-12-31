"""GLP-1 prescriptions paid by Medicaid, by state and quarter, 2019 on -> data/processed/glp1_medicaid_states.csv. Small counts are hidden by Medicaid and read as missing."""
import re
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
from common import PROC, RAW, get, log
DRUGS = ["OZEMPIC","WEGOVY","RYBELSUS","MOUNJARO","ZEPBOUND","TRULICITY","VICTOZA","SAXENDA","FOUNDAYO"]
def datasets(): return {m[1]:d["identifier"] for d in get("https://data.medicaid.gov/api/1/metastore/schemas/dataset/items?show-reference-ids=false").json() if (m:=re.match(r"State Drug Utilization Data (20(?:19|2\d))",d["title"]))}
def pull(j):
    (y,i),d = j; off, out = 0, []
    while True:
        r = get(f"https://data.medicaid.gov/api/1/datastore/query/{i}/0", timeout=60, params={"limit":1500,"offset":off,"conditions[0][property]":"product_name","conditions[0][value]":d+"%","conditions[0][operator]":"like","properties[0]":"state","properties[1]":"year","properties[2]":"quarter","properties[3]":"product_name","properties[4]":"number_of_prescriptions","sort[0][property]":"state","sort[0][order]":"asc","sort[1][property]":"ndc","sort[1][order]":"asc","sort[2][property]":"quarter","sort[2][order]":"asc","sort[3][property]":"utilization_type","sort[3][order]":"asc"})
        if r is None: raise RuntimeError(f"Medicaid did not answer for {y} {d}")
        g = r.json()["results"]; out += [{**x,"drug":d} for x in g]; off += 1500
        if len(g)<1500: return out
if __name__ == "__main__":
    with ThreadPoolExecutor(6) as ex: R = [x for o in ex.map(pull,[(y,d) for y in datasets().items() for d in DRUGS]) for x in o]
    d = pd.DataFrame(R); d["rx"] = pd.to_numeric(d.number_of_prescriptions, errors="coerce")
    s = d.pivot_table(index=["state","year","quarter"], columns="drug", values="rx", aggfunc="sum").fillna(0); s["total"] = s.sum(axis=1); s.to_csv(PROC/"glp1_medicaid_states.csv"); print(len(d), s.shape)
    n = s.total.unstack("state"); print((n.drop(columns="XX").sum(axis=1)/n.XX).round(3).tolist())
