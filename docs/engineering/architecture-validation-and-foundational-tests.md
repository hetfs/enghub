EngHub Architecture Validation and Foundational Test Strategy

Document version: 1.0.0
Document status: Draft for review
Approval status: Pending
Document owner: EngHub Engineering Team
Document type: Architecture validation and test strategy
Repository: "hetfs/enghub"
Target path: "docs/engineering/architecture-validation-and-foundational-tests.md"
Last updated: 2026-12-26

---

1. Introduction

1.1 Purpose

This document defines the validation strategy and foundational testing requirements for EngHub.

It establishes the checks required to determine whether the proposed product architecture, domain model, repository structure, engineering standards, and technology direction are sufficiently consistent and testable to support application implementation.

The strategy covers:

- Architecture consistency and completeness.
- Domain boundary and ownership validation.
- Dependency direction and module isolation.
- Cross-domain integration contracts.
- Data ownership and consistency.
- Authorization and privacy boundaries.
- Versioning and evidence provenance.
- Foundational automated testing.
- Architecture decision validation.
- Milestone acceptance and implementation readiness.

1.2 Objectives

The objectives are to:

1. Identify architectural contradictions before implementation.
2. Validate that domain responsibilities and ownership boundaries are explicit.
3. Define enforceable rules for module dependencies.
4. Establish a repeatable architecture validation process.
5. Define foundational tests that protect architectural constraints.
6. Identify risks that require technical experiments or further decisions.
7. Establish measurable acceptance criteria for Milestone 05.

1.3 Scope

This document defines the validation approach and test strategy.

It does not:

- Implement the EngHub application.
- Approve unresolved architecture decisions.
- Finalize the technology stack.
- Select a specific architecture-testing library.
- Define every domain's complete unit-test suite.
- Authorize production infrastructure or deployment.
- Replace product requirements, architecture documentation, or engineering standards.

1.4 Related documentation

Document| Responsibility
"README.md"| Project overview and development roadmap
"docs/product/product-vision.md"| Product direction and long-term objectives
"docs/product/product-requirements.md"| Functional and non-functional requirements
"docs/product/scope.md"| Proposed release boundaries
"docs/architecture/system-architecture.md"| Logical architecture and system boundaries
"docs/architecture/domain-model.md"| Domain ownership, concepts, and invariants
"docs/engineering/technology-stack.md"| Proposed technology selections
"docs/engineering/engineering-standards.md"| Engineering practices and quality expectations
"docs/engineering/repository-structure-and-tooling.md"| Repository organization and development tooling
"docs/decisions/"| Approved and proposed architecture decisions

This document complements these specifications. It does not override them.

---

2. Validation Principles

2.1 Validate before implementation

Architectural assumptions must be examined before application code depends on them.

A design that cannot be explained, tested, or enforced is not ready to become an implementation constraint.

2.2 Evidence-based validation

Every validation result must be supported by observable evidence.

Acceptable evidence includes:

- Document and requirement references.
- Architecture diagrams.
- Domain ownership matrices.
- Dependency rules.
- Automated test results.
- Technical experiments.
- Security and privacy reviews.
- Recorded architecture decisions.

An untested assumption must not be reported as a verified property.

2.3 Independent validation dimensions

Architecture validation must distinguish:

- Consistency: Documents and decisions do not contradict one another.
- Completeness: Required responsibilities and boundaries are defined.
- Enforceability: Important constraints can be checked or protected.
- Testability: Expected behavior and failure conditions can be verified.
- Operational feasibility: The proposed design can be operated within known constraints.

Passing one dimension does not imply that the others have passed.

2.4 Proportional validation

Validation effort must reflect the risk and complexity of the capability.

Security, identity, authorization, competency verification, evidence, and organizational governance require stronger validation than low-risk presentation functionality.

2.5 No premature infrastructure

Architecture validation must not introduce distributed systems, additional databases, microservices, or operational dependencies without demonstrated justification.

The initial target remains a modular monolith.

---

3. Architecture Validation Model

3.1 Validation layers

EngHub architecture validation is organized into six layers.

