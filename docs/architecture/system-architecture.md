# EngHub System Architecture

| Field | Value |
|---|---|
| Version | 2.3.0 |
| Status | Draft for review; approval pending |
| Owner | EngHub Architecture Team |
| Path | `docs/architecture/system-architecture.md` (`hetfs/enghub`) |
| Last updated | 2026-12-26 |

## 1. Purpose and Authority

This document defines EngHub's logical structure, module boundaries, interactions and architectural constraints.

| Document | Authority |
|---|---|
| Product scope | Capabilities, release inclusion, exclusions, priorities |
| Product requirements | Behavior within approved scope |
| System architecture | Structure, boundaries, interactions |
| Domain model | Concepts, relationships, states, invariants |
| Engineering standards | Implementation and quality rules |
| Architecture validation | Compliance checks |
| ADRs | Decisions, rationale, status, history |
| Roadmap | Sequencing and milestones |

- ADRs, modules and interfaces never authorize a capability.
- Resolve conflicts through the document that owns the subject, then update dependents. Newer documents do not override approved decisions.

## 2. Product Context

**Pillars:** Education and Learning; Competency Development and Verification; Professional Growth; Economic Participation; Community and Knowledge.

**Direction:** Learn → Practice → Build → Verify → Showcase → Connect → Earn → Advance. This is not R1 scope.

## 3. System Context

```mermaid
flowchart TB
    subgraph Actors["People and Organizations"]
        Learner
        Educator
        Assessor
        Organization["Organization Representative"]
        Professional["Professional Participant"]
        Community["Community Participant"]
        Administrator["Platform Administrator"]
        Governance["Governance Authority"]
    end

    EngHub["EngHub Platform"]

    subgraph External["External Systems"]
        Identity["Identity Providers"]
        Content["Content Providers"]
        Notify["Notification Providers"]
        Storage["Object Storage"]
        Other["Other Approved Integrations"]
    end

    Actors --> EngHub
    EngHub <--> Identity
    EngHub <--> Content
    EngHub --> Notify
    EngHub <--> Storage
    EngHub <--> Other
```

### 3.1 Integration Rules

- Isolate providers behind adapters or module-owned interfaces.
- Provider responses are not automatically authoritative or trusted for authorization.
- Handle authentication, timeouts, retries, duplicates, unknown outcomes, contract changes and reconciliation.
- Minimize shared data and respect licence and access restrictions.
- Known withdrawal, revocation, deletion or restriction blocks discovery and delivery.
- During temporary refresh failures, clearly identified stale metadata may remain. It never overrides a known restriction.

## 4. Logical Architecture

EngHub starts as a modular monolith. Technology choices belong to the technology stack document.

```mermaid
flowchart TB
    subgraph Experience["Experience Layer"]
        Web
        Mobile
        Admin["Administration"]
        Clients["Approved External Clients"]
    end

    subgraph Application["Application Layer"]
        API["Application Interfaces"]
        Commands["Command Handlers"]
        Queries["Query Handlers"]
        Authz["Authorization Enforcement"]
    end

    subgraph Domain["Domain Layer"]
        Platform["Platform Modules"]
        Business["Business Modules"]
        Gov["Governance"]
        Workflow["Workflow Coordination"]
    end

    subgraph Infrastructure["Infrastructure Layer"]
        DB["Relational Persistence"]
        Outbox["Transactional Outbox"]
        Objects["Object Storage"]
        Adapters["External Adapters"]
        Delivery["Event Delivery"]
        Observe["Observability"]
    end

    Experience --> API
    API --> Commands
    API --> Queries
    Commands --> Authz
    Queries --> Authz
    Authz --> Domain
    Domain --> Infrastructure
```

| Layer | Responsibility |
|---|---|
| Experience | User interaction; no authoritative rules or security decisions |
| Application | Validation, dispatch, authorization integration, idempotency, workflow initiation |
| Domain | Rules, state, invariants, events, transaction boundaries |
| Infrastructure | Technical services; owns no business rules |

## 5. Modules and Dependencies

### 5.1 Ownership

