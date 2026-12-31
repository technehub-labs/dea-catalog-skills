# Skill Catalogue

*Open Digital Enterprise Architecture (OpenDEA) · People, Skills & Culture · L3*

> **The authoritative OpenDEA catalogue of canonical Skill entities.** This repository defines and publishes reusable Skill identities and descriptions so that enterprise architecture, workforce design, role modelling, capability development and other governed consumers can refer to the same semantic concepts.

[![OpenDEAM allocation](https://img.shields.io/badge/OpenDEAM-v0.9.5-315b85)](./metamodel-pointer.yaml)
[![Catalogue](https://img.shields.io/badge/catalogue-742%20active%20records-287a55)](./CATALOG.yaml)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue)](./LICENSE)

---

## 1. What is a Skill?

A **Skill** is a catalogued, individual-level competency: a capability that an individual Actor possesses or may need to develop. It represents a recognisable kind of know-how or applied competence that can be relevant to performing work in a defined domain or context.

A Skill is not simply a topic someone knows, a task someone has been assigned, a job title, a process, a qualification, or an organisational capability. It is a reusable semantic description of *what a person can do, or needs to become able to do*, which can be referenced consistently across enterprise models.

The catalogue definition deliberately separates the identity of a Skill from claims about a particular person:

- A **Skill entity** defines the competency concept.
- An **Actor** is an individual or other actor entity in the enterprise model.
- A **Role** describes a position of responsibility or participation and may require one or more Skills.
- A **relationship instance** states a governed assertion between identified entities, with its own status and provenance.
- An **assessment or evidence record** (where a consuming solution provides one) records an observation about a particular Actor; it is not created merely by referencing a Skill.

The normative OpenDEA metamodel defines `dea:Skill` as: **“A capability an individual Actor possesses or must develop. Distinct from Business Capability, which belongs to the enterprise, not a person.”** This class-level definition governs every record in this catalogue. Each record's `description` is a contextual specialization of that meaning, not a replacement for it. Skill remains distinct from `dea:Concept`: the Concept entity's `definition` property is not automatically inherited by every entity type. See the [Skill definition contract](./docs/skill-definition-contract.md) and [CR-DEA-SKL-04](./change-requests/CR-DEA-SKL-04-metamodel-definition-inheritance.md).

### Why a canonical Skill catalogue?

Without shared identities, different models and systems can use near-synonyms for the same competency, or reuse the same label for materially different competencies. This weakens workforce analysis, role comparison, learning investment, sourcing decisions and traceability.

A governed catalogue provides:

1. **Semantic consistency** — a stable identity and definition for each admitted Skill.
2. **Reusability** — one Skill can be referenced by many Roles and in different enterprise contexts.
3. **Traceability** — definitions, lifecycle decisions, provenance and changes can be inspected.
4. **Interoperability** — consumers exchange canonical identifiers rather than relying on local labels.
5. **Decision support** — Skills can provide a common vocabulary for workforce, operating-model and capability-development analysis without pretending that a catalogue entry is an assessment.

## 2. Conceptual boundaries

Skills sit within a wider semantic system. The constructs below are related, but they answer different questions.

| Construct | What it describes | Typical question |
|---|---|---|
| **Skill** | An individual-level competency | What kind of competence is relevant or required? |
| **Actor** | An actor participating in the enterprise | Which person or actor is in scope? |
| **Role** | A defined responsibility/participation position | What responsibilities does the role carry? |
| **BusinessCapability** | An enterprise's attributable potential to achieve an effect | What must the enterprise be able to accomplish? |
| **BusinessProcess / Activity** | Work performed to produce an outcome | What work is performed, and how? |
| **Qualification / credential** | A formally recognised award or attestation | What has been formally certified? |
| **Proficiency / assessment** | A level or judgement supported by an assessment method and evidence | How well has an Actor demonstrated a Skill? |
| **AgentSkill** | A Skill-like construct in the agentic profile | What agent-specific skill is declared for an Agent? |

A qualification may provide evidence relevant to a Skill, but it is not the Skill itself. A process may use Skills, but a Skill is not a process step. A BusinessCapability may depend on people, processes, information and technology; it is not reducible to a list of individual Skills.

### A simple mental model

A Role can require Skills. An Actor can fulfil a Role. These assertions are useful for role design and workforce planning, but they do **not** prove that the Actor personally possesses every Skill required by the Role.

```mermaid
flowchart LR
    A["Actor"] -->|"fulfils · dea:fulfills"| R["Role"]
    R -->|"requires · dea:requires"| S["Skill"]
    S -.->|"does not prove"| A
    C["BusinessCapability"] ---|"enterprise-level construct"| X["Organisation"]
```

*Figure 1 — Distinguish the Actor–Role and Role–Skill assertions from an individual Skill assessment.*

## 3. Placement in the OpenDEA architecture

This repository is a **semantic content catalogue** within the OpenDEA ecosystem. It is not the authority for the underlying metamodel rules, nor is it a runtime service.

The architectural responsibilities are separated deliberately:

- **OpenDEA architecture framework / OpenDEAM root model** establishes the architectural structure and allocation of model concepts.
- **dea-metamodel** defines normative entity types, relationships, constraints and shared semantics.
- **dea-metaframework** establishes the reusable framework conventions for catalogue structure, storage, governance and conformance.
- **dea-catalog-skills** publishes canonical Skill identities and their governed descriptions.
- **Consuming catalogues and solutions** reference those identities for their own domain assertions and use cases.

```mermaid
flowchart TB
    subgraph O["technehub-labs · OpenDEA"]
      AF["dea-architecture-framework\nOpenDEAM root model"]
      MM["dea-metamodel\nNormative semantics and constraints"]
      MF["dea-metaframework\nCatalogue and conformance conventions"]
      subgraph CC["Canonical semantic catalogues"]
        SK["dea-catalog-skills\nSkill identities and definitions"]
        RO["dea-catalog-roles\nRole identities and requirements"]
        AC["dea-catalog-actors\nActor identities and fulfilment"]
        BC["Other enterprise catalogues"]
      end
    end
    AF -->|"allocates model concepts"| MM
    MM -->|"defines semantics for"| SK
    MM -->|"defines semantics for"| RO
    MM -->|"defines semantics for"| AC
    MF -->|"governs catalogue conventions"| CC
    RO -->|"requires · canonical Skill IDs"| SK
    AC -->|"fulfils · canonical Role IDs"| RO
```

*Figure 2 — Repository placement and principal semantic dependencies. Arrows indicate architectural authority or a source-owned relationship, not runtime calls.*

### Authority and version dimensions

Several version values coexist and must not be collapsed into one:

| Dimension | Current value | Meaning |
|---|---:|---|
| OpenDEAM root-model allocation | `v0.9.5` | Authorised root-model release from which this catalogue's allocation pointer is projected. |
| Allocation lifecycle | `planned` | Lifecycle status of the Skill allocation in the root model. |
| Catalogue content lifecycle | `active` | Lifecycle status of this published catalogue. |
| Catalogue compatibility metadata | `v0.3.0` | Existing catalogue metadata in `CATALOG.yaml`, records and ingestion source; its normative interpretation is under review. |
| Vendored Skill schema bundle | `1.0.0` | Version of the local schema bundle; not an OpenDEAM release. |

The allocation pointer is maintained through the OpenDEAM projection process. Do not manually change projected allocation fields. The open compatibility question is tracked in [issue #15](https://github.com/technehub-labs/dea-catalog-skills/issues/15). The catalogue does not independently redefine normative metamodel semantics.

## 4. Relationship model and assertion ownership

Relationships are typed, directed assertions governed by the metamodel. The catalogue that owns the source entity stores the relationship instance. Any inverse view is derived; it is not independently asserted in the target catalogue.

```mermaid
flowchart LR
    A["Actor"] -->|"dea:fulfills\nsource-owned by Actor"| R["Role"]
    R -->|"dea:requires\nsource-owned by Role"| S["Skill"]
    A -->|"dea:possesses-skill\nsource-owned by Actor"| S
    G["Agent"] -->|"dea:has-skill"| AS["AgentSkill"]
    S -.->|"dea:contributes-to\nproposed; not normative"| B["BusinessCapability"]
```

*Figure 3 — Current relationship boundaries. Dashed edges are not available as normative business-profile assertions.*

| Relationship | Direction | Current interpretation |
|---|---|---|
| `dea:requires` | Role → Skill | A Role requires a Skill. The relationship instance is stored on the Role record in [dea-catalog-roles](https://github.com/technehub-labs/dea-catalog-roles). |
| Derived `required-by` view | Skill ← Role | An inverse view of Role-side requirements. It is generated from source-owned Role assertions; it is not stored as an independently maintained Skill-side edge. |
| `dea:fulfills` | Actor → Role | An Actor fulfils a Role. This does not establish possession of each Skill required by that Role. |
| `dea:has-skill` | Agent → AgentSkill | An agentic-profile relationship. `AgentSkill` is distinct from the business-profile `Skill` entity. |
| `dea:possesses-skill` | Actor → Skill | Normative business-profile possession assertion introduced by CR-MET-033. It is source-owned by Actor, temporal and requires provenance. Its inverse `dea:skill-possessed-by` is a derived Skill-side view. |\n| Assessment profile | AssessmentSubject / AssessmentResult → Skill / Actor scope | Proficiency is evaluated through the existing Assessment profile and framework; it is not an intrinsic property of Skill or implied by possession. |
| `dea:contributes-to` | Skill → BusinessCapability | Proposed metamodel extension tracked in [dea-metamodel#226](https://github.com/technehub-labs/dea-metamodel/issues/226). Do not publish as normative until ratified and cascaded through schemas and tooling. |

### The inference boundary matters

The following implication is **not valid**:

```text
Actor fulfils Role
Role requires Skill
--------------------------------
Therefore Actor possesses Skill   (INVALID INFERENCE)
```

The Role → Skill requirement and Actor → Role fulfilment do not constitute an Actor → Skill `dea:possesses-skill` assertion. Possession must be stated through that separate, provenance-bearing relationship. Even a possession assertion does not establish a particular proficiency level; proficiency is evaluated through the existing Assessment profile. A consuming system must not convert structural role requirements into personal competency claims.

Likewise, a Skill record's active lifecycle does not automatically activate every relationship that references it. Entity lifecycle, relationship lifecycle, provenance, evidence quality and eligibility for a particular use are separate controls.

## 5. What the catalogue enables

A canonical Skill vocabulary can support multiple contexts. These are use contexts for the semantic asset; this repository does not itself implement the operational systems or make decisions on their behalf.

| Context | How canonical Skills help | What must remain separately governed |
|---|---|---|
| **Enterprise architecture** | Describe the human competencies relevant to operating models, organisational design and change. | Enterprise capability definitions and their outcome/ownership semantics. |
| **Workforce and people planning** | Compare required competency profiles across roles, teams and organisational units. | Person-level records, assessments, privacy, access and employment decisions. |
| **Role architecture** | Express reusable Role → Skill requirements without embedding free-text duplicates in every Role. | Role ownership, requirement status, provenance and evidence. |
| **Learning and development** | Map development pathways and learning interventions to named competencies. | Learning content, completion, assessment methods and achievement evidence. |
| **Sourcing, procurement and RFQ design** | Describe competency expectations consistently in service specifications, supplier responses and evaluation models. | Contractual obligations, supplier evidence, evaluation criteria and award decisions. |
| **Transformation and strategic planning** | Identify competency themes relevant to target operating models and change portfolios. | Strategic priorities, investment decisions and measured outcomes. |
| **Agentic and automation architecture** | Help distinguish human Skills from agent-specific skill declarations and system functions. | AgentSkill semantics, model/tool permissions, controls and runtime conformance. |

### Example: a telecom operating-model context

A Role such as a 5G Core Network Administrator may require a Skill such as `skills:skill-5g-core-network`. The Role catalogue owns that requirement. The Skills catalogue owns the canonical Skill identity and description. A workforce solution may then assess an individual against a separately governed assessment framework.

This supports a traceable chain from operating-model need to role requirement to a competency vocabulary, while keeping the personal assessment decision outside the catalogue.

## 6. Catalogue contents and current figures

The published index is [`CATALOG.yaml`](./CATALOG.yaml). It is the machine-readable inventory of canonical IDs, record paths, lifecycle states and versions.

| Measure | Published position |
|---|---:|
| Canonical Skill records | **742** |
| Active Skill records | **742** |
| Entity type | `dea:entity-skill` |
| Class alias | `SKL` |
| OpenDEAM allocation | L3 — People, Skills & Culture |
| Corpus admission | CR-DEA-SKL-03 |
| Corpus promotion | 6 December 2026 |

These are catalogue inventory figures, not workforce population figures, proficiency counts, or a measure of how many people possess the Skills.

### Cross-catalogue identity resolution

The Roles consumer validation performed for the coordinated v0.9.5 work checked **2,470 Role → Skill relationship instances** against **742 distinct Skill IDs**, with zero unresolved targets and zero warnings, using the exact Skills target commit `e94b18245d6b2f5958a72e6ff087f0ec1c537dd9` in PR [dea-catalog-roles#65](https://github.com/technehub-labs/dea-catalog-roles/pull/65).

This is evidence of **target identity resolution**. It is not evidence that every relationship is active, has sufficient provenance, or is approved for current operational use. Nor does it yet constitute the central CR-024 owner-approved immutable snapshot-pair registration. That follow-up is tracked in [issue #10](https://github.com/technehub-labs/dea-catalog-skills/issues/10).

## 7. How to use the catalogue

### 7.1 Discover a Skill

1. Search `CATALOG.yaml` for a canonical identifier or name.
2. Follow the indexed `path` to the record.
3. Check `lifecycle_status`, `version`, description and provenance.
4. Confirm that the record is appropriate for the intended domain and context.
5. Use the canonical ID in the source-owned relationship or consumer artefact.

Example identifier:

```text
skills:skill-5g-core-network
```

Example shell discovery:

```bash
grep -n -A5 -B2 'skills:skill-5g-core-network' CATALOG.yaml
```

### 7.2 Read a record

A catalogue record is a YAML entity. A simplified illustration of the published record shape is:

```yaml
id: skills:skill-5g-core-network
type: Skill
name: 5G Core Network
description: >-
  Capability to apply 5G core network knowledge, methods and standards
  in planning, executing and improving 5G core network work.
version: 0.2.0
lifecycle_status: active
skill_domain: telecom
tags:
  - domain-capability
  - telecom
metadata:
  catalog: technehub-labs/dea-catalog-skills
  provenance:
    type: discovery
    verification_status: verified
```

This is an illustrative excerpt, not a replacement for the full canonical record. The record's indexed file and the schema are authoritative for its actual fields and values.

### 7.3 Reference a Skill from a Role

The Role owns a requirement assertion. A conceptual relationship instance is shown below; field names and allowed values must follow the normative relationship-instance schema and the Role catalogue's current implementation.

```yaml
relationships:
  - relationship_type: requires
    target_id: skills:skill-5g-core-network
    status: proposed
    provenance:
      # Record the evidence and source required by the governing schema.
```

Do not copy the Skill definition into the Role record. Do not create a Skill-side inverse relationship. Do not treat a resolved target ID as proof that the relationship is approved.

### 7.4 Pin and validate

For governed consumption:

1. Reference the canonical ID, not a locally invented identifier.
2. Record the exact approved catalogue revision in the consumer's release or dependency manifest.
3. Validate the target against the declared immutable revision.
4. Validate relationship status and provenance independently from target identity.
5. Run the relevant catalogue and cross-catalogue conformance gates.
6. Retain the validation result and source revision as traceable evidence.

Catalogue references are resolved during build, validation and governance processes. They are not instructions for runtime systems to fetch mutable catalogue content dynamically.

### 7.5 When no suitable Skill exists

Do not force-fit a nearby Skill or create a new ID directly in a consuming repository. Raise a candidate through the Skills catalogue's issue/change-request process. A candidate must be assessed for:

- semantic clarity and a coherent competency boundary;
- distinctness from existing Skills and near-synonyms;
- evidence of use or demand across relevant contexts;
- appropriate level of abstraction and domain specificity;
- provenance and source quality;
- compatibility with the metamodel and schema;
- downstream relationship and consumer implications.

Demand is a reason to investigate a candidate, not automatic grounds for admission. For example, [issue #8](https://github.com/technehub-labs/dea-catalog-skills/issues/8) records a Service Intake Triage candidate hypothesis for research; it is not an admitted Skill.

## 8. Canonical record anatomy and storage

Records follow the CR-MET-024 sharded entity-storage convention:

```text
entities/
└── v1-alpha/
    └── <shard>/
        └── <canonical-skill-id>/
            └── <canonical-skill-id>.yaml
```

The record path is derived from the canonical identifier. Do not rename IDs or move records independently of the storage-layout contract.

The principal repository areas are:

| Path | Responsibility |
|---|---|
| `CATALOG.yaml` | Published inventory and canonical ID-to-record index. |
| `entities/` | Canonical Skill entity records in the governed sharded layout. |
| `schemas/` | Vendored schemas used by local validation. |
| `scripts/` | Catalogue validation, ingestion and maintenance tooling. |
| `ingestion/` | Source material and manifests for controlled corpus ingestion. |
| `change-requests/` | Traceable admission and catalogue change records. |
| `metamodel-pointer.yaml` | Projected OpenDEAM allocation pointer. |
| `dependencies.yaml` | Documented catalogue dependency and verification observations. |

The normative Skill definition and relationship semantics are maintained by [dea-metamodel](https://github.com/technehub-labs/dea-metamodel). Vendored schemas support reproducible local validation; they do not create a second semantic authority.

## 9. Governance, lifecycle and quality

The catalogue is governed as a semantic asset, not as an unreviewed list of labels.

### Entity lifecycle

The Skill schema recognises the following lifecycle values:

| State | General interpretation |
|---|---|
| `proposed` | Candidate under consideration; not an admitted active catalogue concept. |
| `planned` | Accepted for a future state or planned allocation, subject to the applicable governance decision. |
| `active` | Admitted and published for governed reference, subject to relationship and consumer controls. |
| `deprecated` | Retained for traceability but discouraged for new use; follow the declared replacement/migration guidance where available. |
| `retired` | No longer eligible for new use; retained as historical identity where required. |

A lifecycle value does not replace versioning, provenance, admission evidence or relationship qualification. In particular, an active Skill does not make every relationship that points to it active.

### Admission and change control

A substantive Skill addition or modification should preserve:

- a clear change request and accountable decision;
- evidence supporting the competency's existence and intended scope;
- distinctness analysis against existing catalogue entries;
- a stable canonical identity and controlled version change;
- schema and catalogue-index conformance;
- provenance sufficient to trace the definition and admission basis;
- cross-catalogue impact analysis where consumers reference the Skill.

Generated or projected artefacts should be changed through their owning workflow, not edited manually. Changes to normative semantics belong in the metamodel and must be coordinated with affected catalogues.

### Cross-catalogue integrity and temporal discipline

References are source-owned and one-way. A target catalogue does not maintain authoritative back-references merely because consumers point to it. Validation should resolve a reference against an explicitly declared revision and preserve the relationship's own lifecycle and provenance.

An upstream catalogue change does not rewrite historical identity or retroactively invalidate a previously rooted snapshot. It may require a new validation against the newly approved revision. This distinction is essential for reproducibility and auditability.

The Skills/Roles CR-024 adoption and immutable pin qualification remain tracked in [issue #10](https://github.com/technehub-labs/dea-catalog-skills/issues/10). The separate catalogue compatibility-version question remains tracked in [issue #15](https://github.com/technehub-labs/dea-catalog-skills/issues/15).

## 10. How to contribute

Contributions should improve the semantic quality, evidence, usability or conformance of the catalogue. Before proposing a new Skill, search the existing index and compare adjacent concepts. Before changing a schema, relationship or allocation, establish which repository owns that authority.

A useful contribution sequence is:

1. Open or identify the relevant issue/change request.
2. State the semantic problem and intended consumer value.
3. Provide independent evidence and provenance.
4. Compare the proposal with existing Skills and adjacent constructs.
5. Define the proposed scope and exclusions.
6. Make the smallest governed change in the owning repository.
7. Run the relevant validation and conformance workflows.
8. Record review, decision and resulting immutable revision.

Documentation-only changes must not alter canonical IDs, entity lifecycle, relationships, schema authority, allocation pointers or generated catalogue content.

## 11. Related OpenDEA repositories and resources

- [dea-architecture-framework](https://github.com/technehub-labs/dea-architecture-framework) — OpenDEA architecture framework and root-model context.
- [dea-metamodel](https://github.com/technehub-labs/dea-metamodel) — normative entity, relationship and schema semantics.
- [dea-metaframework](https://github.com/technehub-labs/dea-metaframework) — enterprise concept and catalogue framework conventions.
- [dea-catalog-roles](https://github.com/technehub-labs/dea-catalog-roles) — canonical Role entities and Role → Skill requirements.
- [dea-catalog-actors](https://github.com/technehub-labs/dea-catalog-actors) — canonical Actor entities and Actor → Role fulfilment.
- [OpenDEA metamodel viewer — Skill (SKL)](https://technehub-labs.github.io/metamodel/?entity=SKL) — projected model allocation view.
- [OpenDEA organisation](https://github.com/technehub-labs) — related architecture and catalogue repositories.

## 12. Scope and non-goals

This repository is authoritative for the **canonical Skill catalogue content** within its governed scope. It is not:

- a human-resources information system or employee register;
- a person-level competency assessment or proficiency evidence store;
- a qualification, certification or learning-content registry;
- a Role, Actor, BusinessCapability, BusinessProcess or AgentSkill catalogue;
- an enterprise ontology independent of the OpenDEA metamodel;
- a runtime API or dynamic reference-resolution service;
- a claim that every active Skill is required, possessed, assessed or operationally deployed.

These boundaries allow the catalogue to remain a stable, reusable semantic foundation while specialised systems retain responsibility for their own records, evidence, decisions and processes.

## Licence

Licensed under the [Apache License, Version 2.0](./LICENSE). See [NOTICE](./NOTICE) for attribution notices.