Layer| Validation responsibility
Product alignment| Requirements, scope, journeys, and product boundaries
System architecture| Layers, system boundaries, integrations, and quality attributes
Domain architecture| Ownership, invariants, aggregates, and domain relationships
Repository architecture| Directory responsibilities and dependency organization
Security and governance| Identity, authorization, privacy, audit, and ownership
Operational architecture| Configuration, observability, reliability, and recovery expectations

Each layer must be reviewed independently and then assessed for consistency with the others.

3.2 Product alignment checks

Verify that:

- Every implemented capability can be traced to an accepted requirement or authorized maintenance task.
- Initial-release capabilities are distinguished from long-term product capabilities.
- Product pillars remain consistent across product and architecture documents.
- Learning completion is not represented as independent competency verification.
- Professional development and commercial workflows retain separate responsibilities.
- Community functionality remains aligned with EngHub's integrated ecosystem direction.
- Deferred capabilities are not treated as initial implementation commitments.

3.3 System architecture checks

Verify that:

- The modular monolith remains the initial application architecture.
- Logical modules have explicit responsibilities.
- Application, domain, infrastructure, and experience concerns are separated.
- Domain rules do not depend on delivery frameworks or infrastructure vendors.
- Cross-domain interactions use defined contracts.
- Derived projections are not treated as authoritative records.
- Search does not bypass resource authorization.
- External systems remain authoritative for the services and records they own.
- Distributed deployment is not introduced without a documented justification.

3.4 Domain architecture checks

Verify that:

- Each authoritative business capability has one owning domain.
- Every domain has a documented responsibility and boundary.
- Domain concepts have consistent meanings.
- Cross-domain references use stable identifiers and public contracts.
- Aggregates protect documented business invariants.
- Domain events represent meaningful state transitions.
- Integration events have explicit consumer-facing contracts.
- Historical records retain the versions of definitions used at the time.

3.5 Repository architecture checks

Verify that:

- Repository directories have explicit responsibilities.
- Application code is separated from documentation and infrastructure.
- Shared packages contain genuinely shared contracts or functionality.
- Domain modules do not bypass their public interfaces.
- Tests are located and organized consistently.
- Configuration and environment-specific values are handled safely.
- Future directories are not created without an established need.

The proposed repository structure remains a target design until approved.

---

4. Domain Boundary Validation

4.1 Ownership matrix

The following ownership assignments must be preserved.

Domain| Authoritative responsibility
Identity and Access| Accounts, authentication identities, sessions, and shared authorization infrastructure
Organizations| Organizational records, membership, and organization roles
Taxonomy and Competencies| Classification, competency definitions, and framework versions
Education and Content| Educational definitions, content governance, ownership, and publication
Learning Delivery| Enrollment, learning access, and learner progress
Assessment and Verification| Assessment execution, evidence evaluation, and competency decisions
Credentials| Credential issuance, lifecycle, and verification
Professional Development| Professional identity, portfolios, mentorship, and career development
Economic Participation| Opportunity publication and authorized economic workflows
Community and Knowledge| Communities, discussions, collaboration, and knowledge contributions
Discovery and Search| Search indexes, discovery projections, and retrieval
Notifications| Notification preferences and delivery
Administration and Governance| Platform policies and administrative workflows
Audit and Reporting| Audit records and authorized reporting
Media and Files| File metadata, storage references, and controlled file access

4.2 Ownership validation rules

A domain must not:

1. Directly mutate another domain's authoritative records.
2. Expose private persistence models as public contracts.
3. Take ownership of another domain's lifecycle rules.
4. Duplicate authoritative data without a defined synchronization strategy.
5. Treat a derived projection as the source of truth.
6. Use an authorization role as proof of professional qualification.

4.3 Cross-domain reference validation

For each cross-domain relationship, identify:

- Owning domain.
- Referenced resource.
- Stable identifier.
- Allowed operations.
- Authorization responsibility.
- Data consistency expectation.
- Event or application contract.
- Failure-handling behavior.

A reference to another domain's resource does not grant permission to read or modify it.

4.4 Domain invariant validation

Each domain must document its critical invariants.

Examples include:

