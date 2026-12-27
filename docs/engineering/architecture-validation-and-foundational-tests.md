EngHub Architecture Validation and Foundational Test Strategy

Attribute| Value
Version| 1.2.0
Status| Draft for review
Approval| Pending
Owner| EngHub Engineering Team
Repository| "hetfs/enghub"
Last updated| 2026-12-27

1. Purpose and Authority

1.1 Purpose

This document defines how EngHub validates its architecture and establishes evidence that foundational engineering constraints are understood, testable, and enforceable.

It provides:

- A structured architecture review process.
- A validation matrix linked to authoritative project documents.
- Foundational architecture fitness requirements.
- Test planning and evidence requirements.
- A process for identifying and resolving architectural findings.
- Acceptance criteria for Milestone 05.

1.2 Authority

This document does not replace or redefine:

- "System Architecture" (../architecture/system-architecture.md)
- "Domain Model" (../architecture/domain-model.md)
- "Engineering Standards" (engineering-standards.md)
- "Technology Stack" (technology-stack.md)
- "Repository Structure and Tooling" (repository-structure-and-tooling.md)

The System Architecture defines system-level constraints. The Domain Model defines domain ownership, invariants, and interactions. Engineering Standards define implementation and testing practices. The Technology Stack records technology decisions and their approval status.

This document defines how those requirements are reviewed and validated.

Where documents contradict one another, the conflict must be recorded and resolved through the appropriate document owner and approval process. This document must not silently override an authoritative architecture or engineering decision.

An architecture document describing a design does not, by itself, prove that its underlying ADR has been approved. Decision status must be verified against the actual decision record.

1.3 Scope

Milestone 05 covers:

- Architectural consistency.
- Domain ownership and dependency boundaries.
- Cross-domain integration principles.
- Security and privacy constraints.
- Data integrity and versioning.
- Foundational test requirements.
- Architecture fitness validation.
- Technical experiments where evidence is insufficient.
- Milestone acceptance and implementation readiness.

It does not authorize application implementation, finalize technology selections, or approve unresolved architecture decisions.

2. Validation Baseline

The following documents form the validation baseline.

Document| Validation responsibility
"Product Requirements" (../product/product-requirements.md)| Requirement traceability and acceptance criteria
"Product Scope" (../product/scope.md)| Initial-release boundaries and deferred capabilities
"System Architecture" (../architecture/system-architecture.md)| System architecture and architectural constraints
"Domain Model" (../architecture/domain-model.md)| Domain ownership, invariants, and integration contracts
"Engineering Standards" (engineering-standards.md)| Engineering practices, testing, and quality expectations
"Technology Stack" (technology-stack.md)| Technology constraints and selection status
"Repository Structure and Tooling" (repository-structure-and-tooling.md)| Repository boundaries and development tooling
"Architecture Decision Records" (../decisions/)| Recorded architectural decisions and approval evidence

2.1 Baseline Approval Requirement

Source documents must have explicit approval states before they can be treated as mandatory implementation baselines.

Until approval:

- Their contents remain proposed architectural and engineering constraints.
- Validation findings must distinguish document inconsistencies from implementation defects.
- No proposed technology or tool may be treated as selected.
- Unresolved decisions must remain visible.
- Application implementation remains subject to the existing engineering implementation gate.

An ADR referenced as accepted or approved must be present, internally consistent, and carry the required approval information.

2.2 Traceability

Every material validation finding must reference at least one source:

- Product requirement.
- Scope decision.
- Architecture section.
- Domain invariant.
- Engineering standard.
- Technology decision.
- Architecture Decision Record.

A finding without an identifiable source must be classified as a proposed improvement or unresolved design question rather than a confirmed violation.

3. Architecture Validation Framework

3.1 Validation Dimensions

Dimension| Validation objective
Product alignment| Architecture supports the approved product direction and release boundaries.
Architectural consistency| Architecture documents describe compatible responsibilities and constraints.
Domain integrity| Domain ownership and invariants remain explicit.
Dependency integrity| Module boundaries and dependency direction are enforceable.
Integration integrity| Cross-domain operations have defined contracts and failure behavior.
Security and privacy| Protected resources and sensitive information have appropriate controls.
Data integrity| Authoritative ownership, versioning, and historical records are preserved.
Testability| Critical behavior can be verified through repeatable tests.
Operational feasibility| Reliability and operational responsibilities are understood.
Decision integrity| Architectural decisions have traceable records and valid approval states.

