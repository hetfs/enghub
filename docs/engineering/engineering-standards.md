EngHub Engineering Standards

Document version: 1.0.0
Document status: Draft for review
Approval status: Pending
Document owner: EngHub Engineering Team
Document type: Engineering standards
Repository: "hetfs/enghub"
Target path: "docs/engineering/engineering-standards.md"
Last updated: 2026-12-26

---

1. Introduction

1.1 Purpose

This document defines the engineering standards and development practices that govern how EngHub is designed, implemented, tested, reviewed, documented, secured, and maintained.

It establishes a consistent engineering approach across the project while allowing individual domains to apply practices appropriate to their responsibilities.

The standards cover:

- Code quality and maintainability.
- Application and domain architecture.
- Module boundaries and dependency management.
- Naming and implementation conventions.
- API and data-access practices.
- Security and privacy.
- Testing and quality assurance.
- Version control and code review.
- Documentation and technical decision records.
- Continuous integration and delivery.
- Dependency and release management.
- Operational readiness.

1.2 Scope

These standards apply to:

- Application code.
- Domain and application services.
- APIs and integrations.
- Database models and migrations.
- Frontend components and application interfaces.
- Automated tests.
- Development and deployment tooling.
- Infrastructure configuration.
- Technical documentation.
- Build and release workflows.

They apply to contributors, maintainers, reviewers, and anyone authorized to modify EngHub project resources.

1.3 Authority and approval

This document establishes proposed engineering conventions.

It does not independently approve:

- Unaccepted product requirements.
- Unapproved release scope.
- Proposed technology selections.
- Unresolved architecture decisions.
- Infrastructure expenditure.
- Production deployment.

Standards become mandatory project policy after explicit approval.

1.4 Relationship to other documents

Document| Responsibility
"docs/product/product-vision.md"| Defines the product direction and long-term objectives.
"docs/product/product-requirements.md"| Defines functional and non-functional requirements.
"docs/product/scope.md"| Defines release boundaries and scope decisions.
"docs/architecture/system-architecture.md"| Defines system architecture and module boundaries.
"docs/architecture/domain-model.md"| Defines domain concepts, ownership, and invariants.
"docs/engineering/technology-stack.md"| Defines proposed technology selections and technical direction.
"docs/engineering/engineering-standards.md"| Defines engineering practices and quality expectations.
"docs/decisions/"| Records significant architecture and technology decisions.

When documents conflict, approved product and architecture decisions take precedence over implementation convenience. Conflicts must be recorded and resolved rather than silently interpreted.

---

2. Engineering Principles

All engineering work should follow these principles.

2.1 Documentation first

Requirements, architectural boundaries, significant technical decisions, and expected behavior must be understood before implementation begins.

2.2 Progressive development

Implement in controlled increments. Each increment must have a defined objective, acceptance criteria, tests, and review outcome.

2.3 Evidence over assumptions

Technical decisions must be supported by requirements, measurements, experiments, compatibility evidence, or documented reasoning.

2.4 Explicit ownership

Every domain, module, authoritative record, configuration resource, and operational responsibility must have a clear owner.

2.5 Test beyond the happy path

Tests must cover missing values, invalid inputs, duplicates, authorization failures, unexpected states, concurrency, integration failures, and regression scenarios where applicable.

2.6 Secure by design

Security and privacy requirements must influence architecture, implementation, testing, and operational procedures from the beginning.

2.7 Simplicity before complexity

Prefer the simplest implementation that satisfies the requirements without weakening correctness, security, maintainability, or extensibility.

2.8 Maintainability over cleverness

Code must be understandable, testable, and straightforward to change. Unnecessary abstraction, hidden behavior, and excessive indirection should be avoided.

2.9 Interoperability

Use established standards and documented interfaces where they provide meaningful compatibility or integration benefits.

2.10 Production readiness

Reliability, observability, data recovery, security, accessibility, and operational support are engineering concerns, not post-release enhancements.

---

3. Requirements and Implementation Control

3.1 Requirement traceability

Implementation work must be traceable to an accepted requirement, approved technical decision, defect, or explicitly authorized maintenance task.

Where applicable, record:

