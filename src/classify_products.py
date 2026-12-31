"""Classify US protein products by first-listed protein source (ingredients are listed by weight, by US law)."""
import json, re
import pandas as pd
from common import RAW, PROC
SRC = [  # checked in the order they appear in the ingredient text
 ("whey", r"whey"), ("milk/casein", r"milk protein|casein|milk isolate|ultra-?filtered milk|nonfat milk|skim milk"),
 ("soy", r"soy(?:bean)? protein|soy isolate|soy (?:flour|crisps|nuggets)|textured soy"),
 ("pea/other plant", r"prote[ií]na vegetal|(?:pea|rice|pumpkin seed|hemp|fava(?: bean)?|chickpea|almond|peanut|potato|sunflower|canola|mung bean|chia|sacha inchi|wheat|lentil|quinoa|plant|vegetable|cranberry)s? (?:seed )?protein|wheat gluten"),
 ("egg", r"egg white|egg protein|egg albumen|dried egg"), ("collagen", r"collagen|gelatin"),
 ("meat/fish", r"\b(?:chicken|beef|turkey|pork|bison|venison|salmon|tuna|fish)\b(?! (?:flavor|broth))")]
rows = []
for cat in ("protein-bars","protein-powders"):
    raw = [x for f in (f"{cat}.json", f"{cat}_newest.json") for x in json.loads((RAW/"openfoodfacts"/f).read_text(encoding="utf8"))]
    for x in raw:
        t = (x.get("ingredients_text_en") or x.get("ingredients_text") or "").lower()
        hits = sorted((m.start(), n) for n, r in SRC if (m := re.search(r, t)))
        rows.append(dict(code=x["code"], cat=cat, name=x.get("product_name"), brand=x.get("brands"), added=pd.to_datetime(x["created_t"], unit="s"),
            has_text=len(t) > 15, main=hits[0][1] if hits else ("none found" if len(t)>15 else "no ingredients"),
            any_whey=any(n=="whey" for _,n in hits), any_animal_nondairy=any(n in("egg","collagen","meat/fish") for _,n in hits), ingredients=t[:300]))
d = pd.DataFrame(rows).drop_duplicates("code"); d.to_csv(PROC/"products_classified.csv", index=False)
if __name__ == "__main__":
    pd.set_option("display.width", 220, "display.max_columns", 30, "display.max_colwidth", 110)
    print(d.groupby("cat").agg(n=("code","size"), with_text=("has_text","sum")))
    u = d[d.has_text & (d.main!="none found")]
    for c, g in u.groupby("cat"):
        y = g.added.dt.year; print(c); t = pd.crosstab(y, g.main); t["n"]=t.sum(axis=1)
        t["whey_main%"]=(100*t.get("whey",0)/t.n).round(1); t["any_whey%"]=(100*g.groupby(y).any_whey.mean()).round(1); print(t)
    print("none found:", (d.main=="none found").sum()); print(d[d.main=="none found"].ingredients.sample(8, random_state=1).to_string())
    print(u.sample(12, random_state=2)[["name","main","ingredients"]].to_string())
