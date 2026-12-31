"""Newest-first top-up: the main pull stops at 1,000 per category."""
import json, sys, time
from common import RAW, get, log
U = "https://world.openfoodfacts.org/api/v2/search"
for cat in sys.argv[1:]:
    out = []
    for page in range(1, 7):
        r = get(U, tries=5, params={"categories_tags_en":cat,"countries_tags_en":"united-states","page_size":100,"page":page,"sort_by":"created_t",
            "fields":"code,product_name,brands,created_t,ingredients_text,ingredients_text_en,nutriments,categories_tags"})
        if r is None: print(cat, "FAILED page", page); break
        j = r.json(); out += j["products"]
        if page*100 >= j["count"]: break
        time.sleep(7)
    p = RAW/f"openfoodfacts/{cat}_newest.json"; p.write_text(json.dumps(out), encoding="utf8"); log(p, f"{U}?categories_tags_en={cat}&sort_by=created_t")
    t = [x["created_t"] for x in out]; print(cat, len(out), "of", j["count"], time.strftime("%Y-%m", time.gmtime(min(t))), time.strftime("%Y-%m", time.gmtime(max(t))))