- Requirement identifier.
- Related domain or module.
- Acceptance criteria.
- Implementation reference.
- Test coverage.
- Review outcome.

3.2 Scope control

A requirement appearing in a draft document does not authorize implementation.

Before implementation begins, verify:

1. The requirement has an accepted status.
2. The capability is included in an approved release scope.
3. Dependencies are understood.
4. Relevant architecture decisions are approved.
5. Acceptance criteria are testable.

3.3 Change control

Changes to accepted requirements, architecture, or release scope must follow the project's review and approval process.

Implementation convenience is not sufficient justification for silently changing an approved requirement.

3.4 Definition of ready

A work item is ready for implementation when it has:

- A clear objective.
- Defined expected behavior.
- Acceptance criteria.
- Identified domain ownership.
- Relevant dependencies.
- Security and privacy considerations.
- A testing approach.
- Required architecture decisions.

Not every maintenance task requires a formal specification. The level of documentation must remain proportionate to risk and complexity.

---

4. Architecture and Domain Standards

4.1 Modular monolith

The initial application architecture follows a modular monolith model.

Each module must have:

- A defined responsibility.
- Explicit domain ownership.
- A controlled public interface.
- Private implementation details.
- Defined data ownership.
- Tests protecting its business invariants.

Modules must not become arbitrary collections of unrelated functionality.

4.2 Dependency direction

Dependencies must be intentional and controlled.

The following rules apply:

1. A module must not depend on another module's private implementation.
2. Cross-module operations must use approved public interfaces.
3. Cross-module data access must not bypass ownership boundaries.
4. Shared infrastructure must not become a location for unrelated business rules.
5. Circular module dependencies must be avoided.
6. Dependency direction must remain consistent with documented architecture.

4.3 Domain logic

Business rules must reside in the domain or application layer responsible for the capability.

Controllers, views, serializers, frontend components, and persistence models must not become the sole owners of critical business rules.

Domain logic should remain independently testable where practical.

4.4 Aggregate and transaction boundaries

Transactions must protect the invariants owned by the relevant module.

A module should avoid using large cross-domain transactions to coordinate unrelated business workflows.

Where a workflow spans multiple modules:

- Define the workflow owner.
- Identify required state transitions.
- Define failure and retry behavior.
- Preserve auditability.
- Use an appropriate coordination mechanism.
- Avoid assuming that distributed operations are atomic.

4.5 Domain and integration events

Events must represent meaningful business facts or explicit integration instructions.

Event contracts should define:

- Unique event identity.
- Event type and version.
- Occurrence timestamp.
- Owning domain.
- Relevant aggregate or resource identifier.
- Required payload.
- Correlation information where applicable.

Consumers must tolerate duplicate delivery and handle retries safely.

Events must not expose unnecessary personal or confidential information.

4.6 Shared capabilities

Shared infrastructure may include identity, authorization, audit, notifications, discovery, media, and integration facilities.

A shared capability must have a defined responsibility and interface. It must not become an unrestricted dependency that allows modules to bypass their own boundaries.

---

5. Code Quality and Implementation Standards

5.1 General requirements

All production code must be:

- Readable.
- Consistent.
- Testable.
- Secure.
- Maintainable.
- Explicit in its behavior.
- Free from unnecessary duplication.
- Appropriate to the complexity of the requirement.

5.2 Naming conventions

Names must communicate intent and responsibility.

Use:

- Descriptive names for variables and functions.
- Domain terminology established in the domain model.
- Consistent naming within each language and framework.
- Explicit names for state transitions and authorization operations.

Avoid:

- Unexplained abbreviations.
- Ambiguous generic names.
- Misleading names.
- Inconsistent terminology for the same domain concept.

Language-specific naming rules will be defined after the technology stack is approved.

5.3 Functions and methods

Functions and methods should:

- Have a clear responsibility.
- Accept explicit inputs.
- Return predictable outputs.
- Minimize hidden side effects.
- Handle expected failures deliberately.
- Avoid excessive parameter lists.
- Avoid unnecessary nesting and branching.

Large operations should be decomposed when doing so improves comprehension, testing, or reuse.

5.4 Error handling