3.2 Validation Methods

Use the following methods where appropriate:

- Document consistency review.
- Domain ownership review.
- Architecture diagram inspection.
- Dependency analysis.
- Static analysis.
- Automated architecture fitness tests.
- Contract validation.
- Security scenario review.
- Technical experiments.
- Test execution.
- Senior engineering review.

A validation result must include supporting evidence. A documented intention is not proof that an implementation constraint is enforced.

3.3 Architecture Validation Matrix

Area| Primary source| Required validation evidence
Product and release alignment| Product requirements and scope| Traceability and scope review
System boundaries| System Architecture| Reviewed context and component views
Domain ownership| Domain Model| Ownership and responsibility review
Module dependencies| System Architecture and Engineering Standards| Dependency rules and enforcement approach
Aggregate and transaction boundaries| Domain Model and System Architecture| Reviewed consistency boundaries
Integration events| Domain Model and System Architecture| Event contract and failure-handling review
Authorization| System Architecture and Domain Model| Access-control scenarios
Data lifecycle| Domain Model and Engineering Standards| Ownership, retention, and versioning review
Discovery| System Architecture and Domain Model| Permission-aware retrieval scenarios
File access| Domain Model and System Architecture| File authorization and validation scenarios
Observability| System Architecture and Engineering Standards| Operational requirements review
Infrastructure| Technology Stack and Engineering Standards| Infrastructure capability and operational-readiness review
Repository structure| Repository Structure and Tooling| Directory ownership and dependency review
Decision records| Architecture Decision Records| Record existence, approval, and consistency review

4. Foundational Architecture Fitness Requirements

The following requirements must be validated against the existing architecture rather than redefined here.

4.1 Domain Ownership

Verify that:

- Each authoritative business capability has one owning domain.
- Cross-domain operations use approved public interfaces.
- Other domains do not directly modify authoritative records.
- Derived projections are not treated as authoritative data.
- Cross-domain references use stable public identifiers.
- Domain-specific authorization requirements remain with the owning domain.

The ownership matrix in the "Domain Model" (../architecture/domain-model.md) is the authoritative reference.

4.2 Dependency Integrity

Verify that:

- Modules have explicit responsibilities.
- Private module implementations are not imported externally.
- Cross-module operations use approved interfaces.
- Direct cross-domain database writes are prohibited.
- Circular dependencies are rejected.
- Domain rules do not depend on infrastructure-specific implementations.

The implementation mechanism remains subject to the approved Technology Stack and Repository Structure and Tooling.

4.3 Cross-Domain Integration

Verify that integration contracts define, where applicable:

- Event identity and schema version.
- Owning domain and resource identifier.
- Correlation information.
- Authorization context.
- Idempotency expectations.
- Retry and recovery behavior.
- Failure classification.
- Observability requirements.

Consumers must tolerate duplicate and out-of-order delivery.

Transactional Outbox Consistency

The System Architecture describes a transactional-outbox design in which a producer commits its business change, required audit record, outbox record, and command idempotency record atomically. It also describes consumer receipts, subsequent events, and separate event publication.

The validation document must not independently approve or reject that design.

Before implementation, verify:

1. The Domain Model defines compatible event-delivery ownership and contracts.
2. The referenced transactional-outbox ADR exists in the repository.
3. The ADR contains the required context, decision, consequences, and approval status.
4. The System Architecture, Domain Model, and ADR agree on transaction boundaries and failure behavior.
5. The Technology Stack does not imply an unapproved broker or worker technology.
6. The design has an appropriate validation approach for duplicate delivery, publication failure, consumer retries, and reconciliation.

Until these checks are complete, treat the transactional-outbox design as an architectural proposal requiring decision-record verification. Do not claim that its implementation has been approved.

4.4 Security and Privacy

Validate the authorization scenarios defined in the System Architecture, including:

- Anonymous and authenticated access.
- Resource ownership.
- Cross-organization access.
- Role and scope restrictions.
- Assessor qualification and discipline scope.
- Administrative privileges.
- Public, private, unlisted, and restricted visibility.
- Search-result and direct-resource access.
- File and media access.
- Revoked or stale permissions.

