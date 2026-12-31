"""What USDA itself says about high-protein whey demand and supply, week by week -> data/processed/dmn_whey_reasons.csv. Argument: which files, e.g. 0/6 (part 0 of 6)"""
import sys, re, glob, pandas as pd, pdfplumber
from common import RAW, PROC
k, m = map(int, sys.argv[1].split("/")); O = []
for f in sorted(glob.glob(str(RAW/"dmn/2026-*.pdf")))[k::m]:
    with pdfplumber.open(f) as d:
        for p in d.pages:                                        # reports are two columns: read each half on its own
            for box in ((0,0,p.width/2,p.height),(p.width/2,0,p.width,p.height)):
                t = re.sub(r"\s+"," ",p.crop((p.bbox[0]+box[0],p.bbox[1],p.bbox[0]+box[2],p.bbox[3]),strict=False).extract_text() or "")
                for s in re.split(r"(?<=[a-z0-9]\.) (?=[A-Z])", t):
                    if re.search(r"WPC 80|WPI|[Ii]solate|high(er)? protein", s) and len(s)<700: O.append((f[-14:-4],s))
pd.DataFrame(O,columns=["date","sentence"]).drop_duplicates().to_csv(PROC/f"_dmn_{k}.csv",index=False)