Errors must be handled deliberately.

Requirements:

1. Do not silently ignore failures.
2. Do not expose internal implementation details to end users.
3. Preserve useful diagnostic context for authorized operators.
4. Use consistent error structures at API boundaries.
5. Distinguish validation, authorization, conflict, dependency, and internal errors.
6. Avoid catching broad exceptions without a clear recovery or translation strategy.
7. Never include secrets or unnecessary personal information in error messages.

5.5 Validation

Validate untrusted input at system boundaries.

Validation must cover:

- Required fields.
- Data types and formats.
- Length and size limits.
- Allowed values.
- Resource ownership.
- Authorization context.
- State-transition constraints.
- Duplicate and conflicting operations.
- File content and metadata where applicable.

Frontend validation improves usability but does not replace backend validation.

5.6 Comments

Comments should explain reasoning, constraints, non-obvious behavior, and important trade-offs.

Do not use comments to repeat what readable code already expresses.

Outdated comments must be corrected or removed.

5.7 Technical debt

Intentional technical debt must be visible.

Record significant debt with:

- Description.
- Reason for acceptance.
- Impact.
- Risk.
- Remediation condition or target.
- Responsible owner where appropriate.

Temporary workarounds must not silently become permanent architecture.

---

6. Frontend Engineering Standards

The final frontend framework and tooling remain subject to approval in the technology stack document.

Regardless of framework selection, frontend implementations must follow these standards.

6.1 Component design

Components should have clear responsibilities and predictable interfaces.

Prefer:

- Reusable components with defined contracts.
- Composition over unnecessary inheritance.
- Separation of presentation and business behavior.
- Explicit loading, empty, error, and success states.
- Consistent design-system usage.

Avoid:

- Duplicated complex UI logic.
- Components with unrelated responsibilities.
- Hidden global state dependencies.
- Excessive component nesting without a clear purpose.

6.2 State management

State must have an identifiable owner and lifecycle.

Distinguish between:

- Local interface state.
- Shared application state.
- Server-owned state.
- Form state.
- Temporary interaction state.

Do not duplicate authoritative server state unnecessarily.

6.3 Accessibility

Interfaces must be designed for accessible interaction.

The implementation should address:

- Semantic structure.
- Keyboard navigation.
- Visible focus.
- Appropriate labels.
- Accessible validation messages.
- Sufficient contrast.
- Screen-reader compatibility.
- Responsive layouts.
- Reduced-motion preferences where applicable.

The final accessibility conformance target must be established in the approved product requirements.

6.4 Frontend security

Frontend code must not be trusted to enforce authorization.

Sensitive operations must be authorized by the backend.

Avoid exposing:

- Secrets.
- Private configuration.
- Internal authorization assumptions.
- Sensitive personal information.
- Unnecessary API response fields.

Untrusted content must be rendered safely.

---

7. Backend Engineering Standards

7.1 Layer responsibilities

The backend should maintain clear separation between:

Layer| Responsibility
API or presentation| Request handling, serialization, and response formatting.
Application| Use-case orchestration and transaction coordination.
Domain| Business rules, invariants, and domain behavior.
Infrastructure| Persistence, external integrations, messaging, and technical adapters.

The final implementation structure may vary, but responsibilities must remain explicit.

7.2 API handlers

API handlers should remain focused on:

- Authentication context.
- Input validation.
- Authorization checks or delegation to trusted services.
- Application service invocation.
- Response formatting.

Complex business workflows must not be embedded directly in request handlers.

7.3 Authorization

Every protected operation must enforce authorization on the server.

Authorization decisions must account for relevant context, including:

- Actor identity.
- Resource ownership.
- Organization membership.
- Role and permission.
- Resource visibility.
- Delegated authority.
- Current resource state.
- Assessor qualification and scope where relevant.

Default access must be deny unless explicitly granted.

7.4 Idempotency

Operations that may be retried, repeated, or delivered more than once must define their duplicate-handling behavior.

Where appropriate, use idempotency keys, uniqueness constraints, or explicit operation identifiers.

Do not assume that a client will submit a request only once.

7.5 External integrations

External systems must be accessed through controlled adapters or integration boundaries.