- A revoked session cannot authorize subsequent protected operations.
- Organization membership must reference an existing organization and account.
- Published competency framework versions remain immutable.
- Published educational content versions remain immutable.
- Enrollment and course publication are separate lifecycles.
- Course completion does not independently establish verified competency.
- Evidence must retain provenance and evaluation context.
- Credential revocation must preserve historical issuance information.
- Opportunity visibility must respect publisher and platform governance policies.
- Search results must not disclose inaccessible resources.

The domain owner is responsible for ensuring that each invariant has a corresponding implementation-level validation strategy.

---

5. Dependency and Module Isolation Validation

5.1 Dependency direction

The proposed dependency direction is:

1. Experience components invoke application interfaces.
2. Application services coordinate domain operations.
3. Domain logic owns business rules and invariants.
4. Infrastructure implements required technical interfaces.
5. Infrastructure details must not become domain dependencies.

The exact implementation mechanism depends on the approved technology stack.

5.2 Module isolation rules

The following constraints must be enforced:

- A module may use its own internal implementation.
- A module may consume another module's approved public interface.
- A module must not import another module's private implementation.
- A module must not query another module's private tables.
- Shared packages must not become dumping grounds for domain-specific logic.
- Circular domain dependencies must be rejected.
- Infrastructure adapters must remain replaceable behind appropriate interfaces.

5.3 Dependency validation scenarios

Scenario| Expected result
Module uses its own domain service| Allowed
Module calls another module's public application interface| Allowed
Module imports another module's private repository| Rejected
Module directly modifies another module's records| Rejected
Two modules form a circular dependency| Rejected
Shared contract contains a stable public identifier| Allowed
Shared package contains unrelated business rules| Rejected
Domain logic imports a database vendor implementation| Rejected

5.4 Validation methods

Use a combination of:

- Static dependency analysis.
- Import-boundary tests.
- Architecture fitness functions.
- Code review.
- Module ownership checks.
- Automated repository checks.

The specific tools remain subject to technology and tooling approval.

---

6. Cross-Domain Integration Validation

6.1 Integration contracts

Every cross-domain operation must define:

- Contract owner.
- Operation or event name.
- Request and response structure, where applicable.
- Required authorization context.
- Input validation rules.
- Expected consistency behavior.
- Error and retry behavior.
- Idempotency requirements.
- Versioning policy.

6.2 Integration rules

1. Use synchronous application interfaces when an immediate result is required and the workflow is appropriately bounded.
2. Use asynchronous integration when work can be completed independently.
3. Do not introduce a message broker solely to create an appearance of architectural sophistication.
4. Persist integration events reliably when losing an event would create inconsistent business state.
5. Make retryable operations safe against duplicate effects.
6. Define behavior for unavailable consumers and external providers.
7. Preserve the authority of the domain that owns the affected record.

6.3 Foundational integration scenarios

Scenario| Expected validation
Course publication| Learning Delivery must not grant access to an unpublished course
Enrollment| Enrollment must reference an eligible course version
Assessment submission| Submission must reference the correct assessment definition
Competency verification| A decision must reference authorized evaluation and evidence
Credential issuance| Issuance must reference a valid qualifying decision
Portfolio publication| Visibility must respect ownership and disclosure permissions
Opportunity discovery| Search must respect opportunity visibility and moderation state
Community access| Membership and resource permissions must be enforced
File access| File retrieval must be authorized through the owning application boundary
Notification delivery| Delivery failure must not silently reverse the originating business transaction

These are architecture-level scenarios. Detailed business acceptance criteria remain in the relevant product and domain specifications.

---

7. Security and Privacy Validation

7.1 Identity and authorization

Validate that:

- Authentication and authorization are separate concerns.
- Protected operations perform server-side authorization.
- Authorization considers the resource, operation, principal, and applicable scope.
- Organization membership does not automatically grant unrestricted organizational access.
- Role assignments have explicit scopes.
- Administrative permissions are limited and auditable.
- Revoked sessions and credentials cannot authorize protected operations.

7.2 Object-level authorization

Tests must verify that a user cannot access or modify another user's private resources by changing an identifier.

Test cases must include:

- Unauthenticated access.
- Authenticated but unauthorized access.
- Access by an unrelated organization member.
- Access by a member with insufficient scope.
- Access after membership revocation.
- Access after resource visibility changes.
- Access through a search result or cached projection.