| Module | Class | Owns |
|---|---|---|
| Identity and Access | Platform | Accounts, authentication, sessions, shared authorization, memberships, invitations, roles |
| Media | Platform | File identity, versions, storage, scanning, quarantine, availability |
| Audit | Platform | Accountability records, controlled append |
| Notifications | Platform | Requests, routing, templates, delivery |
| Discovery | Platform | Derived indexes, search, ranking |
| Organizations | Business | Profiles, classification, status, verification state |
| Education | Business | Catalog, pathways, content governance, content providers |
| Learning | Business | Enrollment, delivery, progress, completion |
| Assessment | Business | Assessments, evidence eligibility, decisions, competencies |
| Credentials | Business | Credential eligibility, issuance, lifecycle |
| Professional Development | Business | Professional profiles, development, opportunities |
| Economic Participation | Business | Participation and earning workflows |
| Community | Business | Discussions, collaboration, moderation |
| Governance | Governance | Cases, adjudication, authority, rationale, history |
| Workflow Coordination | Coordination | Execution state, history, retries, escalation |

- Learning uses Education's definitions and does not award competencies.
- Professional Development does not duplicate identity, learning or competency authority.
- Economic Participation does not imply a marketplace or payment capability.
- Audit does not replace domain or workflow history.

### 5.2 Dependency Direction

```mermaid
flowchart TB
    Experience --> Application
    Application --> Business
    Application --> Platform
    Application --> Governance
    Application --> Workflow["Workflow Coordination"]

    Business --> Platform
    Governance --> Platform
    Workflow --> Platform
    Governance -. "decision contract" .-> Business
    Workflow -. "participant contract" .-> Business

    Business --> Infrastructure
    Platform --> Infrastructure
    Governance --> Infrastructure
    Workflow --> Infrastructure
```

- Modules interact only through public contracts, never another module's private persistence.
- Platform modules never depend on Business modules.
- Circular dependencies are prohibited.
- Dependencies are explicit and reviewable. Arrows do not permit arbitrary calls.

### 5.3 Contracts

Contracts define owner, fields, semantics, validation, authorization, idempotency, version compatibility, errors and lifecycle effects.

- **Commands:** the owner validates identity, authorization, eligibility, state, preconditions, idempotency key and expected aggregate version.
- **Queries:** respect ownership, authorization, data minimization, disclosure and projection freshness.
- **Events:** communicate committed facts.

## 6. Data and Consistency

### 6.1 Persistence

- **Planned:** PostgreSQL for transactional records; object storage for files.
- A shared database never implies shared ownership.
- Preserve history for decisions, evidence identity, file versions and workflows.
- Derived data names its source, supports rebuild or reconciliation, and never overrides authoritative state.

### 6.2 Transactions

No distributed database transactions.

| Transaction | Commits atomically |
|---|---|
| Producer | Business change, required audit, outbox, command idempotency record |
| Consumer | State change, consumer receipt, required audit, new outbox events |

- A separate publisher delivers committed events.
- Audit failure fails any operation requiring audit. Separating Audit storage requires a new ADR preserving or replacing this guarantee.

### 6.3 Idempotency

| Case | Rule |
|---|---|
| Same command key and payload | Return original result |
| Same key, different payload | Reject as conflict |
| Concurrent duplicates | Execute once |
| Duplicate event with receipt | No repeated effect |
| Workflow retry | Reuse the participant operation identity |
| External side effect | Use provider keys where available; exactly-once is not promised |

Command keys are stable and scoped.

### 6.4 Status, Compensation and Reconciliation

- **Statuses, defined per contract:** Requested, Accepted, Pending, Completed, Rejected, Failed, Unknown, Escalated. Accepted is not Completed.
- **Compensation:** performed by the record's owner; not a global rollback.
- **Reconciliation:** mandatory for missed, delayed or duplicate processing, stale state, unknown outcomes, failed compensation and lifecycle mismatches.
- **Outcomes:** Consistent, Recovered, Pending, Unresolved, Escalated, Failed.
- Owners correct their own records; corrections are idempotent and audited where required.

## 7. Events

**Delivery:** at least once. Assume no global ordering, immediacy or downstream completion.

**Envelope:** event ID, type, `eventVersion` (schema), aggregate ID, `aggregateVersion` (state), producer, time, correlation ID, causation ID, payload.

- Breaking changes need a new `eventVersion`.
- Consumers validate schema and aggregate versions; test compatibility.
- Never silently discard malformed or unsupported events.
- Historical events keep their schema identity; upcasting is governed.
- **Recovery:** delivery retry, consumer reprocessing, projection rebuild and business correction are distinct.
- **Failures:** bounded retries with backoff, durable records, dead-letter handling, recovery procedures, escalation.
- **Replay:** authorized, audited, bounded and provenance-preserving. It creates no new business decision and bypasses no rules.

## 8. Workflows

Workflow Coordination owns instance identity, definition version, state, history, invocations, retries, timeouts, compensation progress and escalation. Participants own their records, rules, transactions and corrections.