Integrations must define:

- Authentication.
- Timeouts.
- Retry policies.
- Error translation.
- Rate-limit handling.
- Data validation.
- Logging and monitoring.
- Failure and recovery behavior.

An external provider must not become the implicit owner of EngHub domain records.

---

8. Database and Data Management Standards

8.1 Data ownership

Every authoritative business record must have one owning domain.

Other modules may consume public identifiers and maintain derived projections, but they must not directly mutate another domain's authoritative data.

8.2 Data integrity

Use appropriate database constraints to protect important invariants.

These may include:

- Primary keys.
- Foreign keys.
- Unique constraints.
- Check constraints.
- Not-null constraints.
- Appropriate indexes.

Application validation and database integrity controls should complement each other.

8.3 Schema changes

Database changes must be version-controlled and reproducible.

Migrations must:

- Be reviewed.
- Preserve data integrity.
- Avoid unnecessary destructive changes.
- Be tested against representative data.
- Define safe deployment ordering where necessary.
- Include recovery or remediation considerations.

Destructive migrations require explicit review and a documented data-impact assessment.

8.4 Query performance

Developers must consider:

- Query count.
- Index usage.
- Pagination.
- Join behavior.
- Large result sets.
- N+1 query risks.
- Transaction duration.
- Lock contention.

Performance changes should be supported by measurements or query analysis.

8.5 Data lifecycle

Data must have defined retention, access, correction, export, and deletion behavior where required.

Personal information must be collected and retained only for legitimate, documented purposes.

8.6 Audit records

Security-sensitive, administrative, governance, and competency-verification operations must be auditable.

Audit records should identify the actor, action, target, timestamp, outcome, and relevant context without unnecessarily duplicating sensitive information.

---

9. API and Interoperability Standards

9.1 API contracts

APIs must have explicit contracts.

Contracts should define:

- Endpoints and methods.
- Request and response schemas.
- Validation behavior.
- Authentication and authorization.
- Error responses.
- Pagination and filtering.
- Resource identifiers.
- Versioning and deprecation.

9.2 Consistency

Related APIs should use consistent naming, response structures, status codes, and error semantics.

9.3 Compatibility

Breaking API changes require a documented migration and deprecation strategy.

Clients must not depend on undocumented internal behavior.

9.4 External standards

Potential interoperability standards include:

- OpenID Connect and OAuth 2.0.
- OpenAPI.
- Open Badges 3.0.
- W3C Verifiable Credentials Data Model 2.0.
- Learning Tools Interoperability standards where justified.

Adoption of any standard must be based on a specific requirement and approved technical decision.

---

10. Security and Privacy Standards

10.1 Security baseline

Security controls must address:

- Authentication.
- Authorization.
- Session management.
- Input validation.
- Output encoding.
- CSRF protection where applicable.
- Secure transport.
- Secret management.
- File upload validation.
- Rate limiting.
- Audit logging.
- Dependency vulnerabilities.
- Backup protection.

10.2 Least privilege

Users, services, and automated workflows must receive only the permissions necessary to perform their responsibilities.

Administrative privileges must be limited and auditable.

10.3 Secrets

Secrets must not be committed to source control, embedded in application bundles, or written to ordinary logs.

Use an approved secret-management mechanism appropriate to the deployment environment.

10.4 Personal data

Personal data must be handled according to purpose limitation, data minimization, access control, retention, and deletion requirements.

Development and testing environments must not use production personal data unless an approved process explicitly permits it and suitable protections are applied.

10.5 Security testing

Security testing should include:

- Authentication and authorization tests.
- Cross-organization access attempts.
- Privilege escalation scenarios.
- Input and output handling.
- File upload abuse.
- Session and token behavior.
- Dependency vulnerability checks.
- Sensitive-data exposure checks.

10.6 Vulnerability management

Security findings must be assessed by severity, exploitability, exposure, and impact.

Critical vulnerabilities must be escalated immediately through the project's security response process.

The final response-time targets remain to be established.

---

11. Testing and Quality Assurance

11.1 Testing philosophy

Testing must establish that the system behaves correctly under expected, invalid, unexpected, and failure conditions.

