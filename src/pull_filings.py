"""How many US company filings mention protein products or GLP-1s, by quarter, from the SEC's free full-text search -> data/raw/sec/filing_counts.csv. Counts only."""
import csv, time, datetime
from concurrent.futures import ThreadPoolExecutor
from common import RAW, get, log
U = "https://efts.sec.gov/LATEST/search-index"; T = {"high_protein":'"high protein"',"glp1":'"GLP-1"',"control_gluten_free":'"gluten free"',"control_low_fat":'"low fat"'}
Q = [(y,q) for y in range(2016,2027) for q in range(1,5)]; end = {1:"03-31",2:"06-30",3:"09-30",4:"12-31"}
def one(a):
    (k,t),(y,q) = a; time.sleep(.4)
    r = get(U, tries=4, params={"q":t,"dateRange":"custom","startdt":f"{y}-{3*q-2:02d}-01","enddt":f"{y}-{end[q]}","forms":"10-K,10-Q,8-K"}); h = r.json()["hits"]["total"] if r else {"value":"","relation":""}
    return k, f"{y}Q{q}", h["value"], h["relation"]
with ThreadPoolExecutor(3) as ex: R = list(ex.map(one, [(k,q) for k in T.items() for q in Q]))
p = RAW/"sec/filing_counts.csv"; p.parent.mkdir(exist_ok=True); w = csv.writer(open(p,"w",newline="")); w.writerow(["term","quarter","filings","relation"]); w.writerows(R); log(p, U+" (counts of 10-K, 10-Q and 8-K filings by phrase and quarter)")
import pandas as pd; print(pd.DataFrame(R,columns=list("tqvr")).pivot(index="q",columns="t",values="v").to_string())
