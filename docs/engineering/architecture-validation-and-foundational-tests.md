EngHub Architecture Validation and Foundational Test Strategy

Document version: 1.1.0
Document status: Draft for review
Approval status: Pending
Document owner: EngHub Engineering Team
Document type: Architecture validation and test strategy
Repository: "hetfs/enghub"
Target path: "docs/engineering/architecture-validation-and-foundational-tests.md"
Last updated: 2026-12-26

---

1. Purpose and Authority

1.1 Purpose

This document defines how EngHub validates its proposed architecture and establishes evidence that foundational engineering constraints are understood, testable, and enforceable.

It provides:

- A structured architecture review process.
- A validation matrix linked to authoritative project documents.
- Foundational architecture fitness requirements.
- Test planning and evidence requirements.
- A process for identifying and resolving architectural findings.
- Acceptance criteria for Milestone 05.

1.2 Authority

This document does not replace or redefine:

- "docs/architecture/system-architecture.md"
- "docs/architecture/domain-model.md"
- "docs/engineering/engineering-standards.md"
- "docs/engineering/technology-stack.md"
- "docs/engineering/repository-structure-and-tooling.md"

The system architecture defines system-level constraints. The domain model defines domain ownership, invariants, and interactions. Engineering standards define implementation and testing expectations.

This document defines how those requirements are reviewed and validated.

Where a contradiction exists, it must be recorded and resolved through the appropriate document owner and approval process. This document must not silently override an authoritative architecture or engineering decision.

1.3 Scope

This milestone covers:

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

---

2. Validation Baseline

The following documents form the validation baseline.

Document| Validation responsibility
"docs/product/product-requirements.md"| Requirement traceability and acceptance criteria
"docs/product/scope.md"| Initial-release boundaries and deferred capabilities
"docs/architecture/system-architecture.md"| System architecture and architectural constraints
"docs/architecture/domain-model.md"| Domain ownership, invariants, and integration contracts
"docs/engineering/engineering-standards.md"| Engineering practices, testing, and quality gates
"docs/engineering/technology-stack.md"| Technology constraints and pending selections
"docs/engineering/repository-structure-and-tooling.md"| Repository boundaries and proposed development tooling

2.1 Baseline approval requirement

The source documents must have an explicit approval state before they can be treated as mandatory implementation baselines.

Until approval:

- Their contents are proposed architectural and engineering constraints.
- Validation findings must distinguish document inconsistencies from implementation defects.
- No proposed technology or tool may be treated as selected.
- Unresolved decisions must remain visible.
- Application implementation remains subject to the existing engineering implementation gate.

2.2 Traceability

Every material validation finding must reference at least one source:

- Product requirement.
- Scope decision.
- Architecture section.
- Domain invariant.
- Engineering standard.
- Architecture Decision Record.

A finding without an identifiable source must be classified as a proposed improvement or an unresolved design question rather than a confirmed violation.

---

3. Architecture Validation Framework

3.1 Validation dimensions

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

3.2 Validation methods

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

3.3 Architecture validation matrix

Area| Primary source| Required validation evidence
Product and release alignment| Product requirements and scope| Traceability and scope review
System boundaries| System architecture| Reviewed context and component views
Domain ownership| Domain model| Ownership and responsibility review
Module dependencies| System architecture and engineering standards| Dependency rules and enforcement approach
Aggregate and transaction boundaries| Domain model and engineering standards| Reviewed consistency boundaries
Integration events| Domain model and system architecture| Event contract and failure-handling review
Authorization| System architecture and domain model| Access-control scenarios
Data lifecycle| Domain model and engineering standards| Ownership, retention, and versioning review
Discovery| System architecture and domain model| Permission-aware retrieval scenarios
File access| Domain model and system architecture| File authorization and validation scenarios
Observability| System architecture and engineering standards| Operational requirements review
Repository structure| Repository structure and tooling| Directory ownership and dependency review

---

4. Foundational Architecture Fitness Requirements

The following requirements must be validated against the existing architecture rather than redefined here.

4.1 Domain ownership

Verify that:

- Each authoritative business capability has one owning domain.
- Cross-domain operations use approved public interfaces.
- Other domains do not directly modify authoritative records.
- Derived projections are not treated as authoritative data.
- Cross-domain references use stable public identifiers.
- Domain-specific authorization requirements remain with the owning domain.

The domain ownership matrix in "docs/architecture/domain-model.md" is the authoritative reference.

4.2 Dependency integrity

Verify that:

- Modules have explicit responsibilities.
- Private module implementations are not imported externally.
- Cross-module operations use approved interfaces.
- Direct cross-domain database writes are prohibited.
- Circular dependencies are rejected.
- Domain rules do not depend on infrastructure-specific implementations.