Tests must verify behavior rather than merely implementation details.

11.2 Required testing categories

Test category| Purpose
Unit| Validate isolated functions and domain behavior.
Domain invariant| Protect business rules and state transitions.
Application service| Validate use-case orchestration.
API| Validate request, response, and authorization behavior.
Integration| Validate interactions with databases and external dependencies.
Contract| Validate compatibility between producers and consumers.
End-to-end| Validate important user journeys.
Security| Validate protection against unauthorized or unsafe behavior.
Performance| Evaluate behavior under defined workloads.
Migration| Validate schema changes and data preservation.
Regression| Prevent previously corrected defects from returning.

11.3 Required test scenarios

Tests should cover, where relevant:

- Valid inputs.
- Missing required values.
- Null and empty values.
- Invalid formats and types.
- Boundary values.
- Duplicate requests.
- Conflicting operations.
- Unauthorized access.
- Cross-organization access.
- Invalid state transitions.
- Expired or revoked records.
- Concurrent updates.
- External service failures.
- Retry and timeout behavior.
- Partial failures.
- Data integrity.
- Regression cases.

11.4 Test quality

Tests must be:

- Deterministic.
- Isolated where practical.
- Readable.
- Maintainable.
- Repeatable.
- Independent of execution order unless explicitly testing ordering.

Avoid tests that depend on uncontrolled external services or production data.

11.5 Test data

Test data must be intentional and reproducible.

Use factories, fixtures, or equivalent mechanisms where appropriate.

Tests must not depend on personal data or hidden state from a developer's environment.

11.6 Coverage

Coverage metrics may help identify untested areas, but they do not prove correctness.

Critical domain invariants, authorization boundaries, and high-risk workflows require explicit tests regardless of aggregate coverage.

11.7 Test failure policy

A failing required test blocks acceptance unless an approved exception exists.

Flaky tests must be investigated and corrected rather than routinely ignored or retried until they pass.

---

12. Code Review Standards

12.1 Review requirement

All changes to protected branches must pass the project's approved review process.

12.2 Review objectives

Reviewers must evaluate:

- Requirement alignment.
- Scope compliance.
- Architectural consistency.
- Domain ownership.
- Security and privacy.
- Correctness.
- Error handling.
- Test quality.
- Performance implications.
- Maintainability.
- Documentation completeness.
- Migration and operational impact.

12.3 Review expectations

A review should identify specific issues and explain their impact.

Feedback should distinguish:

- Blocking defects.
- Security risks.
- Architectural violations.
- Missing tests.
- Maintainability concerns.
- Optional improvements.

12.4 Author responsibilities

Authors must:

- Explain the purpose of the change.
- Reference relevant requirements or issues.
- Include appropriate tests.
- Update affected documentation.
- Respond to review feedback.
- Resolve or explicitly document outstanding concerns.

12.5 Merge restrictions

Changes must not be merged when they:

- Break required quality checks.
- Introduce unresolved critical security defects.
- Violate approved architecture boundaries.
- Implement unapproved scope.
- Introduce unreviewed destructive data changes.
- Lack required tests or acceptance evidence.

---

13. Version Control and Branch Management

13.1 Git usage

Git is the source-control system proposed for the project.

All application code, tests, configuration, migrations, and maintained documentation must be version-controlled.

Secrets, generated credentials, temporary files, local caches, and unnecessary build artifacts must be excluded.

13.2 Commit quality

Commits should:

- Represent coherent changes.
- Have descriptive messages.
- Avoid unrelated modifications.
- Be reviewable.
- Preserve a useful project history.

The final commit-message convention remains subject to repository tooling approval.

13.3 Branch protection

The default branch should be protected against unreviewed changes.

Required status checks, review requirements, and merge restrictions must be configured before implementation work begins.

13.4 Pull requests

Pull requests should include:

- Summary of the change.
- Motivation and requirement reference.
- Important implementation decisions.
- Test evidence.
- Security and data-impact notes where relevant.
- Documentation updates.
- Known limitations.

13.5 Generated files

Generated artifacts should be committed only when they are intentionally part of the project's distribution or reproducibility model.