7.3 Privacy and disclosure

Validate that:

- Private information is not exposed through public profiles.
- Assessment records are not exposed through public credential verification.
- Evidence visibility follows explicit ownership and authorization rules.
- Personal data is collected for defined purposes.
- Retention and deletion policies are documented.
- Sensitive administrative actions are auditable.
- Search indexes and notification payloads do not leak restricted information.

7.4 Security test categories

Category| Required test focus
Authentication| Invalid credentials, expired sessions, revoked sessions
Authorization| Role, scope, ownership, and resource-level access
Input validation| Malformed, missing, oversized, and unexpected input
Data exposure| Private fields, restricted records, and error responses
File handling| Unauthorized access, invalid metadata, and upload constraints
Session management| Expiration, revocation, and concurrent session behavior
Audit| Required event creation and protected audit records
Abuse resistance| Repeated requests, enumeration, and rate-limit behavior where applicable

Security testing must not rely solely on user-interface restrictions.

---

8. Versioning, Evidence, and Data Integrity Validation

8.1 Versioned definitions

Verify that published versions of the following remain immutable:

- Educational content.
- Competency frameworks.
- Assessments.
- Evaluation rubrics.
- Governance policies where historical decisions depend on them.

Historical learner and assessment records must reference the exact versions used.

8.2 Evidence integrity

Evidence records must preserve, where applicable:

- Evidence identifier.
- Owner or submitting principal.
- Source and provenance.
- Submission timestamp.
- Artifact reference.
- Content version or integrity metadata.
- Evaluation context.
- Reviewer or evaluator identity.
- Decision history.

A cryptographic hash can detect content changes. It cannot independently establish authorship, authenticity, or competency.

8.3 Credential integrity

Validate that:

- Credential issuance requires an eligible basis.
- Credential identifiers are stable and unique.
- Revocation does not erase historical issuance.
- Expiration is distinguishable from revocation.
- Public verification exposes only approved information.
- External credential standards do not replace EngHub's own authorization and verification rules.

---

9. Foundational Automated Test Strategy

9.1 Testing objectives

Foundational tests must protect the architecture and establish reliable validation practices before feature implementation.

They should detect:

- Invalid dependency direction.
- Broken module boundaries.
- Unauthorized cross-domain access.
- Incorrect state transitions.
- Duplicate side effects.
- Data ownership violations.
- Inconsistent version references.
- Permission leakage.
- Regression in shared infrastructure.

9.2 Test layers

Test layer| Purpose
Static checks| Detect formatting, type, dependency, and structural problems
Unit tests| Validate isolated domain rules and functions
Module integration tests| Validate a module with its persistence and application interfaces
Contract tests| Validate public interfaces and event compatibility
Architecture tests| Enforce module boundaries and dependency rules
Security tests| Validate authentication, authorization, and data protection
End-to-end tests| Validate critical user journeys across application boundaries
Regression tests| Preserve previously verified behavior

The final test frameworks and commands depend on the approved technology stack.

9.3 Minimum foundational test suites

A. Repository integrity

Validate:

- Required configuration files exist.
- Ignore rules exclude local secrets and generated artifacts.
- Documentation links and references are valid.
- Repository structure follows approved ownership rules.
- No accidental credentials or sensitive configuration are committed.

B. Module boundaries

Validate:

- Module imports follow approved dependency direction.
- Private module interfaces are not imported externally.
- Circular dependencies are absent.
- Shared contracts remain independent of private implementation details.

C. Domain invariants

Validate representative invariants from Identity, Organizations, Taxonomy, Education, Learning, Assessment, Credentials, and other critical domains.

Tests must include valid transitions, invalid transitions, missing values, duplicate operations, and unexpected states.

D. Authorization foundations

Validate:

- Anonymous and authenticated access.
- Resource ownership.
- Organization-scoped permissions.
- Role and permission boundaries.
- Revocation and deactivation.
- Object-level access.
- Restricted data disclosure.

E. Integration foundations

Validate:

- Contract input and output.
- Invalid and missing payload fields.
- Duplicate event delivery.
- Retry behavior.
- Consumer failure.
- Version compatibility.
- Idempotent operations.

F. Data integrity

Validate:

- Unique identifiers and required relationships.
- Foreign-key and ownership constraints.
- Version references.
- Transaction rollback.
- Concurrent state changes.
- Historical record preservation.

G. Operational foundations

Validate:

- Required configuration is checked at startup.
- Missing required configuration produces a clear failure.
- Secrets are not exposed in logs.
- Health checks distinguish application availability from dependency availability.
- Structured logs contain useful correlation information without exposing sensitive data.

9.4 Test data strategy

Test data must be deterministic and isolated.

Use:

- Explicit fixtures or factories.
- Unique identifiers where practical.
- Controlled clocks for time-sensitive behavior.
- Isolated database state.
- Clearly defined user and organization roles.
- Representative valid and invalid domain records.

Avoid tests that depend on production data, external services, or execution order.

9.5 Negative and regression testing

Tests must extend beyond successful operations.

At minimum, consider:

- Missing required fields.
- Null and empty values.
- Invalid identifiers.
- Duplicate submissions.
- Duplicate event delivery.
- Invalid state transitions.
- Unauthorized resource access.
- Expired or revoked sessions.
- Stale versions.
- Concurrent updates.
- External service timeouts.
- Partial integration failures.
- Unexpected enum or status values.

Every confirmed defect that can recur should receive a regression test at the appropriate layer.

---

10. Technical Experiments and Unresolved Risks

10.1 Purpose

Some architectural properties cannot be established through documentation review alone.

Where a significant assumption remains uncertain, use a small, isolated technical experiment.

An experiment must define:

- The assumption being tested.
- The question to answer.
- The minimum prototype or measurement.
- Expected evidence.
- Success and failure criteria.
- Findings and consequences.
- Whether an architecture decision must change.

10.2 Candidate experiments

ID| Experiment| Question
EXP-001| Module boundary prototype| Can the proposed modular monolith enforce private module boundaries?
EXP-002| Authorization prototype| Can resource- and organization-scoped authorization be enforced consistently?
EXP-003| Event reliability prototype| Can integration events be persisted and delivered without losing committed state?
EXP-004| Search authorization prototype| Can discovery projections respect source-resource permissions?
EXP-005| Evidence versioning prototype| Can historical evaluation records retain immutable evidence and definition references?
EXP-006| File access prototype| Can object storage be integrated without exposing uncontrolled file access?

Experiments must not become production features by default.

10.3 Risk register

Risk| Impact| Mitigation
Unclear domain ownership| Cross-domain coupling and inconsistent data| Approve ownership and public contracts
Unenforceable module boundaries| Architecture erosion| Add automated dependency checks
Incomplete authorization model| Unauthorized data access| Define policies and object-level tests
Unreliable integration events| Lost or duplicated business effects| Define transactional delivery and idempotency
Incomplete versioning| Invalid historical interpretation| Preserve immutable published definitions
Unclear communication architecture| Rework in community and collaboration| Resolve the communication decision before implementation
Unmeasured workload assumptions| Inappropriate infrastructure choices| Define workload and performance validation criteria
Premature tooling selection| Unnecessary complexity| Approve tools against requirements and operational capacity

---

11. Validation Workflow

11.1 Review sequence

Milestone 05 should follow this sequence:

1. Review the current product requirements and proposed release scope.
2. Review system architecture and domain model consistency.
3. Validate domain ownership and cross-domain relationships.
4. Review the proposed repository structure and engineering standards.
5. Identify unresolved architectural decisions.
6. Define architecture fitness functions and foundational test cases.
7. Run approved static and documentation checks.
8. Execute technical experiments where necessary.
9. Record findings, risks, and required corrections.
10. Conduct a senior engineering review.
11. Record the milestone outcome.

11.2 Finding classification

Severity| Definition| Required response
Critical| Security, data ownership, or fundamental architectural failure| Must resolve before implementation
High| Major boundary, consistency, or correctness issue| Must resolve or receive explicit risk acceptance
Medium| Significant maintainability or operational concern| Resolve or document an approved mitigation
Low| Limited improvement or non-blocking inconsistency| Record and prioritize

