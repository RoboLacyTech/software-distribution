"""Validate catalog.json, every product manifest and hub/hub.json.

Checks:
  - catalog.json, each manifest and hub/hub.json against their JSON Schemas
  - no duplicate product ids; every catalog entry has an existing, valid manifest
  - manifest id/type match the catalog and the folder (applications/ or tools/)
  - no manifest folder missing from the catalog
  - releases: unique versions, tag == <id>-v<version>, url == .../download/<tag>/<fileName>,
    latest points to a stable release
  - package file names match their type; exe/msi and deb packages have a detection rule
  - comingSoon is not combined with a published stable release
  - hub news and videos: unique ids and existing products
  - local icons, banners and images referenced through raw.githubusercontent.com exist

Usage: python scripts/validate.py   (requires: pip install jsonschema)
"""

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
RAW_PREFIX = "https://raw.githubusercontent.com/RoboLacyTech/software-distribution/main/"
DOWNLOAD_PREFIX = "https://github.com/RoboLacyTech/software-distribution/releases/download/"

HUB_ID = "robolacytech-hub"

errors: list[str] = []


def load(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        errors.append(f"{path.relative_to(ROOT)}: cannot read JSON ({e})")
        return None


def validator(name: str) -> Draft202012Validator:
    schema = load(ROOT / "schemas" / name)
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


def schema_errors(v: Draft202012Validator, data, label: str) -> bool:
    found = sorted(v.iter_errors(data), key=lambda e: list(e.absolute_path))
    for e in found:
        where = "/".join(str(p) for p in e.absolute_path) or "(root)"
        errors.append(f"{label}: {where}: {e.message}")
    return not found


def check_asset(url: str | None, label: str) -> None:
    if url and url.startswith(RAW_PREFIX) and not (ROOT / url[len(RAW_PREFIX):]).is_file():
        errors.append(f"{label}: file not found: {url[len(RAW_PREFIX):]}")


def check_releases(m: dict, label: str) -> None:
    versions = [r["version"] for r in m["releases"]]
    for v in {v for v in versions if versions.count(v) > 1}:
        errors.append(f"{label}: duplicate release version {v}")
    for r in m["releases"]:
        tag = f"{m['id']}-v{r['version']}"
        if r["tag"] != tag:
            errors.append(f"{label}: release {r['version']}: tag must be '{tag}'")
        for p in r["packages"]:
            url = f"{DOWNLOAD_PREFIX}{tag}/{p['fileName']}"
            if p["url"] != url:
                errors.append(f"{label}: release {r['version']}: url must be '{url}'")
            if not p["fileName"].lower().endswith("." + p["packageType"]):
                errors.append(f"{label}: release {r['version']}: {p['fileName']} is not a {p['packageType']} file")
            check_detection(m, p, label)
    latest = m["latest"]
    if latest is not None and not any(r["version"] == latest and r["channel"] == "stable" for r in m["releases"]):
        errors.append(f"{label}: latest '{latest}' is not a stable release in releases")
    if latest is not None and m.get("comingSoon"):
        errors.append(f"{label}: comingSoon must be removed once a stable release is published")


def check_detection(m: dict, package: dict, label: str) -> None:
    """Without a rule, the Hub cannot tell whether an installer worked. The Hub itself updates on its own."""
    if m["id"] == HUB_ID:
        return
    rule = {"exe": ("windows", "innoAppId"), "msi": ("windows", "innoAppId"), "deb": ("linux", "debName")}.get(package["packageType"])
    if rule and not ((m.get("detection") or {}).get(rule[0]) or {}).get(rule[1]):
        errors.append(f"{label}: {package['fileName']} needs detection.{rule[0]}.{rule[1]}")


def check_hub(ids: list[str]) -> None:
    label = "hub/hub.json"
    if not (ROOT / label).is_file():
        return
    hub = load(ROOT / label)
    if hub is None or not schema_errors(validator("hub.schema.json"), hub, label):
        return
    news = [n["id"] for n in hub["news"]]
    for dup in sorted({i for i in news if news.count(i) > 1}):
        errors.append(f"{label}: duplicate news id '{dup}'")
    for n in hub["news"]:
        if n.get("productId") and n["productId"] not in ids:
            errors.append(f"{label}: {n['id']}: unknown product '{n['productId']}'")
        check_asset(n.get("image"), f"{label}: {n['id']}")
    videos = [v["id"] for v in hub.get("videos", [])]
    for dup in sorted({i for i in videos if videos.count(i) > 1}):
        errors.append(f"{label}: duplicate video '{dup}'")
    for v in hub.get("videos", []):
        for product in v.get("products", []):
            if product not in ids:
                errors.append(f"{label}: video {v['id']}: unknown product '{product}'")


def main() -> int:
    catalog_v = validator("catalog.schema.json")
    manifest_v = validator("manifest.schema.json")

    catalog = load(ROOT / "catalog.json")
    if catalog is None or not schema_errors(catalog_v, catalog, "catalog.json"):
        return report()

    ids = [p["id"] for p in catalog["products"]]
    for dup in sorted({i for i in ids if ids.count(i) > 1}):
        errors.append(f"catalog.json: duplicate product id '{dup}'")

    listed = set()
    for p in catalog["products"]:
        label = p["manifest"]
        path = ROOT / p["manifest"]
        listed.add(path.resolve())
        check_asset(p.get("icon"), f"catalog.json: {p['id']}")

        folder = path.parent
        if folder.name != p["id"]:
            errors.append(f"catalog.json: {p['id']}: manifest folder must be named '{p['id']}'")
        expected_dir = "applications" if p["type"] == "application" else "tools"
        if folder.parent.name != expected_dir:
            errors.append(f"catalog.json: {p['id']}: type '{p['type']}' belongs in {expected_dir}/")

        if not path.is_file():
            errors.append(f"catalog.json: {p['id']}: manifest not found: {p['manifest']}")
            continue
        m = load(path)
        if m is None or not schema_errors(manifest_v, m, label):
            continue
        if m["id"] != p["id"]:
            errors.append(f"{label}: id '{m['id']}' does not match catalog id '{p['id']}'")
        if m["type"] != p["type"]:
            errors.append(f"{label}: type '{m['type']}' does not match catalog type '{p['type']}'")
        if m["schemaVersion"] != catalog["schemaVersion"]:
            errors.append(f"{label}: schemaVersion differs from catalog.json")
        check_asset(m.get("icon"), label)
        check_asset(m.get("banner"), label)
        for screenshot in m.get("screenshots", []):
            check_asset(screenshot, label)
        check_releases(m, label)

    for path in sorted([*ROOT.glob("applications/*/manifest.json"), *ROOT.glob("tools/*/manifest.json")]):
        if path.resolve() not in listed:
            errors.append(f"{path.relative_to(ROOT).as_posix()}: not listed in catalog.json")

    check_hub(ids)

    if not errors:
        print(f"OK: catalog.json, hub.json and {len(catalog['products'])} manifest(s) are valid.")
    return report()


def report() -> int:
    for e in errors:
        print(f"::error::{e}" if "GITHUB_ACTIONS" in __import__("os").environ else f"ERROR: {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