Also verify that restricted assessment evidence, personal information, and confidential organizational data cannot leak through search projections, notifications, logs, or public credential verification.

4.5 Data Integrity and Versioning

Verify that:

- Authoritative records have one owning domain.
- Published definitions preserve immutable versions.
- Historical learner and assessment records reference the exact versions used.
- Evidence provenance and evaluation history are preserved.
- Credential lifecycle changes remain traceable.
- Data retention and deletion respect approved policies.
- Transaction boundaries protect domain-owned invariants.

A hash may support integrity checking but does not establish authorship, authenticity, or competency.

4.6 Infrastructure and Operational Foundations

Validate that the architecture identifies the infrastructure capabilities needed to operate the application safely.

Review:

- Environment separation.
- Network boundaries and ingress.
- TLS and transport protection.
- Secrets management and access control.
- Persistent storage and object storage.
- Backup and restoration.
- Deployment and rollback procedures.
- Logging, metrics, tracing, and alerting.
- Operational ownership and escalation.

These are capability-level requirements. This validation document does not select an infrastructure provider, IaC tool, CI platform, or deployment technology.

The validation plan must identify the evidence required to show that each applicable capability is understood and can be tested.

5. Foundational Test Strategy

5.1 Testing Authority

The required test categories and test-quality rules are defined in "Engineering Standards" (engineering-standards.md).

The System Architecture defines system-level constraints that must be validated through appropriate tests and reviews.

This document maps those requirements to the evidence expected during Milestone 05.

5.2 Test Coverage Matrix

Test category| Foundational validation objective
Unit| Validate isolated domain and application behavior.
Domain invariant| Protect ownership, lifecycle, and state-transition rules.
Application service| Validate use-case orchestration.
API| Validate request, response, and authorization behavior.
Module integration| Validate module behavior with its persistence and infrastructure adapters.
Contract| Validate public interfaces and event compatibility.
End-to-end| Validate critical cross-domain user journeys.
Security| Validate authentication, authorization, and protected data boundaries.
Performance| Validate behavior against approved workload models.
Accessibility| Validate applicable interface and content requirements.
Migration| Validate schema changes and data preservation.
Infrastructure| Validate environment, configuration, deployment, and infrastructure constraints.
Recovery| Validate backup, restoration, retry, and failure recovery behavior.
Regression| Prevent previously corrected defects from returning.

Not every test category must be implemented during Milestone 05. The milestone must establish which tests are required, how they will be implemented, and what evidence will demonstrate compliance.

5.3 Foundational Negative Scenarios

The validation plan must account for:

- Missing required values.
- Null and empty inputs.
- Invalid formats and identifiers.
- Duplicate requests and submissions.
- Invalid state transitions.
- Unauthorized resource access.
- Cross-organization access.
- Expired and revoked sessions or records.
- Stale permissions.
- Concurrent updates.
- Duplicate event delivery.
- Out-of-order integration events.
- Event publication failure.
- Consumer processing failure.
- External provider failures.
- Partial workflow failures.
- Invalid file metadata and content.
- Historical version mismatches.
- Search-index lag and stale projections.
- Failed deployment and restoration scenarios.

5.4 Test Data Requirements

Test data must be:

- Intentional and reproducible.
- Isolated from production data.
- Independent of hidden developer environment state.
- Suitable for testing different roles, organizations, and visibility levels.
- Capable of representing invalid and unexpected states.
- Deterministic for time-sensitive workflows where practical.

5.5 Test Failure Policy

Required tests must block acceptance when they fail unless an approved exception applies.

Flaky tests must be investigated and corrected rather than routinely ignored or retried until they pass.

Aggregate code coverage must not replace explicit tests for critical domain invariants, authorization boundaries, and high-risk workflows.

6. Technical Experiments

6.1 Experiment Criteria

A technical experiment is required when a material architectural assumption cannot be established through document review or existing evidence.

Each experiment must record:

- Experiment identifier.
- Architectural assumption.
- Question being investigated.
- Minimum experiment scope.
- Expected evidence.
- Success and failure criteria.
- Findings.
- Architectural consequences.
- Required ADR or documentation changes.

Experiments must remain isolated and must not become production implementation by default.

6.2 Candidate Experiments