11.3 Validation evidence

Maintain a validation record containing:

- Validation identifier.
- Architecture area.
- Requirement or document reference.
- Validation method.
- Expected result.
- Actual result.
- Evidence location.
- Finding severity.
- Remediation owner.
- Final disposition.

11.4 Change management

When validation identifies a contradiction:

1. Identify the affected documents and decisions.
2. Determine the authoritative source.
3. Propose the smallest consistent correction.
4. Review downstream impacts.
5. Obtain required approval.
6. Update affected documentation.
7. Re-run relevant validation checks.

Do not silently change approved requirements or architecture to make tests pass.

---

12. Milestone 05 Acceptance Criteria

Milestone 05 is complete only when the following conditions are satisfied.

12.1 Architecture validation

- [ ] Product, system, domain, and repository documentation have been reviewed together.
- [ ] Critical architectural contradictions have been resolved.
- [ ] Domain ownership responsibilities are explicit.
- [ ] Cross-domain references and integration boundaries are documented.
- [ ] Dependency direction and module isolation rules are defined.
- [ ] Security and privacy boundaries have been reviewed.
- [ ] Versioning and evidence integrity requirements are documented.
- [ ] Unresolved decisions have named owners and recorded consequences.

12.2 Foundational testing

- [ ] Foundational test categories and responsibilities are defined.
- [ ] Architecture boundary tests have an implementation approach.
- [ ] Critical authorization scenarios are specified.
- [ ] Data integrity and versioning scenarios are specified.
- [ ] Integration failure and duplicate-delivery scenarios are specified.
- [ ] Negative and regression testing expectations are documented.
- [ ] Test data isolation and determinism requirements are established.

12.3 Engineering readiness

- [ ] Required tooling decisions are approved or explicitly deferred.
- [ ] Validation commands and quality gates are documented.
- [ ] Technical experiments have documented outcomes or approved deferrals.
- [ ] Critical and high-severity findings are resolved or explicitly accepted.
- [ ] A senior engineering review has been completed.
- [ ] Milestone outcome and implementation readiness are recorded.

12.4 Exit decision

The milestone must receive one of these outcomes:

Outcome| Meaning
Accepted| Validation requirements are satisfied; the next milestone may proceed
Accepted with conditions| Non-critical conditions have owners and deadlines
Rework required| Material findings prevent progression
Blocked| A critical unresolved decision or risk prevents progression

Acceptance of this document alone does not authorize application implementation.

---

13. Open Decisions

The following decisions must be resolved or explicitly deferred before the affected implementation work begins.

ID| Decision| Required outcome
VAL-001| Architecture fitness tooling| Select an enforceable approach for module boundaries
VAL-002| Test framework baseline| Confirm frameworks after technology stack approval
VAL-003| Integration event mechanism| Define initial reliable event-delivery approach
VAL-004| Authorization policy implementation| Define policy ownership and enforcement strategy
VAL-005| Test database strategy| Define isolated and reproducible database testing
VAL-006| CI quality gates| Define mandatory automated checks
VAL-007| Technical experiment ownership| Assign owners and acceptance criteria
VAL-008| Communication architecture| Resolve or formally defer the outstanding communication model
VAL-009| Workload validation| Define expected workloads and measurable performance targets
VAL-010| Architecture review authority| Confirm who can approve architectural exceptions and risk acceptance

A deferred decision must not be interpreted as approval of a particular implementation.

---

14. Governance and Maintenance

This document must be reviewed when:

- The system architecture changes materially.
- Domain ownership changes.
- A new integration mechanism is introduced.
- Security or privacy requirements change.
- Foundational testing standards change.
- The technology stack is approved or materially revised.
- A recurring defect reveals a missing architectural constraint.

All exceptions must identify the affected rule, reason, risk, mitigation, approving authority, and review date.

---

15. Final Principle

EngHub must not move into application implementation merely because its architecture has been documented.

The architecture must be sufficiently consistent to guide implementation, sufficiently explicit to establish ownership, and sufficiently testable to prevent structural and behavioral regression.

Validate the boundaries. Test the invariants. Preserve the evidence. Implement only what has been approved.
