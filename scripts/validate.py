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

# Drafts are versioned separately from formal recipes. They can be incomplete.
import re
from urllib.parse import unquote, urlsplit
drafts = set()
for p in (root / "products").rglob("drafts/*.yaml"):
    d = load(p)
    pid = d["product_id"]
    version = d["draft_version"]
    assert pid in products and load(p.parent.parent / "product.yaml")["product_id"] == pid, p
    assert isinstance(version, str) and re.fullmatch(r"0\.\d+\.\d+", version), p
    assert (pid, version) not in drafts and d["status"] == "DRAFT", p
    drafts.add((pid, version))
    def check_refs(value):
        if isinstance(value, dict):
            if value.get("material_id") is not None:
                assert value["material_id"] in materials, (p, value["material_id"])
            if value.get("planned_lot"):
                assert lots.get(value["planned_lot"]) == value.get("material_id"), (p, value)
            for k, v in value.items():
                if k.endswith("_ref") and isinstance(v, str) and v.startswith(("products/", "manufacturing/", "materials/", "quality/", "research/")):
                    assert (root / v).exists(), (p, k, v)
                check_refs(v)
        elif isinstance(value, list):
            for v in value:
                check_refs(v)
    check_refs(d)
    if d.get("basis") == "total_formula":
        assert abs(sum(i["percent"] for i in d["ingredients"]) - 100) < 0.001, p
        if d.get("pilot_total_g") is not None:
            assert abs(sum(i["target_g"] for i in d["ingredients"]) - d["pilot_total_g"]) < 0.001, p
            assert all(abs(i["target_g"] - d["pilot_total_g"] * i["percent"] / 100) < 0.011 for i in d["ingredients"]), p
print("Validated", len(drafts), "draft versions")

# Validate local Markdown link/image destinations; external URLs and heading
# fragments are not dereferenced. Preserve YAML/JSON IDs as machine data.
link_pattern = re.compile(r"!?\[[^\]\n]*\]\(([^\s)]+)\)")
checked = 0
for p in root.rglob("*.md"):
    if ".git" in p.parts:
        continue
    fenced = False
    for line in p.read_text(encoding="utf-8").splitlines():
        if re.match(r"^\s*(```|~~~)", line):
            fenced = not fenced
            continue
        if fenced:
            continue
        for match in link_pattern.finditer(line):
            url = urlsplit(match[1])
            if url.scheme or url.netloc or not url.path:
                continue
            target = p.parent / unquote(url.path)
            assert target.resolve().is_relative_to(root), (p, match[1])
            assert target.exists(), (p, match[1])
            checked += 1
print("Validated", checked, "local Markdown link destinations")