ID| Experiment| Validation question
EXP-001| Module boundary enforcement| Can the selected structure prevent private cross-module dependencies?
EXP-002| Authorization enforcement| Can resource ownership and organizational scope be enforced consistently?
EXP-003| Reliable event delivery| Can committed state and integration event delivery remain consistent?
EXP-004| Permission-aware discovery| Can search avoid exposing restricted resources?
EXP-005| Evidence versioning| Can historical evaluations preserve the exact evidence and definitions used?
EXP-006| Controlled file access| Can uploaded files be validated and accessed without exposing uncontrolled storage access?
EXP-007| Infrastructure validation| Can required infrastructure constraints be validated without depending on uncontrolled environment state?

These experiments are candidates, not mandatory technology selections.

6.3 Experiment Completion

An experiment is complete when its findings are documented and one of the following is recorded:

- Assumption supported by evidence.
- Assumption rejected and architecture change required.
- Assumption remains unresolved and is assigned for further investigation.
- Experiment deferred with an explicit reason and implementation restriction.

7. Architecture Findings and Resolution

7.1 Finding Severity

Severity| Definition| Required response
Critical| Fundamental security, ownership, or architectural failure| Must be resolved before milestone acceptance
High| Major consistency, dependency, or correctness problem| Must be resolved or receive explicit risk acceptance
Medium| Significant maintainability or operational concern| Must have a documented mitigation and owner
Low| Limited improvement or non-blocking inconsistency| Record and prioritize

7.2 Finding Record

Each finding must contain:

Attribute| Description
Finding ID| Stable identifier
Title| Concise description
Source| Relevant requirement or document section
Evidence| Observed inconsistency or test result
Impact| Architectural, security, operational, or product consequence
Severity| Critical, High, Medium, or Low
Owner| Responsible person or team
Resolution| Agreed correction or mitigation
Status| Open, In Progress, Resolved, Accepted Risk, or Deferred
Verification| Evidence that the correction is effective

7.3 Resolution Process

1. Identify the affected requirements and documents.
2. Determine the authoritative source.
3. Establish whether the issue is a contradiction, omission, implementation defect, or unresolved decision.
4. Propose the smallest consistent correction.
5. Assess downstream impacts.
6. Obtain required approval.
7. Update the affected document or implementation.
8. Re-run relevant validation checks.
9. Record the final evidence and disposition.

A finding must not be marked resolved merely because its documentation was changed. The correction must be verified.

8. Unresolved Decisions and Implementation Restrictions

The following existing decision identifiers must be checked against their authoritative sources.

Decision| Source| Implementation restriction
SD-001: Initial disciplines| Product Scope| Do not assume the initial discipline set.
SD-003: Assessor qualification| Product Scope| Do not implement unrestricted assessor authority.
SD-004: Communication model| Product Scope and Domain Model DM-004| Do not assume a messaging or real-time communication architecture.
SD-005: Moderation authority| Product Scope| Do not assume governance ownership or escalation rules.
SD-006: Initial jurisdiction| Product Scope| Do not finalize jurisdiction-dependent retention or compliance behavior.
SD-007: Capacity and workload| Product Scope| Do not treat proposed performance targets as approved acceptance thresholds.
SD-010: Evidence retention| Product Scope and Domain Model DM-005| Do not finalize evidence deletion and retention behavior.
DM-008: Module dependency enforcement| Domain Model| Do not claim a particular enforcement tool is approved.
DM-009: Aggregate and schema ownership| Domain Model| Do not treat candidate aggregates as final implementation boundaries.
DM-010: Event delivery mechanism| Domain Model| Do not assume a specific worker, broker, or delivery technology is selected.
ARCH-004: PostgreSQL| System Architecture| Remains proposed until the Technology Stack records an approved selection.

8.1 ADR Verification

The System Architecture contains a decision table that identifies several architectural decisions as approved. The repository must be checked to establish whether each referenced ADR actually exists and has the stated approval status.

For each referenced decision:

- Confirm the ADR file exists.
- Confirm its identifier and subject match the architecture reference.
- Confirm its status and approval information.
- Confirm the decision is consistent with current architecture and domain ownership.
- Identify superseded or conflicting decisions.
- Record missing or inconsistent records as validation findings.

A decision must not be treated as approved solely because an architecture document labels it approved.

The remaining decisions must be tracked in their authoritative documents. Milestone 05 may validate that decisions are visible, have appropriate owners, and have implementation restrictions. It must not silently resolve them.

