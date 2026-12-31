"""Daily prices for every listed company, currency and commodity in the chain -> data/raw/universe, data/processed/universe_daily.csv"""
import datetime, json
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
from common import save, RAW, PROC
T = {"glanbia":"GL9.IR","bellring":"BRBR","simply_good":"SMPL","fonterra_fund":"FSF.NZ","a2_milk":"ATM.NZ","synlait":"SML.NZ","saputo":"SAP.TO","kerry":"KRZ.IR",
     "thg_myprotein":"THG.L","celsius":"CELH","hershey":"HSY","pepsico":"PEP","mondelez":"MDLZ","danone":"BN.PA","nestle":"NESN.SW","calmaine_eggs":"CALM","vital_farms":"VITL",
     "pilgrims":"PPC","tyson":"TSN","ingredion":"INGR","adm":"ADM","kellanova":"K","post":"POST","costco":"COST","novo":"NVO","lilly":"LLY",
     "diageo":"DGE.L","constellation":"STZ","brown_forman":"BF-B","ab_inbev":"BUD","molson":"TAP","pernod":"RI.PA","heineken":"HEIA.AS","campari":"CPR.MI","altria":"MO","philip_morris":"PM",
     "sp500":"^GSPC","stoxx600":"^STOXX","staples":"XLP","dry_whey_fut":"DY=F","class3_milk":"DC=F","cheese_fut":"CSC=F","eurusd":"EURUSD=X","nzdusd":"NZDUSD=X"}
(RAW/"universe").mkdir(exist_ok=True); day = datetime.date.today().isoformat()
def one(kv):
    n, t = kv
    d = save(f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=10y&interval=1d&events=div%2Csplit", f"universe/{n}_{day}.json", timeout=25, tries=2)
    if d is None: return n, None
    r = json.loads(d.read_text())["chart"]["result"][0]
    if "timestamp" not in r: return n, None
    q = r["indicators"]; v = q.get("adjclose", [{}])[0].get("adjclose") or q["quote"][0]["close"]
    s = pd.Series(v, index=pd.to_datetime(r["timestamp"], unit="s").strftime("%Y-%m-%d")).dropna()
    return n, s[~s.index.duplicated(keep="last")]
with ThreadPoolExecutor(6) as ex: res = dict(ex.map(one, T.items()))
print("missing:", [k for k,v in res.items() if v is None])
d = pd.DataFrame({k:v for k,v in res.items() if v is not None}).sort_index(); d.round(4).to_csv(PROC/"universe_daily.csv", index_label="date")
print(d.shape, d.index[0], d.index[-1])