Generated output must not become an alternative source of truth for maintained source files.

---

14. Documentation Standards

14.1 Documentation as a deliverable

Documentation is part of implementation.

Changes affecting behavior, architecture, APIs, configuration, deployment, security, or operations must update relevant documentation.

14.2 Documentation structure

Documentation should have:

- A clear purpose.
- A defined audience.
- Descriptive headings.
- Consistent terminology.
- Valid links.
- Accurate examples.
- Explicit status where decisions are pending.

14.3 Markdown conventions

Markdown documents should:

- Use semantic heading hierarchy.
- Use fenced code blocks with language identifiers.
- Use descriptive link text.
- Use tables for genuinely tabular information.
- Avoid unnecessary HTML.
- Maintain consistent list and spacing conventions.
- Avoid unexplained abbreviations.

14.4 Documentation validation

The documentation toolchain is proposed to include:

- Vale for prose and style validation.
- markdownlint-cli2 for Markdown linting.
- Docusaurus build validation where applicable.
- Link validation where supported.

The exact configuration and rules must be established in repository tooling.

14.5 Architecture Decision Records

Significant technical decisions must be documented as Architecture Decision Records.

An ADR should include:

1. Title and identifier.
2. Status.
3. Context.
4. Decision drivers.
5. Options considered.
6. Decision.
7. Rationale.
8. Consequences.
9. Related documents and decisions.

Superseded decisions must remain traceable.

---

15. Dependency and Technology Management

15.1 Dependency selection

A dependency should be introduced only when it provides a justified capability.

Evaluate:

- Functional suitability.
- Maintenance activity.
- Security history.
- License.
- Compatibility.
- Operational impact.
- Upgrade path.
- Vendor or ecosystem dependency.

15.2 Version management

Supported runtime and dependency versions must be explicitly defined after technology approval.

Dependency versions must be reproducible through appropriate lockfiles or equivalent mechanisms.

15.3 Updates

Updates must be controlled and tested.

Security updates should be prioritized according to risk.

Major upgrades require compatibility assessment and appropriate regression testing.

15.4 Dependency removal

Unused, abandoned, duplicated, or unnecessary dependencies should be removed.

The project must avoid accumulating dependencies without clear ownership or purpose.

---

16. Continuous Integration and Delivery

16.1 CI principles

Automated validation must provide consistent evidence that changes meet project standards.

The final CI platform remains subject to approval in the technology stack document.

16.2 Proposed quality gates

The following checks are proposed for the repository pipeline.

Gate| Expected outcome
Formatting| Source files follow approved formatting rules.
Linting| No unapproved lint violations.
Static analysis| No unresolved blocking findings.
Type checking| No unapproved type errors.
Unit tests| Required unit tests pass.
Integration tests| Required integration tests pass.
Security checks| No unresolved blocking security findings.
Dependency checks| Dependencies meet approved security policies.
Documentation linting| Documentation passes configured validation.
Build verification| Required application builds complete successfully.
Migration validation| Database migrations pass applicable checks.

16.3 Pipeline behavior

Pipelines must:

- Produce understandable failure reports.
- Avoid exposing secrets.
- Use controlled permissions.
- Fail when required checks fail.
- Avoid relying on undeclared local state.
- Preserve useful test and build evidence.

16.4 Deployment controls

Production deployment must require explicit authorization and a defined release process.

Deployment procedures must account for:

- Configuration.
- Secrets.
- Database migrations.
- Health checks.
- Rollback or recovery.
- Monitoring.
- Release traceability.

---

17. Observability and Operational Standards

17.1 Observability

The application should provide structured logs, metrics, traces where appropriate, and health information.

The selected monitoring platform remains open.

17.2 Logging

Logs must:

- Be structured where practical.
- Include useful contextual identifiers.
- Avoid secrets and unnecessary personal information.
- Distinguish operational and security events.
- Support troubleshooting and incident investigation.

17.3 Metrics

Metrics should cover relevant technical and product behavior, including:

- Request latency.
- Error rates.
- Resource utilization.
- Database health.
- Background task processing.
- Queue or integration failures.
- Availability.
- Critical business workflow outcomes.

17.4 Health checks

