# EngHub System Architecture

| Field | Value |
|---|---|
| Version | 2.4.0 |
| Status | Draft for review; approval pending |
| Owner | EngHub Architecture Team |
| Approval authority | Project owner |

## 1. Purpose and Authority

Defines logical structure, module boundaries, interactions and architectural constraints.

| Subject | Authority |
|---|---|
| Capabilities and release inclusion | [Product Scope](../product/scope.md) |
| Behaviour | [Product Requirements](../product/product-requirements.md) |
| Structure and interactions | This document |
| Concepts, states, invariants | [Domain Model](domain-model.md) |
| Decisions | [ADRs](../decisions/) |
| Implementation and validation | [Engineering documents](../engineering/) |

ADRs, modules and interfaces do not authorize capabilities. Newer documents do not override approved decisions.

## 2. Product Context

Five pillars, defined in [Product Vision](../product/product-vision.md): Education and Learning; Competency Development and Verification; Professional Growth; Economic Participation; Community and Knowledge.

## 3. System Context

```mermaid
flowchart TB
    Actors["Learners, educators, assessors, organizations, professionals, community, administrators, governance"] --> EngHub["EngHub"]
    EngHub <--> Identity["Identity providers"]
    EngHub <--> Content["Content providers"]
    EngHub --> Notify["Notification providers"]
    EngHub <--> Storage["Object storage"]
    EngHub <--> Other["Other approved integrations"]
```

### 3.1 Integration Rules

- Isolate providers behind module-owned interfaces and adapters.
- Provider responses are not automatically authoritative or trusted for authorization.
- Handle authentication, timeouts, retries, duplicates, unknown outcomes, contract changes and reconciliation.
- Minimize shared data and respect licence and access restrictions.
- Known withdrawal, revocation, deletion or restriction blocks discovery and delivery.
- Clearly marked stale metadata may remain during refresh failures, never overriding a known restriction.

## 4. Logical Architecture

A modular monolith. Microservices are not the default.

```mermaid
flowchart TB
    Experience["Experience: web, mobile, administration, approved clients"] --> Application["Application: interfaces, commands, queries, authorization"]
    Application --> Domain["Modules: Platform, Business, Governance, Coordination"]
    Infrastructure["Infrastructure: persistence, outbox, storage, adapters, delivery, observability"] -.->|implements module interfaces| Domain
```

| Layer | Responsibility |
|---|---|
| Experience | Interaction; no authoritative rules or security decisions |
| Application | Validation, dispatch, authorization, idempotency, workflow initiation |
| Domain | Rules, state, invariants, events, transaction boundaries |
| Infrastructure | Technical services; no business rules |

**Accepted:** Python core; Rust only for justified specialized components ([ADR-TECH-001](../decisions/ADR-TECH-001-language-architecture.md)); Apache-2.0 and DCO ([ADR-LIC-001](../decisions/ADR-LIC-001-software-licensing.md)). Other selections are recorded in the [Technology Stack](../engineering/technology-stack.md).

## 5. Modules and Dependencies

### 5.1 Ownership

| Module | Class | Owns |
|---|---|---|
| Identity and Access | Platform | Accounts, authentication, sessions, authorization, organization memberships, invitations, roles |
| Media | Platform | File identity, versions, storage, scanning, availability |
| Audit | Platform | Accountability records |
| Notifications | Platform | Requests, templates, routing, delivery |
| Discovery | Platform | Derived indexes, search, ranking |
| Organizations | Business | Organization profiles, classification, status, verification state |
| Education | Business | Catalog, content, pathways, content providers, competency frameworks |
| Learning | Business | Enrollment, delivery, progress, completion |
| Assessment | Business | Assessments, evidence eligibility, competency decisions |
| Credentials | Business | Credential eligibility and lifecycle |
| Professional Development | Business | Professional profiles, portfolios, development records |
| Economic Participation | Business | Opportunities; future participation workflows |
| Community | Business | Communities, memberships, discussions, moderation |
| Governance | Governance | Cases, decisions, authority, rationale |
| Workflow Coordination | Coordination | Execution state, retries, escalation |

