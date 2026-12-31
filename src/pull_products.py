"""US protein products from Open Food Facts (crowd-sourced; created_t = date added, not launch date)."""
import json, sys, time
from common import RAW, get, log
cat = sys.argv[1]; U = "https://world.openfoodfacts.org/api/v2/search"; out, page = [], 1
while True:
    r = get(U, tries=6, params={"categories_tags_en":cat,"countries_tags_en":"united-states","page_size":100,"page":page,
        "fields":"code,product_name,brands,created_t,ingredients_text,ingredients_text_en,nutriments,categories_tags"})
    if r is None: print("FAILED page", page); break
    j = r.json(); out += j["products"]
    if page*100 >= j["count"]: break
    page += 1; time.sleep(13)   # two copies run at once; site allows ~10 searches/min
p = RAW/f"openfoodfacts/{cat}.json"; p.write_text(json.dumps(out), encoding="utf8"); log(p, f"{U}?categories_tags_en={cat}")
print(cat, len(out), "of", j["count"])
