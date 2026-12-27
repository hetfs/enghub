# EngHub Architecture Validation and Foundational Tests

| Field | Value |
|---|---|
| Version | 1.3.0 |
| Status | Draft for review; approval pending |
| Owner | EngHub Engineering Team |
| Approval authority | Project owner |

## 1. Purpose and Authority

Defines how EngHub validates its architecture and what evidence Milestone 05 (M05) needs. It redefines no source document, selects no technology and authorizes no application implementation.

## 2. Baseline

| Source | Validates |
|---|---|
| [Product Requirements](../product/product-requirements.md), [Scope](../product/scope.md) | Traceability, release boundaries |
| [System Architecture](../architecture/system-architecture.md) | Structure and constraints |
| [Domain Model](../architecture/domain-model.md) | Ownership and invariants |
| [Engineering Standards](engineering-standards.md) | Testing and quality |
| [Technology Stack](technology-stack.md) | Selection status |
| [Repository Structure and Tooling](repository-structure-and-tooling.md) | Repository boundaries |
| [ADRs](../decisions/) | Decisions and approval evidence |

- Unapproved documents are proposals. Report document inconsistencies separately from implementation defects.
- An ADR counts as approved only if its record exists, is consistent and records approval.
- Every finding cites a source. Without one, it is a suggestion or open question.
- Record conflicts and resolve them through the owning document.

**Prerequisite for completion:** M00–M04 completed.

## 3. Validation Matrix

| Area | Evidence |
|---|---|
| Product alignment | Requirement and scope trace |
| System boundaries | Reviewed context and module views |
| Domain ownership | One owner per record; no direct cross-domain writes |
| Dependencies | No cycles or private imports; rules independent of infrastructure; enforcement approach |
| Transactions and events | Consistent boundaries, envelope, idempotency, retry and recovery |
| Authorization | Scenarios in §4.2 |
| Data lifecycle | Immutable versions, evidence provenance, retention |
| Discovery and files | Permission-aware retrieval; controlled upload and access |
| Infrastructure and operations | Environment separation, network, TLS, secrets, storage, backup, deployment, observability, ownership |
| Decisions | ADR existence, approval and consistency |

A documented intention is not proof of enforcement.

## 4. Test Readiness

Categories and quality rules follow [Engineering Standards](engineering-standards.md). M05 states which tests are required, how they will be built and what evidence they produce.

### 4.1 Negative Scenarios

- Missing, empty, malformed and duplicate input.
- Invalid state transitions and concurrent updates.
- Duplicate or out-of-order events; publication and consumer failure.
- Provider outages and partial workflows.
- Invalid files and historical version mismatches.
- Stale search projections.
- Failed deployment and restoration.

### 4.2 Authorization and Privacy

- Anonymous and authenticated access.
- Ownership, cross-organization, role and scope limits.
- Assessor discipline scope and administrator privilege.
- Public, private, unlisted and restricted visibility.
- Expired, revoked and stale permissions.
- No leak of evidence, personal or confidential data through search, files, notifications, logs or credential verification.

## 5. Transactional Outbox

Treat it as proposed until:

- [ ] ADR-P06 exists with context, decision, consequences and approval.
- [ ] The ADR, System Architecture and Domain Model agree on transaction and failure behaviour.
- [ ] No unapproved broker or worker is implied.
- [ ] Duplicate delivery, publication failure, retry and reconciliation can be validated.

Apply the same ADR check to every decision the System Architecture lists as approved.

## 6. Experiments

Run one only when review cannot establish a material assumption. Experiments are isolated, not production code, and any dependency follows the licensing policy.

| ID | Question |
|---|---|
| EXP-001 | Can private cross-module dependencies be prevented? |
| EXP-002 | Can ownership and organization scope be enforced? |
| EXP-003 | Do committed state and event delivery stay consistent? |
| EXP-004 | Can search avoid exposing restricted resources? |
| EXP-005 | Are exact evidence and definition versions preserved? |
| EXP-006 | Can uploads be validated and access controlled? |
| EXP-007 | Can infrastructure constraints be validated reproducibly? |

Record assumption, scope, success criteria, evidence, findings and document changes. Close as supported, rejected, unresolved (with owner) or deferred (with restriction).

## 7. Findings

| Severity | Response |
|---|---|
| Critical: fundamental security, ownership or architecture failure | Resolve before acceptance |
| High: major consistency or correctness problem | Resolve, or project owner accepts the risk |
| Medium: maintainability or operational concern | Mitigation and owner |
| Low: minor | Record and prioritize |

Record ID, title, source, evidence, impact, severity, owner, resolution, status (Open, In Progress, Resolved, Accepted Risk, Deferred) and verification. A document edit alone does not resolve a finding.

## 8. Open Decisions

| Decision | Do not |
|---|---|
| SD-001 Initial disciplines | Assume the set |
| SD-003 Assessor qualification | Grant unrestricted authority |
| SD-004 / DM-004 Communication | Assume messaging or real-time design |
| SD-005 Moderation authority | Assume ownership or escalation |
| SD-006 Jurisdiction | Finalize compliance behaviour |
| SD-007 Capacity | Treat proposed targets as thresholds |
| SD-010 / DM-005 Evidence retention | Finalize retention or deletion |
| DM-008 Dependency enforcement | Claim an approved tool |
| DM-009 Aggregates and schemas | Treat candidates as final |
| DM-010 Event delivery | Assume a worker or broker |
| ARCH-004 PostgreSQL | Treat as selected |

## 9. M05 Acceptance

**Sources**

- [ ] Requirements, scope, architecture, domain model and standards have review outcomes.
- [ ] Technology and ADR statuses are verified.
- [ ] Contradictions are resolved or formally accepted.

**Architecture**

- [ ] Every area in §3 has evidence.
- [ ] Fitness checks have an implementation approach.

**Tests**

- [ ] Critical invariants and §4 scenarios are specified.
- [ ] Test data is isolated, reproducible and deterministic.
- [ ] Regression and recovery evidence is defined.

**Findings**

- [ ] Findings meet §7.
- [ ] Open decisions have owners and restrictions.
- [ ] Experiments have outcomes or approved deferrals.

| Outcome | Meaning |
|---|---|
| Accepted | All criteria met; M05 can be completed |
| Accepted with conditions | Non-blocking conditions have owners and deadlines; M05 stays open |
| Rework required | Material findings |
| Blocked | Critical decision, approval or risk outstanding |

Acceptance authorizes no implementation. The readiness gates in Engineering Standards still apply.

## 10. Change Control

Review this document when architecture, ownership, standards, integration, security requirements or relevant ADRs change.
