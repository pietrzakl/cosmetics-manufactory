from pathlib import Path
import json
import yaml
import jsonschema
root = Path(__file__).resolve().parents[1]
def load(p):
    return yaml.safe_load(p.read_text(encoding="utf-8"))
def validate(p, kind):
    d = load(p)
    jsonschema.validate(d, json.loads((root / "schemas" / (kind+".json")).read_text()))
    return d
products = {}
recipes = {}
materials = {load(p)["material_id"] for p in (root/"materials/catalog").rglob("*.yaml")}
lots = {load(p)["lot_id"]:load(p)["material_id"] for p in (root/"materials/lots").rglob("*.yaml")}
for p in (root/"products").rglob("product.yaml"):
    d=validate(p,"product")
    assert d["product_id"] not in products, p
    products[d["product_id"]]=d
    assert d["regulatory_status"] in ("HOBBY_ONLY","ASSESSMENT_PENDING"), "Commercial gates not implemented"
for p in (root/"products").glob("**/recipes/*.yaml"):
    d=validate(p,"recipe")
    k=(d["product_id"],d["version"])
    assert k not in recipes and k[0] in products, p
    assert p.stem==k[1], p
    assert abs(sum(i["percent"] for i in d["ingredients"])-100)<0.001, p
    assert all(i["material_id"] in materials for i in d["ingredients"]), p
    recipes[k]=d
seen=set()
for p in (root/"manufacturing/batches").rglob("*.yaml"):
    d=validate(p,"batch")
    assert d["batch_id"] not in seen, p
    seen.add(d["batch_id"])
    assert (d["product_id"],d["recipe_version"]) in recipes, p
    assert d["batch_id"].startswith(d["product_id"]+"-"), p
    assert all(lots.get(i["lot_id"])==i["material_id"] and i["material_id"] in materials for i in d["materials"]), p
    if d["status"]=="QC_PASSED":
        assert d.get("qc") and d.get("clearance_before") is True and d.get("clearance_after") is True and d["materials"], p
print("Validated",len(products),"products,",len(recipes),"recipes,",len(seen),"batches")
