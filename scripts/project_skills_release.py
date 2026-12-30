#!/usr/bin/env python3
"""Project the Skills catalogue's allocation and all model-version metadata from OpenDEAM."""
from __future__ import annotations
import argparse, csv, hashlib, pathlib, re, subprocess, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent

def replace_once(path: pathlib.Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{path}: expected exactly one occurrence of {old!r}; found {count}")
    path.write_text(text.replace(old, new), encoding="utf-8")

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", type=pathlib.Path, required=True)
    ap.add_argument("--projection-script", type=pathlib.Path, required=True)
    args = ap.parse_args()
    subprocess.run([
        sys.executable, str(args.projection_script), "--model", str(args.model),
        "--pointer", str(ROOT / "metamodel-pointer.yaml"),
        "--catalog-repo", "technehub-labs/dea-catalog-skills"
    ], check=True)
    pointer = yaml.safe_load((ROOT / "metamodel-pointer.yaml").read_text())
    version = pointer["metamodel"]["version"]
    if version != "v0.9.5":
        raise SystemExit(f"refusing unexpected OpenDEAM pin {version}; expected v0.9.5")
    if pointer["metamodel"].get("lifecycle_status") != "planned":
        raise SystemExit("root-model Skill lifecycle changed; stop for a fresh governance review")

    catalog_path = ROOT / "CATALOG.yaml"
    replace_once(catalog_path, "metamodel_version: v0.3.0", f"metamodel_version: {version}")

    records = sorted((ROOT / "entities").rglob("*.yaml"))
    updated = 0
    for path in records:
        content = path.read_text(encoding="utf-8")
        new, count = re.subn(r"(?m)^  metamodel_version: v0\\.3\\.0$", f"  metamodel_version: {version}", content)
        if count != 1:
            raise SystemExit(f"{path}: expected one metadata metamodel_version v0.3.0, found {count}")
        path.write_text(new, encoding="utf-8")
        updated += 1
    if updated != 742:
        raise SystemExit(f"expected 742 Skill records, found {updated}")

    csv_path = ROOT / "ingestion/bulk-742-skills.csv"
    csv_text = csv_path.read_text(encoding="utf-8")
    csv_text, csv_count = re.subn(r",v0\\.3\\.0,", f",{version},", csv_text)
    if csv_count != 742:
        raise SystemExit(f"expected 742 ingestion model pins, found {csv_count}")
    csv_path.write_text(csv_text, encoding="utf-8")
    manifest_path = ROOT / "ingestion/manifest.yaml"
    manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
    manifest["sha256"] = hashlib.sha256(csv_path.read_bytes()).hexdigest()
    manifest_path.write_text(yaml.safe_dump(manifest, sort_keys=False, allow_unicode=True), encoding="utf-8")

    promote = ROOT / "scripts/promote_skills.py"
    replace_once(promote, "metamodel_version: v0.3.0", f"metamodel_version: {version}")

    print(f"Projected OpenDEAM {version}: pointer lifecycle planned; {updated} Skill records and {csv_count} ingestion rows aligned.")
    print("Catalogue lifecycle remains active; schema bundle version remains 1.0.0.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