Learning does not award competencies. Ownership of a capability does not authorize it.

### 5.2 Dependency Direction

```mermaid
flowchart TB
    Application --> Business
    Application --> Platform
    Application --> Control["Governance and Workflow Coordination"]
    Business --> Platform
    Control --> Platform
    Control -.->|public contracts| Business
```

- Modules interact only through public contracts, never private persistence.
- Platform modules never depend on Business modules.
- Business-to-Business dependencies need approval; candidates are listed in the Domain Model.
- Circular dependencies are prohibited.

### 5.3 Contracts

Each contract defines owner, fields, semantics, validation, authorization, idempotency, compatibility, errors and lifecycle effects.

- **Commands:** the owner checks identity, authorization, eligibility, state, idempotency key and expected aggregate version.
- **Queries:** respect ownership, authorization, minimization, disclosure and freshness.
- **Events:** communicate committed facts.

## 6. Data and Consistency

### 6.1 Persistence

- **Proposed:** PostgreSQL for transactional records.
- **Accepted direction:** S3-compatible object storage; provider open.
- A shared database does not imply shared ownership.
- Keep history for decisions, evidence identity, file versions and workflows.
- Derived data names its source, is rebuildable or reconcilable, and never overrides it.

### 6.2 Transactions

No distributed database transactions.

| Transaction | Commits atomically |
|---|---|
| Producer | Business change, required audit, outbox, command idempotency record |
| Consumer | State change, consumer receipt, required audit, new outbox events |

A separate publisher delivers committed events. Required audit failure fails the operation; separating Audit storage needs an ADR that preserves or replaces this guarantee.

### 6.3 Idempotency

| Case | Rule |
|---|---|
| Same command key and payload | Return original result |
| Same key, different payload | Reject |
| Concurrent duplicates | Execute once |
| Duplicate event with receipt | No repeated effect |
| Workflow retry | Reuse operation identity |
| External side effect | Use provider keys where available; no exactly-once guarantee |

Command keys are stable and scoped.

### 6.4 Status, Compensation and Reconciliation

- **Statuses:** Requested, Accepted, Pending, Completed, Rejected, Failed, Unknown, Escalated. Each contract defines its use; Accepted is not Completed.
- **Compensation:** by the record's owner; not a global rollback.
- **Reconciliation:** required for missed or duplicate processing, stale state, unknown outcomes, failed compensation and lifecycle mismatches.
- **Outcomes:** Consistent, Recovered, Pending, Unresolved, Escalated, Failed.
- Corrections are made by owners, idempotent and audited where required.

## 7. Events

Delivery is at least once. Assume no global ordering, immediacy or downstream completion.

**Envelope:** event ID, type, `eventVersion` (schema), aggregate ID, `aggregateVersion` (state), producer, time, correlation ID, causation ID, payload.

- Breaking changes need a new `eventVersion`; upcasting is governed.
- Consumers validate versions and never silently discard unsupported events.
- Failures use bounded backoff, durable records, dead-letter handling and escalation.
- Retry, reprocessing, projection rebuild and business correction are distinct.
- Replay is authorized, audited, bounded and provenance-preserving, and creates no new decision.

## 8. Workflows

Workflow Coordination owns execution; participants own records, rules and corrections.

```mermaid
flowchart TD
    Requested -->|refused| Rejected
    Requested --> Accepted --> Invoke["Invoke participant"]
    Invoke --> Outcome{"Outcome"}
    Outcome -->|Success| More{"More steps?"}
    More -->|Yes| Invoke
    More -->|No| Completed
    Outcome -->|Pending| Check["Wait, then check status"] --> Outcome
    Outcome -->|Unknown| Resolve["Reconcile"] --> Outcome
    Outcome -->|Failed or Rejected| Compensate["Compensate completed steps"]
    Compensate --> End["Failed, compensated"]
    Compensate -->|unresolved| Escalated
    Check -->|timeout| Escalated
    Resolve -->|unresolved| Escalated
```

