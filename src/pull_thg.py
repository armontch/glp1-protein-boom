"""Download THG (Myprotein) results PDFs and extract text."""
from concurrent.futures import ThreadPoolExecutor
import pdfplumber
from common import save, PROC, RAW
U=[*(f"https://fcdn.thg-corporate.com/thg/{f}" for f in ("THG_HALF_YEAR_RESULTS_2023_15_8551e22939.pdf","HALF_YEAR_RESULTS_2024_Final_23c8fdc36f.pdf","THG_PLC_Half_Year_Results_2026pdf_7b4b7cb243.pdf")),"https://fcdn.thg-corporate.com/thg/THG_PLC_Half_Year_Results_2025_2_582e7f32f1.pdf","https://fcdn.thg-corporate.com/thg/fy2023_preliminary_results_presentation_2293347e56.pdf","https://thg.ir-data.com/pdf/item/newsArticle/435","https://thg.ir-data.com/pdf/item/newsArticle/546"]
[d.mkdir(exist_ok=True) for d in (PROC/"thg_text", RAW/"thg")]
def run(u):
    if (RAW/"thg"/(n0:=u.split("/")[-1])).exists() or (RAW/"thg"/f"thg_rns_{n0}.pdf").exists(): return "already have "+n0
    n=u.split("/")[-1]; n=n if n.endswith(".pdf") else f"thg_rns_{n}.pdf"
    p=save(u,f"thg/{n}")
    if not p: return "FAILED "+u
    with pdfplumber.open(p) as d: t="\n".join(f"[p{i+1}]\n"+(g.extract_text() or "") for i,g in enumerate(d.pages))
    (PROC/"thg_text"/(n[:-4]+".txt")).write_text(t,encoding="utf8"); return n,len(t)
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(run,U): print(r)
