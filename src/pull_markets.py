"""Monthly prices (Yahoo Finance) and Census retail sales."""
from common import save
T = {"dry_whey":"DY=F","glanbia":"GL9.IR","fonterra_fund":"FSF.NZ","nzdusd":"NZDUSD=X","diageo":"DGE.L","brown_forman":"BF-B",
     "constellation":"STZ","ab_inbev":"BUD","molson":"TAP","altria":"MO","novo":"NVO","lilly":"LLY","sp500":"^GSPC","staples":"XLP"}
for n, t in T.items():
    print(n, bool(save(f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=10y&interval=1mo", f"markets/{n}.json")))
print("mrts", bool(save("https://www.census.gov/retail/mrts/www/mrtssales92-present.xlsx", "census/mrts.xlsx")))
