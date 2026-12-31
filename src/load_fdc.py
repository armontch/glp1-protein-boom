"""Squeezes USDA's branded food file (447 MB zip, official download) to one row per barcode: first date seen, name, category, owner -> data/raw/fdc/first_seen.pkl"""
import re, zipfile, pandas as pd
from common import RAW
z = zipfile.ZipFile(RAW/"fdc/branded_2026-10-29.zip"); f = lambda e: next(n for n in z.namelist() if re.search(r"(^|/)"+e+r"\.csv$", n))
b = pd.read_csv(z.open(f("branded_food")), usecols=["fdc_id","brand_owner","gtin_upc","branded_food_category","modified_date","available_date","market_country","data_source"], dtype=str); print(len(b), b.market_country.value_counts().head(4).to_dict(), b.data_source.value_counts().to_dict())
n = pd.read_csv(z.open(f("food")), usecols=["fdc_id","description"], dtype=str); b = b.merge(n, on="fdc_id", how="left")
b["gtin"] = b.gtin_upc.str.replace(r"\D","",regex=True).str.lstrip("0"); b["av"] = pd.to_datetime(b.available_date, errors="coerce"); b["mod"] = pd.to_datetime(b.modified_date, errors="coerce")
b = b[b.market_country.fillna("").str.contains("United States|US")&b.av.notna()&b.gtin.ne("")]; b = b.sort_values("av"); g = b.drop_duplicates("gtin").copy(); g["first"] = g[["av"]].min(axis=1); print(len(b),"rows,",len(g),"barcodes"); g[["gtin","first","mod","description","branded_food_category","brand_owner","data_source"]].to_pickle(RAW/"fdc/first_seen.pkl")
