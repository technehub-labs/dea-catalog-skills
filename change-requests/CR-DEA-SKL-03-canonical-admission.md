# CR-DEA-SKL-03: Canonical Admission Wave (742 Skills)

| Field | Value |
|---|---|
| CR id | CR-DEA-SKL-03 |
| Owner | Emmanuel A. Otchere |
| Author | Emmanuel A. Otchere |
| **Reviewer** | Emmanuel A. Otchere |
| Status | Proposed |
| Date | 2026-12-06 |
| Scope | dea-catalog-skills (entities, CATALOG.yaml, scripts) |
| Metamodel | dea-metamodel v0.3.0 (`dea:entity-skill`) |
| Related | CR-DEA-SKL-01 (ingestion pipeline), CR-DEA-SKL-02 (interlock completion), CR-DEA-ROL-25 (roles E5 admission wave, same programme), CR-3R (lifecycle vocabulary) |

## Objective

Admit the full 742-record skills corpus to the canonical state: every
`proposed` record graduates to `active` v0.2.0 with its admission recorded
per record, so the catalog carries canonical entities rather than a standing
candidate population.

## Trigger

Portfolio directive (2026-12-05/06): all `dea-catalog-*` repositories are to
hold canonical entities — none left purely proposed/research. Skills held
742 records at `proposed` v0.1.0 since the CR-DEA-SKL-01/02 ingestions; the
demand evidence for each record (the citing roles' `requires` edges) was
already resolved and verified by the CR-DEA-SKL-02 interlock (742/742
resolve), so the admission gate's evidence requirement is met corpus-wide.

## Admission transform (per record)

| Field | Before | After |
|---|---|---|
| `lifecycle_status` | `proposed` | `active` (CR-3R base vocabulary: the admitted operational state) |
| `version` | `0.1.0` | `0.2.0` |
| `metadata.provenance.verification_status` | `unverified` | `verified` (interlock verification, CR-DEA-SKL-02) |
| `metadata.admission` | absent | `{cr: CR-DEA-SKL-03, date, actor, basis}` — basis states the evidence class honestly (demand-recurrence; citing roles records are the per-record evidence) |

Mechanics: new `scripts/promote_skills.py` runs the repo gate first,
promotes every `proposed` record in place (ids and paths untouched — the
CR-MET-024 id-derived layout is preserved byte-for-byte), regenerates each
per-record README and `CATALOG.yaml` (`counts.canonical: 742`,
`catalog.status: active`), then re-runs the gate.

## Evidence basis

Each record's evidence is its carried demand: `metadata.required_by`
(batch_roles citing roles, admitted_roles admitted to date, example_role).
The evidence class is demand-recurrence — the same class the roles catalog
uses for its E1 stage — verified corpus-wide by CR-DEA-SKL-02's 742/742
interlock. No new evidence is invented by this CR; the admission records
the completion of the ladder the ingestion established.

## Acceptance criteria

1. `python3 scripts/promote_skills.py` completes: 742 promoted, 0 skipped.
2. Post-run `scripts/validate_ingestion.py` exits 0 (all 6 gates, including
   schema validation of every promoted record against the vendored
   `skill.schema.json` — `active` is in the CR-3R base enum).
3. `CATALOG.yaml` shows `counts: {entities: 742, canonical: 742}` and
   `status: active`; every entity entry is `lifecycle_status: active`
   v0.2.0 at its unchanged id-derived path.
4. Spot check: a promoted record carries `metadata.admission` with the CR id,
   date, actor and basis; its README lifecycle line reads `active (v0.2.0)`.
5. CI green on the PR (validate-allocation).

## NOT-List

- Does NOT change any record id, path, shard, description, industries,
  skill_kind or demand counts — ids are assignment-once and the layout is
  id-derived.
- Does NOT invent new evidence: the admission cites the existing demand
  provenance carried since CR-DEA-SKL-01 and verified by CR-DEA-SKL-02.
- Does NOT widen the lifecycle vocabulary: `active` is the CR-3R base enum
  value the vendored schema already accepts.
- Does NOT touch the roles side of the interlock (roles admission is
  CR-DEA-ROL-25, separate repo).
- Does NOT add stored relationship edges (CR-2 S7/S8: the SKL→ROL
  "required by" view stays generated, demand travels in metadata).