9. Milestone 05 Acceptance Criteria

Milestone 05 is complete only when all applicable conditions below are satisfied.

9.1 Source Baseline

- [ ] Product requirements and initial-release scope have explicit review outcomes.
- [ ] System Architecture has an explicit review outcome.
- [ ] Domain Model has an explicit review outcome.
- [ ] Engineering Standards have an explicit review outcome.
- [ ] Technology and tooling decisions are accurately classified as approved, proposed, or open.
- [ ] Referenced ADRs have been checked for existence and approval status.
- [ ] Cross-document contradictions have been recorded and resolved or formally accepted.

9.2 Architecture Validation

- [ ] Domain ownership is consistent across the architecture and Domain Model.
- [ ] Dependency direction is explicit.
- [ ] Cross-domain integration rules are consistent.
- [ ] Transaction boundaries and event-delivery assumptions are consistent.
- [ ] Authorization responsibilities are clear.
- [ ] Data ownership and historical versioning requirements are consistent.
- [ ] Search and file-access boundaries have been reviewed.
- [ ] Infrastructure and operational assumptions are documented.
- [ ] Architecture fitness checks have an implementation approach.

9.3 Foundational Test Readiness

- [ ] Required test categories are aligned with Engineering Standards.
- [ ] Critical domain invariants have identifiable test scenarios.
- [ ] Authorization and privacy scenarios are specified.
- [ ] Integration failure and duplicate-delivery scenarios are specified.
- [ ] Negative and regression testing expectations are documented.
- [ ] Test data isolation and determinism requirements are defined.
- [ ] Infrastructure and recovery validation requirements are identified.
- [ ] Tool-specific implementation remains subject to technology approval.

9.4 Findings and Decisions

- [ ] Critical findings are resolved.
- [ ] High-severity findings are resolved or have explicit approved risk acceptance.
- [ ] Medium- and low-severity findings have documented owners and dispositions.
- [ ] Unresolved architecture decisions have owners and implementation restrictions.
- [ ] Required technical experiments have documented outcomes or approved deferrals.
- [ ] No unresolved finding is hidden by a documentation-only change.

9.5 Review Outcome

The milestone must receive one explicit outcome:

Outcome| Meaning
Accepted| All acceptance criteria are satisfied.
Accepted with conditions| Remaining non-blocking conditions have approved owners and deadlines.
Rework required| Material findings prevent acceptance.
Blocked| A critical unresolved decision, source-document approval, or risk prevents progression.

Acceptance of Milestone 05 establishes architectural validation readiness. It does not independently authorize implementation of every domain or product capability.

Individual domains must still satisfy the implementation-readiness gate in the Domain Model.

10. Governance and Maintenance

This document must be reviewed when:

- The System Architecture changes materially.
- Domain ownership changes.
- Engineering Standards change.
- A new integration mechanism is introduced.
- A security or privacy requirement changes.
- Foundational test requirements change.
- A technical experiment invalidates an architectural assumption.
- An ADR is accepted, superseded, or withdrawn in a way that affects validation requirements.

Changes must preserve traceability to the affected source documents and decisions.

Significant architectural changes require an appropriate Architecture Decision Record.

11. References

- "EngHub Repository" (https://github.com/hetfs/enghub)
- "System Architecture" (../architecture/system-architecture.md)
- "Domain Model" (../architecture/domain-model.md)
- "Engineering Standards" (engineering-standards.md)
- "Technology Stack" (technology-stack.md)
- "Repository Structure and Tooling" (repository-structure-and-tooling.md)
- "Architecture Decision Records" (../decisions/)

12. Document Control

Attribute| Value
Document owner| EngHub Engineering Team
Document status| Draft for review
Approval status| Pending
Document version| 1.2.0
Approval authority| Project owner
Last updated| 2026-12-27
Approval date| Pending

12.1 Change History

Version| Change
1.0.0| Initial architecture validation and foundational test strategy.
1.1.0| Aligned validation with existing architecture and engineering standards, removed duplicated policy, corrected test coverage, clarified unresolved decisions, and strengthened milestone acceptance requirements.
1.2.0| Clarified ADR verification, reconciled transactional-outbox validation with the System Architecture, added infrastructure validation, and strengthened decision traceability.
