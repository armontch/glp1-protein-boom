"""TTB alcohol statistics. Monthly volume files plus quarterly excise tax collections."""
from concurrent.futures import ThreadPoolExecutor
from common import save
B = "https://www.ttb.gov"
F = {"beer_monthly.csv":"/system/files/2025-05/Beer_National_Report_Monthly_csv.csv",
     "spirits_monthly.csv":"/system/files/2024-08/Distilled_Spirits_monthly_data_csv.csv",
     "wine_monthly.csv":"/system/files/2024-08/Wine_monthly_data_csv.csv",
     "tax_fy2026.pdf":"/sites/default/files/100/AnnualTaxCollections_FY2026_17NOV2026.pdf",
     "tax_fy2026_q4.pdf":"/sites/default/files/100/TaxCollections_Yr2026Qtr4_17NOV2026.pdf",
     "tax_fy2026_q3.pdf":"/sites/default/files/100/TaxCollections_Yr2026Qtr3_17NOV2026.pdf",
     "tax_fy2026_q2.pdf":"/system/files/2026-06/TaxCollections_Yr2026Qtr2_12JUN2026.pdf",
     "tax_fy2026_q1.pdf":"/system/files/2026-06/TaxCollections_Yr2026Qtr1_12JUN2026.pdf"}
with ThreadPoolExecutor(4) as ex:
    for n, r in zip(F, ex.map(lambda kv: save(B+kv[1], "ttb/"+kv[0]), F.items())): print(n, bool(r))