```mermaid
flowchart TD
    Requested --> Accepted --> Invoke["Invoke Participant"]
    Invoke --> Evaluate{"Outcome"}
    Evaluate -->|Success| Done{"All Participants Complete?"}
    Done -->|No| Invoke
    Done -->|Yes| Completed
    Evaluate -->|Pending| Wait["Wait or Retry"] --> Invoke
    Evaluate -->|Failure| Compensate["Request Compensation"]
    Evaluate -->|Unknown| Resolve["Resolve Outcome"]
    Resolve -->|Known| Evaluate
    Resolve -->|Unresolved| Escalated
    Compensate -->|Recovered| Failed["Failed, Compensated"]
    Compensate -->|Unresolved| Escalated
```

- Each workflow defines its sequence, success criteria, failure handling and compensation.
- Resolve unknown outcomes by receipt, status query, reconciliation or authorized recovery before any irreversible retry.
- Running instances keep their definition version; migration needs an explicit policy.

## 9. Evidence and Competency

### 9.1 Evidence

| Identifier | Meaning | Owner |
|---|---|---|
| `mediaAssetId` | Logical file | Media |
| `fileVersionId` | Immutable content version | Media |
| `evidenceReferenceId` | File version linked to an assessment context | Assessment |

- Each assessment context creates its own reference. Replacement uploads never change it. Storage paths are not identity.
- **States:** Eligible, Pending, Invalidated, Unavailable, UnderReview.
- Media decides file status; Assessment decides eligibility.
- Each decision records the file version and observed status version.
- Quarantine, rejection, deletion or revocation triggers review of evidence, decisions and competencies as separate transitions.
- Restoring a file requires reevaluation; nothing is restored automatically.
- **Accepted risk:** status check and decision are not atomic. Monitor the exposure window.
- Learners see state, permitted reason, required action and any review.

**Media events:** `MediaAssetCreated`, `MediaFileVersionUploaded`, `MediaFileVersionScanStarted`, `MediaFileVersionScanPassed`, `MediaFileVersionScanFailed`, `MediaFileVersionQuarantined`, `MediaFileVersionRejected`, `MediaFileVersionAvailabilityRevoked`, `MediaFileVersionDeleted`, `MediaFileVersionRestored`

### 9.2 Competency

- **States:** Pending, Awarded, UnderReview, Suspended, Invalidated, Expired.
- Transitions are policy-driven; there is no universal expiry.
- Decisions keep version, history, evidence, context and rationale.
- **Events:** `CompetencyAwarded`, `CompetencyReviewStarted`, `CompetencySuspended`, `CompetencyInvalidated`, `CompetencyExpired`, `CompetencyRestored`

### 9.3 Credentials

- Record the exact competency decision IDs and versions used.
- **Dependency states:** Satisfied, Pending, Unsatisfied, UnderReview, Invalidated.
- Unknown or stale data never satisfies eligibility.
- Suspension, invalidation or restoration triggers reevaluation, never automatic restoration.

## 10. Authorization

- **Model:** RBAC, ABAC and ReBAC, with Policy Decision and Enforcement Points.
- **Ownership:** Identity and Access owns shared authorization; Business modules own resource state and eligibility.
- **Outcomes:** Permit, Deny, NotApplicable, Indeterminate. Only Permit allows.
- **Enforcement:** server-side and resource-level, using trusted identity. Validate client claims and record security-sensitive outcomes where required.

**Revocation** covers suspension, deactivation, role or membership removal, relationship or policy changes, and administrative, security or governance actions.

- Publish changes by event, invalidate caches and reconcile.
- Authoritative boundaries enforce immediately; derived state converges.
- High-risk operations never use stale state; lower-risk caching needs an explicit, bounded policy.
- Tokens and sessions do not prove current authorization.
- Long-running operations recheck at risk-based checkpoints.
- Revocation does not roll back committed transactions.

## 11. Governance

**Decision envelope:** `governanceDecisionId`, `governanceCaseId`, `decisionType`, `targetModule`, `targetResourceId`, `decisionOutcome`, `decisionAuthority`, `decisionPolicyVersion`, `decidedAt`, `reason`, `evidenceReferences`, `correlationId`, `causationId`.

- The target validates authority, resource, state transition, policy, idempotency, evidence and authorization before applying.
- **States:** Submitted, Accepted, Applied, Rejected, Pending, Failed, Unknown, Escalated.
- Distinguish business rejection from technical failure; preserve revisions.

## 12. Accounts and Organizations

