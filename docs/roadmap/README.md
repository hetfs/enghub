# EngHub Development Roadmap

| Field | Value |
|---|---|
| Version | 1.1.0 |
| Status | Draft for review; approval pending |
| Approval authority | Project owner |

## 1. Purpose

Defines milestone sequence, status, dependencies and completion rules. Detailed scope belongs in each milestone specification.

## 2. Rules

- Establish requirements and decisions before implementing them.
- Each milestone states what it owns and excludes.
- Scope approval is not completion.
- Completion requires reviewed evidence against every acceptance criterion.
- A milestone cannot be Completed while a prerequisite milestone is incomplete.
- Implementation must not expand approved scope. Architecture changes follow the ADR process.

## 3. Statuses

| Status | Meaning |
|---|---|
| Not Started | No work has begun |
| Planned | Scope and outcomes identified |
| Pending | Waiting on a prerequisite |
| In Progress | Work underway |
| Documentation Review Pending | Documents await review |
| In Review | Deliverables await technical review |
| Verification Required | Deliverables are reported to exist; evidence not yet reviewed |
| Blocked | An unresolved issue stops progress |
| Approved Scope | Scope approved; recorded alongside a progress status |
| Completed | Criteria met and evidence reviewed |
| Deferred | Intentionally postponed |
| Superseded | Replaced by a later decision or milestone |

## 4. Milestones

Each depends on the one before it. Independent documentation and review may run in parallel.

| ID | Milestone | Owns | Status |
|---|---|---|---|
| M00 | Repository Initialization | Repository and project identity | Verification Required |
| M01 | Product Requirements and Scope | Users, requirements, boundaries | Verification Required |
| M02 | Architecture and Domain Boundaries | Architecture, domain ownership, ADRs | Verification Required |
| M03 | Technology and Standards | Technology direction, engineering standards | Documentation Review Pending |
| M04 | Repository Structure and Tooling | Structure, quality automation, repository governance | Approved Scope; Verification Required |
| M05 | Architecture Validation | Reviews and foundational tests | Pending |
| M06 | Application Foundation | Application structure, dependencies, configuration, tests | Not Started |
| M07+ | Product Capabilities | Incremental capability delivery | Not Started |

M04 excludes application scaffolding, dependencies and tests.

## 5. Open Blockers

| Milestone | Blocker |
|---|---|
| M01 | Product scope not accepted |
| M02 | ADR-P01 to P26 records unverified; Discovery event dependency unresolved |
| M03 | Technology selections still proposed |
| M06 | Licensing appointments unassigned; dependency review cannot proceed |

## 6. Milestone Specifications

Each includes purpose and objectives, prerequisites, scope and exclusions, plan, deliverables, acceptance criteria, verification, exit conditions, risks, and status with review history.

| Specification | State |
|---|---|
| [M00: Repository Initialization](M00-repository-initialization.md) | Listed in the documentation index |
| M01 to M06, M07+ | Planned |

## 7. Maintenance

- Update status here and in the [root README](../../README.md) together.
- Link completion evidence when marking a milestone Completed.
- Mark replaced work Superseded and link its replacement.
- Update the [Documentation Index](../README.md) when specifications are added.

A roadmap entry is not evidence that functionality exists.
