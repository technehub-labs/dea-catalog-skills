#!/usr/bin/env python3
"""Restore the distinct OpenDEAM root pin and catalogue compatibility metadata."""
from __future__ import annotations
import csv, hashlib, pathlib, re, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent

def replace_once(path: pathlib.Path, old: str, new: str) -> None:
    content = path.read_text(encoding="utf-8")
    count = content.count(old)
    if count != 1:
        raise SystemExit(f"{path}: expected one occurrence of {old!r}, found {count}")
    path.write_text(content.replace(old, new), encoding="utf-8")

def main() -> int:
    pointer = yaml.safe_load((ROOT / "metamodel-pointer.yaml").read_text(encoding="utf-8"))
    if pointer["metamodel"]["version"] != "v0.9.5":
        raise SystemExit("Skills root-model pointer must remain projected from OpenDEAM v0.9.5")
    if pointer["metamodel"].get("lifecycle_status") != "planned":
        raise SystemExit("unexpected root-model lifecycle; stop for governance review")

    replace_once(ROOT / "CATALOG.yaml", "metamodel_version: v0.9.5", "metamodel_version: v0.3.0")
    record_files = sorted((ROOT / "entities").rglob("*.yaml"))
    changed = 0
    for path in record_files:
        content = path.read_text(encoding="utf-8")
        updated, count = re.subn(r"(?m)^  metamodel_version: v0\.9\.5$", "  metamodel_version: v0.3.0", content)
        if count != 1:
            raise SystemExit(f"{path}: expected one catalogue compatibility value v0.9.5, found {count}")
        path.write_text(updated, encoding="utf-8")
        changed += 1
    if changed != 742:
        raise SystemExit(f"expected 742 Skill records, found {changed}")

    csv_path = ROOT / "ingestion/bulk-742-skills.csv"
    csv_text, csv_count = re.subn(r",v0\.9\.5,", ",v0.3.0,", csv_path.read_text(encoding="utf-8"))
    if csv_count != 742:
        raise SystemExit(f"expected 742 ingestion compatibility values, found {csv_count}")
    csv_path.write_text(csv_text, encoding="utf-8")
    manifest_path = ROOT / "ingestion/manifest.yaml"
    manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
    manifest["sha256"] = hashlib.sha256(csv_path.read_bytes()).hexdigest()
    manifest_path.write_text(yaml.safe_dump(manifest, sort_keys=False, allow_unicode=True), encoding="utf-8")

    replace_once(ROOT / "scripts/promote_skills.py", "metamodel_version: v0.9.5", "metamodel_version: v0.3.0")

    readme = ROOT / "README.md"
    content = readme.read_text(encoding="utf-8")
    anchor = "- **OpenDEAM consumer pin:** `v0.9.5`, projected from the authorised root-model release.\n"
    if anchor not in content:
        raise SystemExit("README OpenDEAM pin anchor missing")
    content = content.replace(anchor, anchor + "- **Catalogue compatibility metadata:** `v0.3.0` in `CATALOG.yaml`, Skill record metadata and ingestion source; this is not the OpenDEAM root-model release pin.\n")
    readme.write_text(content, encoding="utf-8")

    dep = ROOT / "dependencies.yaml"
    d = dep.read_text(encoding="utf-8")
    old = "# OpenDEAM consumer allocation projected from the authorised v0.9.5 release.\n"
    if old not in d:
        raise SystemExit("dependencies.yaml OpenDEAM pin note missing")
    dep.write_text(d.replace(old, old + "# Catalogue compatibility metadata remains v0.3.0 and is independently governed.\n"), encoding="utf-8")

    print(f"OK: pointer remains OpenDEAM v0.9.5 / planned; {changed} records, {csv_count} ingestion rows and CATALOG compatibility metadata remain v0.3.0.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