| Record | Owner | States |
|---|---|---|
| Account | Identity and Access | Registered, VerificationPending, Active, Suspended, Deactivated |
| Organization | Organizations | Draft, Submitted, UnderReview, Verified, Rejected, Suspended, Deactivated |
| Membership | Identity and Access | Invited, PendingAcceptance, Active, Suspended, Revoked, Expired |

- Memberships record subject, organization, type, roles, grantor, effective period, status and version.
- Invitations have stable IDs, expiry and explicit acceptance.
- Role changes require authorization and trigger reevaluation.
- Email address or domain alone never establishes membership.

## 13. Notifications and Discovery

**Notifications**

- Business modules decide whether, why, whom and how urgent; Notifications delivers.
- Requests are durable; attempts are observable and deduplicated.
- Reconcile unknown provider outcomes before unsafe retries.
- Failure does not roll back the originating operation.
- Respect preferences and version templates.
- Delivered means provider-reported, not read.

**Discovery**

- Indexes are eventually consistent, rebuildable and reconciled.
- Never leak protected information.
- Check authoritative sources where access or state may have changed.

## 14. Privacy and Retention

Modules own their data lifecycle. Workflow Coordination tracks cross-domain requests.

- **Operations:** access, correction, restriction, retention, deletion, anonymization, export.
- **Request states:** Received, VerificationPending, Accepted, Processing, PartiallyCompleted, Completed, Rejected, OnHold, Escalated, Failed.
- **Coverage:** records, replicas, indexes, caches, exports, projections, processors, backups, integrations.
- Legal holds are explicit; release triggers reevaluation.
- Deletion requests do not override accountability or retention obligations.
- Minimize personal data in audit records.

## 15. Security and Operations

- Control file upload, scanning, retrieval, deletion and restoration.
- Keep secrets out of code, contracts, events and ordinary logs.
- Audit security-sensitive operations.
- **Trace:** request, command, event, aggregate, workflow, operation, correlation and causation IDs; status, retries, failure class, escalation.
- **Monitor:** backlogs, failures, lag, duplicates, unsupported versions, timeouts, unknown outcomes, compensation, reconciliation, lifecycle and revocation propagation, index freshness.
- Observability data follows privacy and security rules.

## 16. Evolution

- Scale first through query tuning, background processing, caching, projections and workload isolation.
- Service extraction needs documented justification covering operations, scaling, ownership, transactions, audit, events, authorization, failures, workflows, privacy and security.
- Extraction adds no cross-service database access or distributed transactions.
- Material changes to ownership, dependencies, consistency, security or data lifecycle need explicit review.

## 17. Release Boundaries

| Capability | Status |
|---|---|
| Institutional verification | Deferred for R1 |
| Mentorship | Deferred |
| Credential issuance | Conditional or deferred |
| Economic transaction processing | Not authorized |

Scope changes state the reason and impact on capabilities, dependencies, architecture, security, privacy, governance and operations, and require product approval.

## 18. Decisions

All listed as Approved. Records belong in `docs/decisions/`; their presence is unverified.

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

## 19. Validation

Each ADR obligation records requirement, boundary, method, evidence and status.

| Gate | Verify |
|---|---|
| Architecture readiness | Scope, ownership, dependencies, contracts, data, security, privacy, ADRs, obligations |
| Implementation compliance | Boundaries, contracts, transactions, idempotency, versioning, authorization, invariants, recovery |
| Milestone acceptance | Functionality, compliance, tests, security, privacy, documentation, operations, risks, waivers |

- **Outcomes:** Passed, Failed, Blocked, NotApplicable, Waived.
- **Waivers:** requirement, reason, scope, risk, approver, compensating controls, review or expiry date. They change no ADR or scope.
- Automate deterministic checks and keep human review.
- Implementation compliance is not yet established.

## 20. Unresolved

- Technology stack, event infrastructure and workflow implementation
- Domain model details and contract schemas
- Permission matrix, policy and token or session technology
- Revocation objectives and risk classes
- Jurisdictions, retention, legal holds, privacy request intake owner and rights matrix
- Metrics, alerts, environments, topology and disaster recovery
- Release scope and automated validation checks
- Whether Discovery's consumption of Business events complies with ADR-P02
- Which Business-to-Business dependencies are permitted
- Whether `Pending` fully replaces the earlier `PendingFile` label

## 21. References

- `docs/product/scope.md`
- `docs/product/product-requirements.md`
- `docs/architecture/domain-model.md`
- `docs/engineering/engineering-standards.md`
- `docs/engineering/architecture-validation-and-foundational-tests.md`
- `docs/engineering/repository-structure-and-tooling.md`
- `docs/engineering/technology-stack.md`
- `docs/decisions/README.md`
