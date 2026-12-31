# CR-DEA-SKL-04: Inherit the normative Skill definition

| Field | Value |
|---|---|
| CR id | CR-DEA-SKL-04 |
| Owner | Emmanuel A. Otchere |
| Author | OpenDEA architecture programme |
| Reviewer | Emmanuel A. Otchere |
| Status | Proposed |
| Date | 2026-12-31 |
| Scope | Skill class-definition alignment, catalogue record-definition contract, schema and validation |
| Normative source | `technehub-labs/dea-metamodel`, `metamodel/dea-metamodel.yaml`, entity `dea:Skill` |
| Related | CR-DEA-SKL-01, CR-DEA-SKL-03; CR-MET-033; `dea-catalog-concepts` |

## 1. Objective

Ensure that every Skill definition published by this catalogue is a faithful specialization of the normative meaning of `dea:Skill` in the OpenDEA metamodel. The catalogue may add domain-specific scope and context, but it must not redefine the entity's semantic category or contradict its individual-Actor orientation.

## 2. Normative semantic source

The authoritative metamodel entry for `dea:Skill` defines it as:

> A capability an individual Actor possesses or must develop. Distinct from Business Capability, which belongs to the enterprise, not a person.

This is the class-level semantic invariant. The catalogue schema's class description must reproduce that definition without introducing a competing interpretation or stale allocation/version wording.

The metamodel's `dea:Concept` is a separate entity type: a canonical, definable unit of meaning linked through the semantic dimension. The Concepts entity schema has a required `definition` property. That property is not automatically inherited by every metamodel entity. Skill remains `dea:Skill`, not `dea:Concept`; this CR does not reclassify Skills as Concepts or add an unapproved `definition` property to the Skill entity schema.

## 3. Class definition and record specialization

Two semantic levels must remain distinct:

1. **Class-level definition** — the invariant meaning of the entity type, inherited verbatim from `dea:Skill` in the normative metamodel.
2. **Record-level description** — a contextual specialization of that meaning for a particular canonical Skill, expressed through the existing Skill schema `description` property.

A record-level description MUST:
- describe a kind of competence attributable to an individual Actor, or that an individual Actor may develop;
- identify the specific subject, practice, method, or outcome domain that distinguishes the Skill;
- remain within the individual competency category established by the class definition;
- avoid asserting that a particular Actor possesses the Skill;
- avoid asserting proficiency, assessment outcome, credential, qualification, or certification without the relevant separately governed evidence/model;
- avoid describing an enterprise BusinessCapability, Role, Process, Activity, job title, product, technology asset, or learning course as though it were itself a Skill.

A description MAY explain the work context in which the competence is relevant. Such context does not change the semantic subject: the Skill remains an individual-level competency.

## 4. Relationship and assessment boundaries

CR-MET-033 establishes `dea:possesses-skill` as the business-profile Actor → Skill possession assertion and reuses the existing Assessment profile for proficiency evaluation. The catalogue definition must not collapse these separate concerns:

- `dea:requires`: Role → Skill requirement;
- `dea:fulfills`: Actor → Role fulfilment;
- `dea:possesses-skill`: Actor → Skill possession;
- Assessment profile: framework-governed evaluation of a Skill for an Actor.

Role fulfilment plus Role requirements MUST NOT be used to infer possession. A Skill description is not a person-level possession assertion or an assessment result.

## 5. Implementation sequence

1. Align the vendored Skill schema's class description with the exact normative `dea:Skill` definition.
2. Publish this record-definition contract and link it from the catalogue README.
3. Audit all 742 active Skill descriptions against the contract; report exceptions before rewriting them.
4. Define a deterministic, reviewable normalization method for any descriptions that fail the audit. Preserve IDs, names, lifecycle, versions, provenance, demand evidence and source ownership.
5. Add conformance validation so future Skill descriptions cannot drift outside the class-level semantic boundary.
6. Run the full catalogue validation and CI on the exact implementation commit.

## 6. Acceptance criteria

- The vendored Skill schema class description matches the normative `dea:Skill` definition exactly.
- Documentation distinguishes the Skill class definition from each record's contextual description.
- Documentation explicitly distinguishes `dea:Skill` from `dea:Concept`; no Concept-only property is added to Skill without a metamodel CR.
- All 742 record descriptions are audited and exceptions are reported with canonical IDs.
- Any proposed corpus normalization is deterministic, reviewable, and preserves all non-description fields byte-for-byte where feasible.
- A conformance check enforces the class-level definition contract for future changes.
- Existing schema, ingestion, catalogue-index and allocation validations pass on the exact PR commit.

## 7. Explicit non-goals

- Does not change the normative metamodel or the definition of `dea:Skill`.
- Does not reclassify Skill as Concept or move Skill into the semantic-dimension allocation.
- Does not add a `definition` field to Skill records; the current Skill schema's `description` remains the record-level descriptive property.
- Does not change Skill IDs, names, lifecycle states, versions, provenance, demand metadata, Role → Skill relationships or catalogue counts.
- Does not infer Actor possession, proficiency, qualification or certification.
- Does not alter the OpenDEAM v0.9.5 allocation pointer or resolve catalogue compatibility metadata issue #15.