Health checks must distinguish application availability from dependency readiness where appropriate.

A health check must not expose sensitive infrastructure details.

17.5 Incident readiness

Operational procedures must define:

- Incident classification.
- Escalation ownership.
- Communication expectations.
- Investigation practices.
- Recovery procedures.
- Post-incident review.

Specific service-level objectives and response targets require approval.

---

18. Performance and Reliability

18.1 Performance engineering

Performance requirements must be measurable and workload-based.

Optimization should prioritize:

1. Correctness.
2. Efficient data access.
3. Appropriate indexing.
4. Controlled resource use.
5. Caching where justified.
6. Background processing where appropriate.
7. Horizontal scaling when measurements support it.

18.2 Reliability

Critical workflows must define expected behavior during:

- Database unavailability.
- External provider failure.
- Network interruptions.
- Duplicate requests.
- Background task failures.
- Partial completion.
- Recovery and retry.

18.3 Resilience

Retries must be bounded and use appropriate backoff.

Operations must avoid uncontrolled retry loops.

Non-idempotent operations must not be retried without suitable duplicate protection.

18.4 Backup and recovery

Production data must have an approved backup and recovery strategy.

Recovery procedures must be tested.

Recovery point and recovery time objectives remain open until the operational requirements and deployment model are approved.

---

19. Accessibility, Localization, and Multidisciplinary Support

19.1 Accessibility

Accessibility must be considered in design, implementation, content authoring, and testing.

The final conformance target and validation approach must be approved.

19.2 Localization

User-facing text should be designed for localization.

Avoid embedding assumptions about a single language, date format, number format, currency, or timezone.

19.3 Multidisciplinary support

The platform must not assume that every discipline uses identical terminology, assessment methods, safety rules, or evidence requirements.

Shared infrastructure should support discipline-specific models and constraints without introducing unnecessary discipline-specific exceptions into unrelated domains.

19.4 Technical and professional boundaries

The platform must distinguish educational achievement, assessed competence, verified competency, and external professional authorization.

Software workflows must not imply professional licensure or regulatory approval where none exists.

---

20. Release and Change Management

20.1 Release readiness

A release must satisfy its approved scope and acceptance criteria.

Readiness assessment should include:

- Functional validation.
- Regression testing.
- Security review.
- Data migration validation.
- Performance assessment.
- Accessibility review.
- Documentation.
- Monitoring.
- Backup and recovery readiness.
- Operational ownership.

20.2 Release traceability

Each release should identify:

- Version.
- Included changes.
- Related requirements.
- Relevant pull requests or commits.
- Database migrations.
- Known limitations.
- Deployment notes.
- Rollback or recovery considerations.

20.3 Breaking changes

Breaking changes to APIs, data contracts, integrations, or operational procedures require impact assessment and a migration strategy.

20.4 Rollback

Changes that can affect production data must have a recovery strategy.

A code rollback alone must not be assumed to reverse a database migration or external side effect.

---

21. Engineering Exceptions

21.1 Exception policy

Exceptions may be necessary when a standard conflicts with a legitimate technical, operational, or product constraint.

Exceptions must be explicit, justified, and time-bounded where possible.

21.2 Exception record

An exception request should contain:

- Standard being waived.
- Reason for the exception.
- Scope of impact.
- Security and reliability implications.
- Compensating controls.
- Responsible owner.
- Approval.
- Review or expiry date.

21.3 Prohibited exceptions

An exception must not be used to bypass:

- Applicable legal obligations.
- Critical security protections.
- Data ownership requirements.
- Mandatory authorization checks.
- Required approval of product scope.

Any conflict involving these controls requires escalation and formal resolution.

---

22. Engineering Quality Gates

A change is considered ready for acceptance only when the applicable conditions below are satisfied.

22.1 Implementation gate

- [ ] The change addresses an authorized work item.
- [ ] Domain ownership is respected.
- [ ] Architecture boundaries are preserved.
- [ ] Validation and error handling are implemented.
- [ ] Security and privacy implications are addressed.
- [ ] Relevant documentation is updated.

22.2 Testing gate

