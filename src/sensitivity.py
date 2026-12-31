"""How much do our own assumptions matter? Reruns the GLP-1 user count with each input we chose changed -> data/processed/sensitivity.csv"""
import re, io, contextlib, pandas as pd
from pathlib import Path
from common import PROC
base = Path("users_estimate.py").read_text(encoding="utf8"); base = re.sub(r"[SU]\.to_csv\([^)]*\)","None",base); base = base.replace('U = pd.DataFrame(U,','U = pd.DataFrame(U,').split("if __name__")[0]
C = [("As published",[]),
 ("Up to 52% of weight-loss users also have a chronic condition (KFF), not 36%",[("rng.uniform(0,.36,N)","rng.uniform(0,.52,N)")]),
 ("Nobody is in both groups",[("rng.uniform(0,.36,N)","np.zeros(N)")]),
 ("Exactly 36% are in both groups",[("rng.uniform(0,.36,N)","np.full(N,.36)")]),
 ("Everyone who used one in the past year still does",[("rng.uniform(.67,1,N)","np.ones(N)")]),
 ("Only 67% still do",[("rng.uniform(.67,1,N)","np.full(N,.67)")]),
 ("Diabetes use did not grow from 2025 to 2026",[("*1.12*","*1.0*")]),
 ("Diabetes use grew 25%",[("*1.12*","*1.25*")]),
 ("Pollsters differ by 2 points, not 1",[("20000, 268, 1.0","20000, 268, 2.0")]),
 ("Use grew in step with the index, no drift allowed",[("rows.append([I[q],T[q]*I[q]])","rows.append([I[q],0*I[q]])"),("[I[q],T[q]*I[q]])@B","[I[q],0*I[q]])@B")])]
O = []
for n,R in C:
    s = base
    for a,b in R: assert s.count(a)==1,(n,a); s = s.replace(a,b)
    g = {}; exec(compile(s,n,"exec"),g); u = g["U"].set_index("quarter"); O.append((n,u.users_m["2024Q2"],u.users_m["2026Q2"],u.low_m["2026Q2"],u.high_m["2026Q2"]))
O = pd.DataFrame(O, columns=["change","spring_2024_m","mid_2026_m","low_m","high_m"]); O.to_csv(PROC/"sensitivity.csv", index=False)
if __name__ == "__main__": print(O.to_string())
