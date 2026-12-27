# M00: Repository Initialization

| Field | Value |
|---|---|
| Version | 1.1.0 |
| Document status | Draft for review; approval pending |
| Milestone status | Verification Required |
| Owner | HETFS LTD |
| Approval authority | Project owner |

## 1. Purpose and Objectives

Establish the `hetfs/enghub` repository, project identity, licensing, contribution rules, documentation entry point and decision governance, ready for product definition. M00 does not authorize application development.

## 2. Prerequisites

None.

| Item | Value |
|---|---|
| Repository model | Monorepo |
| Default branch | `main` |
| License | Apache-2.0 for eligible original software |
| Contributions | DCO 1.1; no CLA |

See [ADR-LIC-001](../decisions/ADR-LIC-001-software-licensing.md).

## 3. Scope

**Included:** repository identity, root README, documentation index, LICENSE, licensing ADR, contribution guidelines, ADR mechanism and milestone roadmap.

**Excluded**

| Work | Milestone |
|---|---|
| Product requirements, scope, personas, journeys, metrics | M01 |
| Architecture and domain model | M02 |
| Technology selection and engineering standards | M03 |
| Repository structure, `.editorconfig`, documentation automation, CI/CD | M04 |
| Architecture fitness tests | M05 |
| Application code | M06 |
| Product capabilities | M07+ |

## 4. Implementation Plan

1. Inspect the repository against the criteria in §6.
2. Record a result and evidence for each criterion.
3. Fix failures and reverify.
4. Submit the evidence for approval.
5. Update the status here, in the [Roadmap](README.md) and in the [root README](../../README.md).

## 5. Deliverables

| ID | Deliverable | Criteria |
|---|---|---|
| M00-D01 | Repository identity | AC01–AC03 |
| M00-D02 | Project README | AC04–AC06 |
| M00-D03 | Root LICENSE | AC07 |
| M00-D04 | Contribution guidelines | AC09–AC10 |
| M00-D05 | Documentation index | AC11–AC12 |
| M00-D06 | Licensing decision | AC08 |
| M00-D07 | Governance | AC13–AC14 |
| M00-D08 | Development roadmap | AC15 |

## 6. Acceptance Criteria

All are mandatory.

| ID (M00-) | Criterion |
|---|---|
| AC01 | Repository `enghub` exists under `hetfs`, with `main` as default branch |
| AC02 | Project identity and HETFS LTD ownership are stated |
| AC03 | Project owner has confirmed visibility and access permissions |
| AC04 | README accurately describes the project and its status |
| AC05 | README separates planned direction from implementation |
| AC06 | README links milestones and contributor guidance |
| AC07 | Root `LICENSE` exists and contains the Apache-2.0 text |
| AC08 | Licensing ADR exists, is accepted and matches `LICENSE` |
| AC09 | Contribution guidelines define DCO sign-off, no CLA, third-party attribution and pull request review |
| AC10 | Contribution guidelines do not contradict the licensing ADR |
| AC11 | Documentation index defines categories, authority and status conventions |
| AC12 | Links to existing documents resolve; planned items are marked |
| AC13 | ADR recording mechanism and document ownership are defined |
| AC14 | No secrets, unexplained files or unauthorized application code are committed |
| AC15 | Roadmap defines milestone sequence, scope approval and completion rules |

## 7. Verification

Inspect the repository directly. Record for each criterion:

| Criterion | Result | Evidence | Finding | Resolution | Reviewer |
|---|---|---|---|---|---|
| M00-AC01 | Not Verified | | | | |

Results are Pass, Fail or Not Verified. Only Pass counts.

## 8. Current State

**Reported present:** `README.md`, `CONTRIBUTING.md`, `docs/README.md`, and the `docs/product/`, `architecture/`, `engineering/` and `decisions/` directories.

**Unverified:** `LICENSE`, the licensing ADR's approval and consistency, and directory contents.

## 9. Risks

| Risk | Mitigation |
|---|---|
| License, ADR and guidelines disagree | Check AC07, AC08 and AC10 together |
| Documentation claims more than exists | Check against the repository |
| Scope expands into later milestones | Apply §3 exclusions |

## 10. Exit Conditions

- Every deliverable exists and every criterion passes.
- Evidence is recorded.
- The project owner approves completion.

Completing M00 does not approve M01 or authorize implementation.

## 11. Review Record

| Date | Activity | Outcome |
|---|---|---|
| 2026-12-27 | Specification drafted | Awaiting review |
