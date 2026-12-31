"""Protein Creep: how far protein is spreading into newly listed US foods (recipe in docs/index-plan.md) -> data/processed/protein_creep.csv, protein_creep_types.csv"""
import numpy as np, pandas as pd
from common import RAW, PROC
D = pd.read_csv(RAW/"openfoodfacts/us_all.csv.gz", dtype={"code":str}, low_memory=False).drop_duplicates("code"); D["q"] = pd.to_datetime(pd.to_numeric(D.created_t,errors="coerce"), unit="s").dt.to_period("Q"); D = D[D.product_name.notna()&D.q.notna()]
nm, ct = D.product_name.str.lower(), D.categories_en.fillna("").str.lower()
USUAL = r"protein powder|protein bar|protein shake|bodybuilding|dietary supplement|meal replacement|protein drink"; D["usual"] = ct.str.contains(USUAL)|nm.str.contains(r"\b(?:powder|bars?|shakes?|whey|isolate|supplement|creatine|bcaa)\b")
for k,p in (("protein",r"\bprotein\b"),("gluten_free",r"gluten[ -]free"),("organic",r"\borganic\b"),("low_fat",r"low[ -]?fat|reduced[ -]fat|fat[ -]free")): D[k] = nm.str.contains(p)
kc, pr = pd.to_numeric(D["energy-kcal_100g"],errors="coerce"), pd.to_numeric(D.proteins_100g,errors="coerce"); ok = (kc>10)&(kc<=900)&(pr>=0)&(pr<=100); D["rich"] = np.where(ok, (pr*4/kc>=.20).astype(float), np.nan)
def quarterly(X, drop=True):
    if drop: s = X.groupby(["q","creator"]).size(); t = X.groupby("q").size(); big = {i for i,v in s.items() if v/t[i[0]]>.20}; X = X[~pd.MultiIndex.from_frame(X[["q","creator"]]).isin(big)]
    return X
def share(X): g = X.groupby("q"); return pd.DataFrame({"n":g.size(),**{k:100*g[k].mean() for k in ("protein","rich","gluten_free","organic","low_fat")}})
if __name__ == "__main__":
    K = quarterly(D); A, E = share(K), share(K[~K.usual]); O = E.join(A[["n","protein"]].add_prefix("all_")); O = O[O.n>=1000]
    big = D.groupby(["q","creator"]).size().groupby("q").agg(lambda s:100*s.max()/s.sum()); O["top_contributor_pct_before"] = big; O["raw_protein"] = share(D[~D.usual]).protein
    c = ct.str.split(",").str[-1].str.strip(); P = K[~K.usual&K.protein].assign(c=c); O["breadth"] = [P[(P.q<=q)&(P.q>q-4)&P.c.ne("")].c.nunique() for q in O.index]; O = O[O.index<=pd.Period("2026Q4")]; O.round(3).to_csv(PROC/"protein_creep.csv", index_label="quarter"); print(O["2017":].round(2).to_string())
    T = {"Ice cream and frozen desserts":r"ice cream|frozen dessert|gelato","Water, soda and juice":r"\bwater\b|soda|juice|sparkling|lemonade","Coffee and tea":r"coffee|latte|espresso|\btea\b","Chips, crackers and popcorn":r"chips|crisps|puffs|popcorn|cracker|pretzel","Cereal, granola and oats":r"cereal|granola|oat|muesli","Pasta, bread and tortillas":r"pasta|noodle|bread|bagel|tortilla|wrap|mac","Pancakes, waffles and baking":r"pancake|waffle|muffin|brownie|cookie","Yogurt and milk":r"yogurt|yoghurt|milk","Candy and chocolate":r"candy|chocolate|gummi|cups"}
    Y = K[~K.usual].assign(y=lambda d:d.q.dt.year, n=nm); R = []
    for t,p in T.items(): z = Y[Y.n.str.contains(p)]; f = lambda a,b: (z[z.y.between(a,b)].protein.mean()*100, int(z.y.between(a,b).sum())); R.append((t,*f(2018,2021),*f(2025,2026)))
    R = pd.DataFrame(R, columns=["type","share_2018_21","n_2018_21","share_2025_26","n_2025_26"]).round(2); R.to_csv(PROC/"protein_creep_types.csv", index=False); print(R.to_string()); print(Y[Y.protein&(Y.y==2026)].product_name.sample(15,random_state=1).tolist())