- Each workflow defines sequence, success, timeout, failure handling and compensation.
- Resolve unknown outcomes before any irreversible retry.
- Running instances keep their definition version.

## 9. Evidence and Competency

### 9.1 Evidence

| Identifier | Meaning | Owner |
|---|---|---|
| `mediaAssetId` | Logical file | Media |
| `fileVersionId` | Immutable version | Media |
| `evidenceReferenceId` | Version linked to an assessment context | Assessment |

- Each context creates its own reference; replacements never change it. Storage paths are not identity.
- **Eligibility:** Eligible, Pending, Invalidated, Unavailable, UnderReview.
- Media decides file status; Assessment decides eligibility and records the observed status version.
- Quarantine, rejection, deletion or revocation triggers separate reviews of evidence, decisions and competencies.
- Restoration requires reevaluation.
- **Accepted risk:** status check and decision are not atomic. Monitor the window.
- Learners see state, permitted reason, required action and any review.

**Media events:** `MediaAssetCreated`, `MediaFileVersionUploaded`, `MediaFileVersionScanStarted`, `MediaFileVersionScanPassed`, `MediaFileVersionScanFailed`, `MediaFileVersionQuarantined`, `MediaFileVersionRejected`, `MediaFileVersionAvailabilityRevoked`, `MediaFileVersionDeleted`, `MediaFileVersionRestored`.

### 9.2 Competency

Transitions are policy-driven with no universal expiry. Decisions keep version, history, evidence, context and rationale. States and events are in the Domain Model.

### 9.3 Credentials

- Record exact competency decision IDs and versions.
- Unknown or stale data never satisfies eligibility.
- Suspension, invalidation or restoration triggers reevaluation, never automatic restoration.

## 10. Authorization

- **Model:** RBAC, ABAC and ReBAC, with policy decision and enforcement points.
- Identity and Access owns shared authorization; Business modules own resource state and eligibility.
- **Outcomes:** Permit, Deny, NotApplicable, Indeterminate. Only Permit allows.
- Enforce server-side per resource, using trusted identity.

**Revocation**

- Covers account, role, membership, relationship, policy and governance changes.
- Publish changes, invalidate caches and reconcile.
- Authoritative boundaries enforce immediately; derived state converges.
- High-risk operations never use stale state; other caching is explicitly bounded.
- Tokens do not prove current authorization; long operations recheck.
- Committed transactions are not rolled back.

## 11. Governance

**Decision envelope:** `governanceDecisionId`, `governanceCaseId`, `decisionType`, `targetModule`, `targetResourceId`, `decisionOutcome`, `decisionAuthority`, `decisionPolicyVersion`, `decidedAt`, `reason`, `evidenceReferences`, `correlationId`, `causationId`.

- The target validates authority, resource, transition, policy, idempotency, evidence and authorization before applying.
- **Application states:** Submitted, Accepted, Applied, Rejected, Pending, Failed, Unknown, Escalated.
- Business rejection differs from technical failure.

## 12. Accounts and Organizations

| Record | Owner | States |
|---|---|---|
| Account | Identity and Access | Registered, VerificationPending, Active, Suspended, Deactivated |
| Organization | Organizations | Draft, Submitted, UnderReview, Verified, Rejected, Suspended, Deactivated |
| Membership | Identity and Access | Invited, PendingAcceptance, Active, Suspended, Revoked, Expired |

- Memberships record subject, organization, type, roles, grantor, period, status and version.
- Invitations have stable IDs, expiry and explicit acceptance.
- Role changes need authorization and trigger reevaluation.
- Email address or domain alone creates no membership.

## 13. Notifications and Discovery

**Notifications**

- Business modules decide whether, why, whom and urgency; Notifications delivers.
- Requests are durable and deduplicated; attempts are observable.
- Reconcile unknown outcomes before unsafe retries.
- Failure does not roll back the originating operation.
- Respect preferences, except for mandatory security notices; version templates.
- Delivered is provider-reported, not read.

**Discovery**

- Indexes are eventually consistent, rebuildable and reconciled.
- Never leak protected information; recheck the source when access may have changed.

## 14. Privacy and Retention

