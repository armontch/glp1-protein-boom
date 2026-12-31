"""Turns docs/research-note.md into outputs/research-note.pdf using Microsoft Edge's print-to-PDF."""
import subprocess, tempfile, markdown
from pathlib import Path
from common import OUT
ROOT = Path(__file__).resolve().parent.parent
body = markdown.markdown((ROOT/"docs/research-note.md").read_text(encoding="utf-8"), extensions=["tables"])
body = body.replace("../outputs/", OUT.resolve().as_uri()+"/")
css = """@page{size:letter;margin:11mm 16mm}body{font:9.2pt/1.32 'Segoe UI',Arial,sans-serif;color:#111}h1{font-size:21pt;line-height:1.1;margin:0 0 6pt}
h2{font-size:13pt;margin:9pt 0 3pt;break-after:avoid}p,ul,ol{margin:0 0 5pt}li{margin-bottom:2pt}img{width:50%;display:block;margin:6pt auto}
table{border-collapse:collapse;width:100%;margin:3pt 0 6pt;break-inside:avoid}th,td{text-align:left;padding:2pt 6pt 2pt 0;border-bottom:.5pt solid #bbb;vertical-align:top}
h2:last-of-type~p{font-size:8.2pt;color:#444}a{color:inherit}"""
tmp = Path(tempfile.mkdtemp()); h = tmp/"note.html"
h.write_text(f"<!doctype html><html lang=en><meta charset=utf-8><title>Research note</title><style>{css}</style>{body}", encoding="utf-8")
subprocess.run([r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe","--headless","--disable-gpu","--no-pdf-header-footer",f"--user-data-dir={tmp/'p'}",f"--print-to-pdf={(OUT/'research-note.pdf').resolve()}",h.as_uri()], check=True, timeout=60, capture_output=True)
print("written", (OUT/"research-note.pdf").stat().st_size)