The implementation mechanism remains subject to the approved technology stack and repository tooling.

4.3 Cross-domain integration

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

The transactional outbox remains a proposed approach in the domain model. This document does not approve its implementation.

4.4 Security and privacy

Validate the authorization scenarios already defined in the system architecture, including:

- Anonymous and authenticated access.
- Resource ownership.
- Cross-organization access.
- Role and scope restrictions.
- Assessor qualification and discipline scope.
- Administrative privileges.
- Public, private, unlisted, and restricted visibility.
- Search result and direct-resource access.
- File and media access.
- Revoked or stale permissions.

Also verify that restricted assessment evidence, personal information, and confidential organizational data cannot leak through search projections, notifications, logs, or public credential verification.

4.5 Data integrity and versioning

Verify that:

- Authoritative records have one owning domain.
- Published definitions preserve immutable versions.
- Historical learner and assessment records reference the exact versions used.
- Evidence provenance and evaluation history are preserved.
- Credential lifecycle changes remain traceable.
- Data retention and deletion respect approved policies.
- Transaction boundaries protect domain-owned invariants.

A hash may support integrity checking but does not establish authorship, authenticity, or competency.

---

5. Foundational Test Strategy

5.1 Testing authority

The required test categories and test-quality rules are defined in section 11 of "docs/engineering/engineering-standards.md".

The testing and architecture validation requirements in section 14 of "docs/architecture/system-architecture.md" provide the system-level validation context.

This document maps those requirements to the evidence expected during Milestone 05.

5.2 Test coverage matrix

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
Recovery| Validate backup, restore, retry, and failure recovery behavior.
Regression| Prevent previously corrected defects from returning.

Not every test category must be implemented during Milestone 05. The milestone must establish which tests are required, how they will be implemented, and what evidence will demonstrate compliance.

5.3 Foundational negative scenarios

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
- External provider failures.
- Partial workflow failures.
- Invalid file metadata and content.
- Historical version mismatches.
- Search-index lag and stale projections.

5.4 Test data requirements

Test data must be:

- Intentional and reproducible.
- Isolated from production data.
- Independent of hidden developer environment state.
- Suitable for testing different roles, organizations, and visibility levels.
- Capable of representing invalid and unexpected states.
- Deterministic for time-sensitive workflows where practical.

5.5 Test failure policy

Required tests must block acceptance when they fail unless an approved exception applies.

Flaky tests must be investigated and corrected rather than routinely ignored or retried until they pass.

Aggregate code coverage must not replace explicit tests for critical domain invariants, authorization boundaries, and high-risk workflows.

---

6. Technical Experiments

6.1 Experiment criteria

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

6.2 Candidate experiments

ID| Experiment| Validation question
EXP-001| Module boundary enforcement| Can the selected structure prevent private cross-module dependencies?
EXP-002| Authorization enforcement| Can resource ownership and organizational scope be enforced consistently?
EXP-003| Reliable event delivery| Can committed state and integration event delivery remain consistent?
EXP-004| Permission-aware discovery| Can search avoid exposing restricted resources?
EXP-005| Evidence versioning| Can historical evaluations preserve the exact evidence and definitions used?
EXP-006| Controlled file access| Can uploaded files be validated and accessed without exposing uncontrolled storage access?

The experiments are candidates, not mandatory technology selections.

6.3 Experiment completion

An experiment is complete when its findings are documented and one of the following is recorded:

- Assumption supported by evidence.
- Assumption rejected and architecture change required.
- Assumption remains unresolved and is assigned for further investigation.
- Experiment deferred with an explicit reason and implementation restriction.

---

7. Architecture Findings and Resolution

7.1 Finding severity

Severity| Definition| Required response
Critical| Fundamental security, ownership, or architectural failure| Must be resolved before milestone acceptance
High| Major consistency, dependency, or correctness problem| Must be resolved or receive explicit risk acceptance
Medium| Significant maintainability or operational concern| Must have a documented mitigation and owner
Low| Limited improvement or non-blocking inconsistency| Record and prioritize

7.2 Finding record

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

7.3 Resolution process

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

---

8. Unresolved Decisions and Implementation Restrictions

The following existing decision identifiers remain authoritative.

Decision| Source| Implementation restriction
SD-001: Initial disciplines| Product scope| Do not assume the initial discipline set.
SD-003: Assessor qualification| Product scope| Do not implement unrestricted assessor authority.
SD-004: Communication model| Product scope and domain model DM-004| Do not assume a messaging or real-time communication architecture.
SD-005: Moderation authority| Product scope| Do not assume governance ownership or escalation rules.
SD-006: Initial jurisdiction| Product scope| Do not finalize jurisdiction-dependent retention or compliance behavior.
SD-007: Capacity and workload| Product scope| Do not treat proposed performance targets as approved acceptance thresholds.
SD-010: Evidence retention| Product scope and domain model DM-005| Do not finalize evidence deletion and retention behavior.
DM-008: Module dependency enforcement| Domain model| Do not claim a particular enforcement tool is approved.
DM-009: Aggregate and schema ownership| Domain model| Do not treat candidate aggregates as final implementation boundaries.
DM-010: Event delivery mechanism| Domain model| Do not assume a transactional outbox or specific worker technology is selected.
ARCH-004: PostgreSQL| System architecture| Remains proposed until the technology decision is approved.