Modules own their data lifecycle. Workflow Coordination tracks cross-domain requests.

- **Operations:** access, correction, restriction, retention, deletion, anonymization, export.
- **Request states:** Received, VerificationPending, Accepted, Processing, PartiallyCompleted, Completed, Rejected, OnHold, Escalated, Failed.
- **Coverage:** records, replicas, indexes, caches, exports, projections, processors, backups, integrations.
- Legal holds are explicit; release triggers reevaluation.
- Deletion does not override accountability or retention duties.
- Minimize personal data in audit records.

## 15. Security and Operations

- Control file upload, scanning, retrieval, deletion and restoration.
- Keep secrets out of code, contracts, events and logs.
- Audit security-sensitive operations.
- **Trace:** request, command, event, aggregate, workflow, operation, correlation and causation IDs; status, retries, failure class.
- **Monitor:** backlogs, failures, lag, duplicates, unsupported versions, timeouts, unknown outcomes, compensation, reconciliation, revocation propagation, index freshness.

## 16. Evolution

- Scale first through query tuning, background processing, caching, projections and workload isolation.
- Service extraction needs documented justification and review of ownership, consistency, operations, security and privacy.
- Extraction adds no cross-service database access or distributed transactions.
- Material changes to ownership, dependencies, consistency, security or data lifecycle need review.

## 17. Release Boundaries

| Capability | Status |
|---|---|
| Institutional verification | Deferred for R1 |
| Mentorship and professional networking | Deferred |
| Credential issuance | Not authorized for R1 |
| Economic transaction processing | Not authorized |

Scope changes state reason and impact, and require product approval.

## 18. Decisions

Listed as approved; **records unverified**.

| ADR | Decision | ADR | Decision |
|---|---|---|---|
| P01 | Module classification | P14 | Reconciliation |
| P02 | Dependency direction | P15 | Event versioning |
| P03 | Evidence eligibility | P16 | Event recovery and replay |
| P04 | Workflow ownership | P17 | Workflow execution |
| P05 | Audit transactions | P18 | Notification delivery |
| P06 | Transactional outbox | P19 | Governance decisions |
| P07 | Cross-domain consistency | P20 | PDP/PEP authorization |
| P08 | Idempotency | P21 | Authorization revocation |
| P09 | Evidence identity | P22 | Data lifecycle and privacy |
| P10 | File lifecycle events | P23 | Account and organization workflows |
| P11 | Evidence invalidation | P24 | Product scope authority |
| P12 | Competency lifecycle | P25 | Cross-document authority |
| P13 | Credential dependency | P26 | Architecture validation |

ADR-TECH-001 and ADR-LIC-001 are accepted (§4).

## 19. Validation

Method and evidence follow [Architecture Validation](../engineering/architecture-validation-and-foundational-tests.md).

| Gate | Verify |
|---|---|
| Architecture readiness | Scope, ownership, dependencies, contracts, data, security, privacy, ADRs |
| Implementation compliance | Boundaries, transactions, idempotency, versioning, authorization, recovery |
| Milestone acceptance | Functionality, compliance, tests, documentation, operations, risks, waivers |

- **Outcomes:** Passed, Failed, Blocked, NotApplicable, Waived.
- **Waivers:** requirement, reason, scope, risk, approver, controls, expiry. They change no ADR or scope.
- Automate deterministic checks and keep human review.
- Implementation compliance is not established.

## 20. Unresolved

- Remaining technology selections, event infrastructure and workflow implementation.
- Contract schemas and domain model details.
- Permission matrix, policy and session technology.
- Revocation objectives and risk classes.
- Availability, performance and capacity targets.
- Encryption in transit and at rest, backup and disaster recovery.
- Jurisdictions, retention, legal holds, privacy intake owner and rights matrix.
- Environments, topology, metrics and alerts.
- Release scope and automated validation checks.
- Discovery consumption of Business events under ADR-P02.
- Permitted Business-to-Business dependencies.
- Membership transitions between Invited and PendingAcceptance.
- Whether `Pending` fully replaces `PendingFile`.
