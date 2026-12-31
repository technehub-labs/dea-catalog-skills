# Skill definition contract

## Normative class meaning

The OpenDEA metamodel is the semantic authority for the Skill entity type. Its normative `dea:Skill` entry defines Skill as:

> A capability an individual Actor possesses or must develop. Distinct from Business Capability, which belongs to the enterprise, not a person.

This class-level definition is the semantic invariant for every record in this catalogue. The local Skill schema is a vendored validation artefact; it must mirror the normative definition and must not become an independent semantic authority.

Source: [`dea:Skill` in the normative metamodel](https://github.com/technehub-labs/dea-metamodel/blob/main/metamodel/dea-metamodel.yaml).

## Class definition versus record description

The class definition explains what kind of entity a Skill is. Each canonical record's existing `description` field explains the particular competency represented by that record.

A record description is therefore a **specialization**, not a replacement, of the class definition. It should make clear what an individual Actor can do or may develop, and what subject/practice/domain gives the Skill its identity.

For example:

- Class meaning: an individual-Actor capability that may be possessed or developed.
- Record specialization: the capability to apply 5G core network knowledge, methods and standards in planning, operating, assuring or improving 5G core network work.

The record description does not claim that a particular Actor possesses the Skill. Possession is a separate Actor → Skill assertion; proficiency is evaluated through the existing Assessment profile.

## Boundary with Concept

`dea:Concept` is a separate normative entity type in the metamodel: a canonical, definable unit of meaning in the semantic dimension. Its schema requires a `definition` property.

That does not mean every entity type inherits the Concept schema's `definition` property. Skill remains the L3 business-profile entity `dea:Skill`, allocated to the People, Skills & Culture building block. The Skill catalogue therefore retains the Skill schema's `description` property for record-level specialization. Reclassifying Skill as Concept, or adding Concept-only properties to Skill, would require an explicit metamodel change.

Source: [`dea:Concept` in the normative metamodel](https://github.com/technehub-labs/dea-metamodel/blob/main/metamodel/dea-metamodel.yaml).

## Description quality rules

A canonical Skill description must:

1. Describe an individual-level competency, not an enterprise-owned capability.
2. State the relevant know-how, practice, method or applied competence.
3. Identify the domain or context that distinguishes the Skill.
4. Avoid conflating the Skill with a Role, job title, task, process, activity, technology asset, product, qualification or course.
5. Avoid asserting possession, proficiency, assessment, certification or qualification for any specific Actor.
6. Remain consistent with the metamodel's Actor, Role, Skill and Assessment boundaries.

The governing change and corpus audit are tracked in [CR-DEA-SKL-04](../change-requests/CR-DEA-SKL-04-metamodel-definition-inheritance.md). The CR's status controls whether its proposed corpus-wide enforcement is accepted.
