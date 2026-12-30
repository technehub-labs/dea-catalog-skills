# DEA Skill Catalogue

> Canonical catalogue of **Skill** entities for the Open Digital Enterprise Architecture Metamodel (OpenDEAM).

## Purpose and architectural position

This repository is the authoritative source for Skill identities and Skill definitions used across the DEA catalogue ecosystem. A Skill describes a competency an individual Actor possesses or may need to develop. It is distinct from a **BusinessCapability**: a Skill is an individual-level competency, while a BusinessCapability describes an enterprise's potential to achieve an effect.

The catalogue is a semantic content layer, not a role catalogue, an Actor register, a competency-assessment system, or a runtime measurement store. Consumers reference the canonical Skill identifier; they do not create local copies of Skill definitions.

## Current catalogue state

- **Entity type:** `dea:entity-skill` (`SKL`)
- **Allocation:** L3 — People, Skills & Culture
- **Legacy OpenDEAM consumer pin:** `v0.3.0` (ADR-0003); current root-model release is `v0.9.5`. Pin/projection alignment is pending [issue #12](https://github.com/technehub-labs/dea-catalog-skills/issues/12).
- **Root-model allocation lifecycle:** `planned` in OpenDEAM `v0.9.5`; this is distinct from the catalogue's active content lifecycle.
- **Vendored Skill schema bundle:** `1.0.0`; this schema version is distinct from the OpenDEAM root-model version.
- **Catalogue status:** active
- **Canonical records:** 742 active Skills
- **Admission:** CR-DEA-SKL-03; the corpus was promoted to active `0.2.0` on 2026-12-06.
- **Machine-readable index:** [`CATALOG.yaml`](./CATALOG.yaml)

The index is the authoritative published inventory and supplies each canonical ID, lifecycle state, version and id-derived record path. The current catalogue content is active, but its allocation pointer and entity metadata still carry the legacy `v0.3.0` model pin; do not interpret the green legacy allocation workflow as current-release conformance.

## Semantic relationships and ownership

Relationships are typed and directed by the metamodel. The owning catalogue stores its side of a relationship; inverse views are derived rather than independently asserted.

| Relationship | Canonical assertion | Ownership and use |
|---|---|---|
| `dea:requires` / `dea:required-by` | Role → Skill / Skill ← Role | Stored on the Role record in [`dea-catalog-roles`](https://github.com/technehub-labs/dea-catalog-roles). The Skills-side “required by” view is derived. |
| `dea:fulfills` | Actor → Role | Stored on the Actor side; expresses that an Actor fulfils a canonical Role. It does not assert individual possession of every Skill required by that Role. |
| `dea:has-skill` | Agent → AgentSkill | Agentic-profile relationship only. It is not an Actor → Skill relationship; `AgentSkill` and business-profile `Skill` are distinct entity types. |
| `dea:contributes-to` | Skill → BusinessCapability | A proposed metamodel extension tracked in [`dea-metamodel#226`](https://github.com/technehub-labs/dea-metamodel/issues/226). Do not publish this edge as normative until the metamodel change is ratified and its schema/tooling cascade is complete. |

A Skill record does not establish that a particular Actor possesses it, that a Role requires it, or that it has caused a Capability outcome. Role requirements are asserted by Role → Skill `dea:requires`; Actor → Role `dea:fulfills` does not imply Actor possession. The current metamodel has no normative Actor → Skill possession relationship. The similarly named `dea:has-skill` is constrained to Agent → AgentSkill. This semantic gap is tracked in [dea-metamodel#251](https://github.com/technehub-labs/dea-metamodel/issues/251). The relationship-instance lifecycle and provenance are independent of both endpoint entity lifecycles: a `proposed` or `planned` edge must not be interpreted as a current relationship merely because its source and target entities are active.

## Record structure and lifecycle

Canonical records are stored in the CR-MET-024 sharded layout:

```text
entities/v1-alpha/<shard>/<skill-id>/<skill-id>.yaml
```

The path is derived from the canonical identifier. Do not rename IDs or move records independently of the storage-layout contract.

Skill instances validate against the vendored Skill schema in [`schemas/skill.schema.json`](./schemas/skill.schema.json), with shared entity and relationship schemas under [`schemas/`](./schemas/). The normative entity and relationship definitions remain in [`dea-metamodel`](https://github.com/technehub-labs/dea-metamodel); vendored schemas are validation inputs, not an independent semantic authority.

Lifecycle transitions and admission evidence are governed through this repository's change-request process. The current corpus is active; new candidate Skills must still pass evidence, distinctness, semantic, architectural and schema/conformance review before admission. A consumer request or a generated demand list is evidence of demand, not by itself evidence that a new Skill is distinct or admissible.

## Cross-catalogue integrity

The Role catalogue consumes Skills through canonical `skills:` identifiers. Its cross-catalogue validator reads the published Skills inventory from `CATALOG.yaml` (or the entity tree fallback) and fails when a referenced ID contradicts that inventory. The completed CR-DEA-SKL-02 interlock recorded 742 distinct Skill targets resolving to 742 published records. A fresh Roles `validate-entities` run on 2026-12-30 also checked 2,470 Role → Skill target references across those 742 distinct IDs, with zero failures and zero warnings. Both results establish **identity resolution**, not proof that every referencing relationship is current or evidentially approved.

The Actors catalogue must not use `dea:has-skill` to consume business-profile Skill identities: the normative registry constrains that relationship to Agent → AgentSkill. Until [dea-metamodel#251](https://github.com/technehub-labs/dea-metamodel/issues/251) resolves the business-profile possession semantics, Actor capabilities remain descriptive or are represented through the currently valid Actor → Role `dea:fulfills` relationship. Role requirements must not be treated as proof of individual possession.

Cross-catalogue references are one-way and source-owned; they are not runtime lookups and do not create back-references in the target catalogue. The Role → Skill check currently resolves against the Skills default branch rather than an owner-approved immutable snapshot pair. The latest observed run is [Roles workflow run 52722781145](https://github.com/technehub-labs/dea-catalog-roles/actions/runs/52722781145), on Roles commit `74256cfef8c0a6274a50bcb2ce80dcc2b91a5e9a` and Skills main commit `c8e66ce75f9e6e63fe0eaef563456aea595f2f4a`. Skills and Roles are not yet enrolled in the central CR-024 adoption/pin registers. This is tracked in [issue #10](https://github.com/technehub-labs/dea-catalog-skills/issues/10); do not treat the historical 742/742 interlock as a pin-qualified release. Upstream changes trigger the applicable referential-integrity revalidation; they do not retroactively rewrite rooted identity.

## How to use this catalogue

1. Find the Skill by canonical ID in [`CATALOG.yaml`](./CATALOG.yaml).
2. Read the record at its indexed path and check its lifecycle state and version.
3. Reference that ID from the source entity's typed relationship instance.
4. Pin the approved catalogue revision in the consuming artefact or release manifest.
5. Run the relevant catalogue and cross-catalogue conformance gates before promoting or releasing the consumer record.

Do not store inverse `required_by` assertions here, invent a `skills:` ID in a consuming repository, or resolve catalogue references dynamically at runtime.

## Related repositories

- [dea-metamodel](https://github.com/technehub-labs/dea-metamodel) — normative entity, relationship and schema definitions.
- [dea-catalog-roles](https://github.com/technehub-labs/dea-catalog-roles) — canonical Role records and Role → Skill requirements.
- [dea-catalog-actors](https://github.com/technehub-labs/dea-catalog-actors) — canonical Actor records and evidenced Actor → Skill possession.
- [dea-metaframework](https://github.com/technehub-labs/dea-metaframework) — catalogue storage and conformance conventions.

## Licence

Apache 2.0 — see [`LICENSE`](./LICENSE) and [`NOTICE`](./NOTICE).