- [ ] Relevant unit tests pass.
- [ ] Domain invariants are tested.
- [ ] Integration behavior is tested where applicable.
- [ ] Authorization scenarios are covered.
- [ ] Invalid and unexpected inputs are tested.
- [ ] Regression tests are included for corrected defects.
- [ ] No required test is knowingly skipped without an approved exception.

22.3 Review gate

- [ ] Changes have been reviewed.
- [ ] Blocking findings are resolved.
- [ ] Important review feedback is addressed.
- [ ] Destructive or high-risk changes receive additional review.
- [ ] Required approvals are present.

22.4 Delivery gate

- [ ] Required CI checks pass.
- [ ] Build verification succeeds.
- [ ] Migrations are validated where applicable.
- [ ] Deployment and recovery implications are understood.
- [ ] Release documentation is updated where necessary.

22.5 Milestone completion

A milestone is complete only when:

1. Its approved scope is delivered.
2. Acceptance criteria are satisfied.
3. Required tests pass.
4. Documentation is reviewed.
5. Outstanding risks are recorded.
6. The milestone receives an explicit review outcome.

---

23. Standards Governance

23.1 Ownership

The EngHub Engineering Team is responsible for maintaining these standards.

The project owner retains approval authority unless a governance model explicitly delegates that authority.

23.2 Review cycle

Standards should be reviewed when:

- The technology stack changes.
- Architecture decisions change.
- New security or compliance requirements arise.
- Engineering practices prove ineffective.
- The project enters a materially different delivery phase.

23.3 Language-specific standards

Language- and framework-specific conventions should be maintained in focused documents or configuration files once the technology stack is approved.

This document defines the cross-project engineering baseline and should not duplicate every tool's configuration manual.

---

24. Open Decisions

The following decisions must be resolved before the corresponding engineering controls are finalized.

ID| Decision| Current status
ENG-001| Final frontend and backend technology selections| Open
ENG-002| Supported runtime and language versions| Open
ENG-003| Formatting and linting tools| Open
ENG-004| Type-checking requirements| Open
ENG-005| Commit-message convention| Open
ENG-006| Branching and release strategy| Open
ENG-007| Required pull request approvals| Open
ENG-008| CI platform and required status checks| Open
ENG-009| Test coverage expectations for critical modules| Open
ENG-010| Security scanning tools and severity policy| Open
ENG-011| Dependency update and vulnerability response policy| Open
ENG-012| API versioning and deprecation policy| Open
ENG-013| Accessibility conformance target| Open
ENG-014| Performance and availability targets| Open
ENG-015| Backup, RPO, and RTO requirements| Open
ENG-016| Production incident ownership and escalation| Open
ENG-017| Release versioning convention| Open
ENG-018| Documentation validation configuration| Open

These decisions should be resolved through the relevant architecture, engineering, or operational review. Tool selection must not be treated as approval of the underlying policy.

---

25. Approval and Implementation Gate

This document is ready for approval when:

1. Engineering principles align with the approved architecture.
2. Domain ownership and module-boundary rules are clear.
3. Security and privacy requirements are adequately represented.
4. Testing and review expectations are agreed.
5. Documentation and quality-gate requirements are defined.
6. Release and operational responsibilities are understood.
7. Open decisions have owners and resolution plans.
8. The standards are consistent with the approved technology stack.

No application implementation should begin solely because these standards have been drafted.

Before implementation, the project must approve the applicable technology decisions, configure the repository quality gates, establish the development workflow, and validate the foundational architecture.

---

26. Document Control

Attribute| Value
Document owner| EngHub Engineering Team
Document status| Draft for review
Approval status| Pending
Document version| 1.0.0
Approval authority| Project owner
Last updated| 2026-12-26
Approval date| Pending

26.1 Change history

Version| Change
1.0.0| Initial engineering standards covering architecture, implementation, testing, security, documentation, review, delivery, and operations.

26.2 Approval requirements

Approval requires:

- Review of engineering principles and implementation expectations.
- Agreement on architecture and domain-boundary controls.
- Agreement on testing and review requirements.
- Review of security and privacy standards.
- Confirmation of quality-gate responsibilities.
- Resolution or assignment of open engineering decisions.

End of document.