The remaining decisions must be tracked in their authoritative documents.

Milestone 05 may validate that these decisions are visible, have appropriate owners, and have implementation restrictions. It must not silently resolve them.

---

9. Milestone 05 Acceptance Criteria

Milestone 05 is complete only when all applicable conditions below are satisfied.

9.1 Source baseline

- [ ] Product requirements and initial-release scope have explicit review outcomes.
- [ ] System architecture has an explicit review outcome.
- [ ] Domain model has an explicit review outcome.
- [ ] Engineering standards have an explicit review outcome.
- [ ] Technology and tooling decisions are accurately classified as approved, proposed, or open.
- [ ] Cross-document contradictions have been recorded and resolved or formally accepted.

9.2 Architecture validation

- [ ] Domain ownership is consistent across the architecture and domain model.
- [ ] Dependency direction is explicit.
- [ ] Cross-domain integration rules are consistent.
- [ ] Authorization responsibilities are clear.
- [ ] Data ownership and historical versioning requirements are consistent.
- [ ] Search and file access boundaries have been reviewed.
- [ ] Operational and reliability assumptions are documented.
- [ ] Architecture fitness checks have an implementation approach.

9.3 Foundational test readiness

- [ ] Required test categories are aligned with engineering standards.
- [ ] Critical domain invariants have identifiable test scenarios.
- [ ] Authorization and privacy scenarios are specified.
- [ ] Integration failure and duplicate-delivery scenarios are specified.
- [ ] Negative and regression testing expectations are documented.
- [ ] Test data isolation and determinism requirements are defined.
- [ ] Tool-specific implementation remains subject to technology approval.

9.4 Findings and decisions

- [ ] Critical findings are resolved.
- [ ] High-severity findings are resolved or have explicit approved risk acceptance.
- [ ] Medium- and low-severity findings have documented owners and dispositions.
- [ ] Unresolved architecture decisions have owners and implementation restrictions.
- [ ] Required technical experiments have documented outcomes or approved deferrals.
- [ ] No unresolved finding is hidden by a documentation-only change.

9.5 Review outcome

The milestone must receive one explicit outcome:

Outcome| Meaning
Accepted| All acceptance criteria are satisfied.
Accepted with conditions| Remaining non-blocking conditions have approved owners and deadlines.
Rework required| Material findings prevent acceptance.
Blocked| A critical unresolved decision, source-document approval, or risk prevents progression.

Acceptance of Milestone 05 establishes architectural validation readiness. It does not independently authorize implementation of every domain or product capability.

Individual domains must still satisfy the implementation-readiness gate in "docs/architecture/domain-model.md".

---

10. Governance and Maintenance

This document must be reviewed when:

- The system architecture changes materially.
- Domain ownership changes.
- Engineering standards change.
- A new integration mechanism is introduced.
- A security or privacy requirement changes.
- Foundational test requirements change.
- A technical experiment invalidates an architectural assumption.

Changes must preserve traceability to the affected source documents and decisions.

Significant architectural changes require an appropriate Architecture Decision Record.

---

11. References

- "EngHub repository" (https://github.com/hetfs/enghub)
- "System architecture" (https://github.com/hetfs/enghub/blob/main/docs/architecture/system-architecture.md)
- "Domain model" (https://github.com/hetfs/enghub/blob/main/docs/architecture/domain-model.md)
- "Engineering standards" (https://github.com/hetfs/enghub/blob/main/docs/engineering/engineering-standards.md)
- "Technology stack" (https://github.com/hetfs/enghub/blob/main/docs/engineering/technology-stack.md)
- "Repository structure and development tooling" (https://github.com/hetfs/enghub/blob/main/docs/engineering/repository-structure-and-tooling.md)

---

12. Document Control

Attribute| Value
Document owner| EngHub Engineering Team
Document status| Draft for review
Approval status| Pending
Document version| 1.1.0
Approval authority| Project owner
Last updated| 2026-12-26
Approval date| Pending

12.1 Change history

Version| Change
1.0.0| Initial architecture validation and foundational test strategy.
1.1.0| Aligned validation with existing architecture and engineering standards, removed duplicated policy, corrected test coverage, clarified unresolved decisions, and strengthened milestone acceptance requirements.

End of document.
