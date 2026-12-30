#!/usr/bin/env python3
"""Validate the published Skills catalogue index against canonical entity files.

The ingestion validator checks source-manifest integrity, candidate row
constraints, sharded paths and the vendored Skill schema. This validator
checks catalogue identity and compatibility metadata across CATALOG.yaml,
metamodel-pointer.yaml, the ingestion source and the 742 admitted entities.
The OpenDEAM root-model pin in metamodel-pointer.yaml is validated separately
by the reusable allocation workflow.
"""
from __future__ import annotations

import csv
import pathlib
import re
import sys

try:
    import yaml
except ImportError:
    sys.exit("PyYAML required: pip install pyyaml")

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _catalog  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPOSITORY = "technehub-labs/dea-catalog-skills"


def main() -> int:
    problems: list[str] = []

    catalog_path = ROOT / "CATALOG.yaml"
    pointer_path = ROOT / "metamodel-pointer.yaml"
    catalog_doc = yaml.safe_load(catalog_path.read_text()) or {}
    pointer_doc = yaml.safe_load(pointer_path.read_text()) or {}
    catalog = catalog_doc.get("catalog") or {}
    pointer_model = pointer_doc.get("metamodel") or {}
    pointer_catalog = pointer_doc.get("catalog") or {}

    if catalog.get("repo") != REPOSITORY:
        problems.append(f"CATALOG.yaml repo must be {REPOSITORY}")
    if catalog.get("abbreviation") != "SKL":
        problems.append("CATALOG.yaml abbreviation must be SKL")
    if catalog.get("entity_id") != "dea:entity-skill":
        problems.append("CATALOG.yaml entity_id must be dea:entity-skill")
    if catalog.get("status") != "active":
        problems.append("CATALOG.yaml catalogue status must be active")
    if pointer_catalog.get("repo") != REPOSITORY:
        problems.append(f"metamodel-pointer.yaml repo must be {REPOSITORY}")
    if pointer_catalog.get("status") != catalog.get("status"):
        problems.append("catalogue status differs between CATALOG.yaml and metamodel-pointer.yaml")
    if pointer_model.get("entity_id") != catalog.get("entity_id"):
        problems.append("entity_id differs between CATALOG.yaml and metamodel-pointer.yaml")
    # CATALOG compatibility metadata is not the OpenDEAM root-model pin in pointer_model.version.
    # The reusable validate-allocation workflow owns that separate root-model check.
    compatibility_version = catalog.get("metamodel_version")
    if not isinstance(compatibility_version, str) or not re.fullmatch(r"v\d+\.\d+\.\d+(?:-[a-z0-9.]+)?", compatibility_version):
        problems.append("CATALOG.yaml metamodel_version must be a well-formed catalogue compatibility version")

    records = list(_catalog.load_skills())
    records_by_id = {}
    for record in records:
        skill_id = record.get("id")
        if not skill_id:
            problems.append("entity file has no id")
            continue
        if skill_id in records_by_id:
            problems.append(f"duplicate entity id in files: {skill_id}")
            continue
        records_by_id[skill_id] = record

        if record.get("type") != "Skill":
            problems.append(f"{skill_id}: type must be Skill")
        metadata = record.get("metadata") or {}
        if metadata.get("catalog") != REPOSITORY:
            problems.append(f"{skill_id}: metadata.catalog must be {REPOSITORY}")
        if metadata.get("metamodel_version") != catalog.get("metamodel_version"):
            problems.append(f"{skill_id}: metadata metamodel_version differs from CATALOG.yaml")

    # The ingestion source is a generator input; it must carry the same catalogue compatibility metadata as published records.
    with _catalog.INGESTION_CSV.open(newline="", encoding="utf-8") as source_file:
        source_rows = list(csv.DictReader(source_file))
    for row in source_rows:
        if row.get("metamodel_version") != catalog.get("metamodel_version"):
            problems.append(f"{row.get('id')}: ingestion metamodel_version differs from CATALOG.yaml")

    entries = catalog.get("entities") or []
    entries_by_id = {}
    for entry in entries:
        if not isinstance(entry, dict) or not entry.get("id"):
            problems.append("CATALOG.yaml contains an entity entry without an id")
            continue
        skill_id = entry["id"]
        if skill_id in entries_by_id:
            problems.append(f"duplicate entity id in CATALOG.yaml: {skill_id}")
            continue
        entries_by_id[skill_id] = entry

        expected_path = _catalog.record_relpath(skill_id)
        if entry.get("path") != expected_path:
            problems.append(f"{skill_id}: index path must be {expected_path}")
        record = records_by_id.get(skill_id)
        if record is None:
            problems.append(f"{skill_id}: indexed entity file is missing")
            continue
        if entry.get("lifecycle_status") != record.get("lifecycle_status"):
            problems.append(f"{skill_id}: indexed lifecycle_status differs from entity")
        if str(entry.get("version")) != str(record.get("version")):
            problems.append(f"{skill_id}: indexed version differs from entity")

    file_ids = set(records_by_id)
    index_ids = set(entries_by_id)
    for skill_id in sorted(file_ids - index_ids):
        problems.append(f"{skill_id}: entity file is not indexed in CATALOG.yaml")
    for skill_id in sorted(index_ids - file_ids):
        problems.append(f"{skill_id}: CATALOG.yaml entry has no entity file")

    counts = catalog.get("counts") or {}
    canonical = sum(1 for record in records if record.get("lifecycle_status") == "active")
    if counts.get("entities") != len(records):
        problems.append(f"catalogue entity count {counts.get('entities')} != {len(records)} files")
    if counts.get("canonical") != canonical:
        problems.append(f"catalogue canonical count {counts.get('canonical')} != {canonical} active records")
    if len(entries) != len(records):
        problems.append(f"catalogue index has {len(entries)} entries != {len(records)} entity files")

    if problems:
        for problem in problems:
            print(f"FAIL {problem}")
        print(f"validate_catalog: {len(problems)} failure(s)")
        return 1

    print(
        f"validate_catalog: {len(records)} unique Skill files, "
        f"{len(entries)} indexed entities, {canonical} canonical; "
        "CATALOG.yaml and metamodel-pointer.yaml agree"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
