EngHub Engineering Standards

Attribute| Value
Version| 2.1.0
Status| Draft for review
Approval| Pending (project owner)
Owner| EngHub Engineering Team
Last updated| 2026-12-27

These standards define how EngHub is designed, implemented, tested, reviewed, released, documented, and operated. They apply to everyone who changes project resources.

They become mandatory once approved. Approval does not approve technology selections, product scope, spending, or deployment.

Related Documents

- "Product Vision" (../product/product-vision.md), "Requirements" (../product/product-requirements.md), and "Scope" (../product/scope.md)
- "System Architecture" (../architecture/system-architecture.md) and "Domain Model" (../architecture/domain-model.md)
- "Technology Stack" (technology-stack.md) and "Repository Structure and Tooling" (repository-structure-and-tooling.md)
- "Language Architecture ADR" (../decisions/ADR-TECH-001-language-architecture.md)
- "Architecture Validation and Foundational Tests" (architecture-validation-and-foundational-tests.md)
- "Software Licensing and Dependency Policy" (../architecture/software-licensing-and-dependency-policy.md)
- "Contributing" (../../CONTRIBUTING.md) and "Architecture Decision Records" (../decisions/)

Approved requirements and architecture decisions take precedence. Record and resolve conflicts at their authoritative source.

1. Principles

- Document behavior, boundaries, and decisions before implementation.
- Deliver small, authorized increments with measurable acceptance criteria.
- Base technical decisions on evidence.
- Give every capability, record, interface, and component one owner.
- Design security, recovery, and infrastructure from the start.
- Prefer simple, maintainable solutions over unnecessary complexity.
- Test beyond the happy path.
- Make changes traceable, reviewable, and reversible where practical.

2. Work Control

Work must trace to an accepted requirement, approved decision, defect, or authorized maintenance task. A draft requirement does not authorize implementation.

Ready to implement:

- [ ] Accepted and within the approved release scope
- [ ] Testable acceptance criteria
- [ ] Ownership and dependencies identified
- [ ] Security, privacy, and infrastructure impacts understood
- [ ] Testing approach defined
- [ ] Required architecture decisions recorded and approved

Keep documentation proportionate to risk. Changes to requirements, architecture, or scope require formal review.

3. Architecture

3.1 Modular Monolith

- Each module has a defined responsibility, public interface, data ownership, and tests.
- Modules must not access another module's private implementation or write directly to its data.
- Circular module dependencies are prohibited.
- Business rules belong to the owning domain or application layer, not to request handlers, serializers, UI components, or infrastructure adapters.
- Shared capabilities and infrastructure must not absorb business rules or bypass module boundaries.
- Cross-module dependencies must use documented interfaces.

Layer| Responsibility
Presentation or API| Requests, input validation, and responses
Application| Use cases, orchestration, and transaction boundaries
Domain| Business rules, invariants, and domain behavior
Infrastructure| Persistence, messaging, and external integrations

The "System Architecture" (../architecture/system-architecture.md) and "Domain Model" (../architecture/domain-model.md) define the authoritative architectural boundaries and ownership.

3.2 Workflows and Events

- Avoid large cross-domain transactions.
- Cross-module workflows define an owner, states, retries, failure handling, and audit requirements.
- Events define an identifier, type, version, timestamp, owner, resource identifier, and correlation data.
- Consumers must tolerate duplicate delivery.
- Events must not expose unnecessary personal or confidential data.
- Integration mechanisms must follow approved architecture decisions and documented contracts.

4. Language and Runtime Practices

Language responsibilities and adoption boundaries are defined by the "Language Architecture ADR" (../decisions/ADR-TECH-001-language-architecture.md) and technology selections by the "Technology Stack" (technology-stack.md).

This section defines implementation practices. It does not independently approve languages, frameworks, or runtime versions.

4.1 Cross-Language Rules

- One module or domain capability has one authoritative owner.
- A language boundary must not duplicate business rules or create a second source of truth.
- Components must not bypass authorization or mutate data owned by another domain.
- Cross-language integration must use an explicitly defined contract.
- Each interface defines its owner, schema, errors, timeouts, retries, authorization, versioning, observability, and tests.
- A language boundary does not automatically justify a separate service.
- Components follow common security, configuration, logging, testing, and release requirements.

4.2 Rust Practices

Rust components require a documented workload and measurable justification.

- Avoid "unsafe" unless necessary, justified, and reviewed.
- Define resource ownership, lifecycle, and concurrency behavior.
- Handle errors explicitly and expose useful operational diagnostics.
- Benchmark performance-driven components against an appropriate baseline.
- Document the integration boundary and deployment implications.
- Keep domain ownership with the designated application module.

5. Code Standards

- Naming: Use domain terminology and descriptive names.
- Functions: Keep functions focused, with explicit inputs and minimal side effects.
- Validation: Validate untrusted input at system boundaries, including types, limits, state, duplicates, and files.
- Errors: Never ignore errors. Distinguish validation, authorization, conflict, dependency, and internal failures.
- Diagnostics: Provide useful operator information without exposing secrets, personal data, or internal implementation details.
- Comments: Explain reasons, constraints, and trade-offs rather than restating the code.
- Technical debt: Record the reason, risk, owner, and remediation condition.
- Configuration: Keep environment-specific configuration outside application code and protect sensitive values.
- Compatibility: Document and test compatibility requirements when changing public interfaces or supported environments.

6. Frontend Practices

- The backend enforces authorization and business rules.
- Validate API data at runtime; static types do not replace validation.
- Give application state a clear owner and avoid unnecessary duplication of server state.
- Build components with clear contracts and consistent design-system behavior.
- Handle loading, empty, error, and success states.
- Render untrusted content safely.
- Do not expose secrets or unnecessary personal data to the client.
- Support semantic markup, keyboard navigation, focus management, labels, contrast, screen readers, and reduced motion.
- Communicate validation and operation outcomes clearly.

7. Data, APIs, and Integrations

7.1 Data Practices

- Each authoritative record has one owning domain.
- Enforce data integrity through appropriate constraints and application validation.
- Version, review, and test migrations.
- Destructive changes require a data-impact assessment and recovery plan.
- Review queries for indexing, pagination, N+1 behavior, and locking problems.
- Define retention, access, correction, export, and deletion requirements.
- Caches, indexes, and projections are rebuildable and must not become authoritative data stores.
- Audit security, administrative, governance, and competency-verification actions where required by the architecture.

7.2 API Practices

API contracts define:

- Endpoints and supported operations
- Request and response schemas
- Authentication and authorization requirements
- Error formats and status behavior
- Pagination and filtering
- Identifier conventions
- Versioning and deprecation
- Rate limits and operational constraints

Breaking changes require a migration plan and communication to affected consumers.

The "Technology Stack" (technology-stack.md) records the selected API technology and related technology decisions.

7.3 Integration and Retry Practices

- Use adapters with defined authentication, timeouts, rate limits, validation, and monitoring.
- Bound retries and use backoff where appropriate.
- Protect repeatable operations with idempotency keys, uniqueness constraints, or equivalent controls.
- Define behavior for partial failures and unavailable dependencies.
- External providers must not become authoritative owners of EngHub domain records.
- Record integration contracts and ownership in the relevant architecture documentation.

8. Security and Privacy

- Deny access by default and grant the least privilege required.
- Enforce authorization on the server.
- Apply the approved identity, ownership, organization, role, state, delegation, and assessor-scope rules.
- Protect sessions, input, output, uploads, and transport.
- Apply appropriate CSRF protection, rate limits, and abuse controls.
- Keep secrets out of source code, client bundles, logs, and error responses.
- Define secret rotation and revocation procedures.
- Minimize personal data collection and exposure.
- Do not use production data in other environments without authorization and appropriate protection.
- Test privilege escalation, cross-organization access, data exposure, and dependency and configuration weaknesses.
- Assess security findings by severity, exploitability, exposure, and impact.
- Escalate critical findings immediately and block affected releases until resolved or formally handled through an authorized exception.

9. Infrastructure and Environments

Infrastructure must be designed, reviewed, and operated as part of the system architecture.

- Manage infrastructure through reviewed and reproducible configuration.
- Protect infrastructure state and prevent uncontrolled manual changes.
- Separate local, test, staging, and production configuration, secrets, permissions, and data.
- Define required infrastructure capabilities, including compute, networking, ingress, TLS, storage, background processing, secrets, monitoring, backups, and deployment.
- Do not expose databases, brokers, caches, or management interfaces publicly without documented justification and protection.
- Use minimal, pinned, scanned, non-root container images where applicable.
- Configure health checks and protect build-time secrets.
- Assess high-risk infrastructure changes and define recovery procedures before applying them.
- Require explicit approval for significant increases in infrastructure complexity, operational responsibility, or cost.

The "Technology Stack" (technology-stack.md) records infrastructure technology selections and their approval status. This standards document does not select infrastructure providers or tools.

10. Testing

Testing must provide evidence that implementation behavior matches accepted requirements and architecture.

Scope| Test types
Logic| Unit, domain invariant, and application service tests
Boundaries| API, database, integration, contract, cross-language, and architecture fitness tests
System| End-to-end, security, performance, and accessibility tests
Change and operations| Migration, infrastructure, recovery, and regression tests

Cover where relevant:

- Missing, malformed, and invalid input
- Boundary values and size limits
- Duplicate and repeated requests
- Unauthorized access and privilege escalation
- Invalid state transitions
- Expired and revoked records
- Concurrency and conflicting updates
- Duplicate, delayed, or out-of-order events
- Timeouts, dependency outages, and partial failures
- Data migration and recovery behavior

Additional requirements:

- Tests must be deterministic, isolated, and free of real personal data.
- Coverage figures alone do not prove correctness.
- Required failing tests block acceptance unless an authorized exception is approved.
- Flaky tests must be investigated and fixed; repeated execution until a test passes is not an acceptable substitute.
- Test evidence must be available for review.
- The "Architecture Validation and Foundational Tests" (architecture-validation-and-foundational-tests.md) document defines the architecture-level validation baseline.

11. Version Control and Review

- Version all code, configuration, migrations, infrastructure, and documentation.
- Exclude secrets, generated local artifacts, and unrelated environment state.
- Keep commits coherent and follow the sign-off requirements in "Contributing" (../../CONTRIBUTING.md).
- Protect the default branch with appropriate reviews and required checks before implementation begins.
- Pull requests must state the purpose, requirement, test evidence, impacts, and known limitations.
- Reviewers check scope, architecture, correctness, security, tests, operations, and documentation.
- Separate blocking issues from non-blocking suggestions.
- Record significant architectural or policy decisions in ADRs.

Do not merge changes with failing required checks, unresolved critical vulnerabilities, unapproved scope, architecture-boundary violations, unreviewed destructive changes, unjustified exposure, or missing required tests.

12. Continuous Integration and Release

The selected CI platform and technology are governed by the "Technology Stack" (technology-stack.md). This document defines required engineering outcomes rather than selecting a CI provider.

Required validation capabilities:

- Formatting and linting
- Static analysis and type checking where applicable
- Unit, integration, and contract tests
- Security and dependency checks
- Documentation validation
- Build validation
- Migration validation
- Infrastructure validation where applicable

Additional requirements:

- Pipelines use minimal permissions.
- Secrets are protected and exposed only to authorized jobs.
- Validation produces inspectable evidence.
- Production deployment requires explicit authorization separate from passing CI.
- Releases record the version, changes, migrations, infrastructure changes, limitations, and recovery steps.
- Code rollback does not automatically reverse migrations, infrastructure changes, or external side effects.
- Release procedures must define how failed deployments are detected and handled.

13. Operations and Reliability

- Use structured logs, metrics, traces, and health checks.
- Support correlation across application components, languages, and background workers.
- Keep sensitive data out of logs, traces, and health responses.
- Define incident classification, escalation, recovery, and review responsibilities.
- Base performance and capacity decisions on measured workloads.
- Define recovery-point and recovery-time objectives before production.
- Test backup restoration rather than treating successful backup creation as proof of recoverability.
- Document operational procedures for critical capabilities.
- Assign ownership for production services and operational responsibilities before production release.

14. Documentation and Dependencies

14.1 Documentation

- Update documentation when behavior, architecture, interfaces, or operations change.
- Use clear headings, descriptive links, and language-tagged code blocks.
- Keep examples consistent with supported project behavior.
- Distinguish accepted decisions from proposals and unresolved questions.
- Record significant decisions as ADRs with context, options, decision, consequences, and status.
- Retain superseded ADRs and identify the decisions that replace them.
- Validate documentation using the approved repository tooling.

14.2 Dependencies

- Follow the "Software Licensing and Dependency Policy" (../architecture/software-licensing-and-dependency-policy.md).
- Record dependency versions and maintain appropriate lockfiles.
- Review dependency provenance, license, maintenance status, security posture, and compatibility.
- Test dependency updates before merging.
- Remove unused and unnecessary dependencies.
- Document exceptions and approval evidence.
- Do not introduce a dependency solely because it is popular or convenient.

15. Inclusive and Professional Boundaries

- Design text, dates, numbers, currencies, and time zones for localization.
- Allow engineering disciplines to differ in terminology, assessment, safety requirements, and evidence.
- Distinguish achievement, assessed competence, verified competency, and professional licensure.
- Do not imply that completion of an EngHub learning activity grants regulated professional status.
- Present assessments and verification outcomes accurately and transparently.

16. Exceptions

An exception must record:

- The standard being waived
- The reason and scope
- The risks and affected components
- Compensating controls
- The responsible owner
- The approving authority
- An expiry date or review date

Exceptions must follow the applicable governance and approval requirements.

An exception cannot bypass legal obligations, critical security requirements, data ownership, authorization boundaries, or scope approval.

17. Decision Ownership and Change Control

This document defines engineering practices. It does not maintain a separate technology-selection register.

- Technology selection and status belong in the "Technology Stack" (technology-stack.md).
- Language responsibility and cross-language architecture belong in the "Language Architecture ADR" (../decisions/ADR-TECH-001-language-architecture.md).
- Domain ownership belongs in the "Domain Model" (../architecture/domain-model.md).
- System boundaries and integration architecture belong in the "System Architecture" (../architecture/system-architecture.md).
- Repository-specific structure and tooling belong in the "Repository Structure and Tooling" (repository-structure-and-tooling.md).
- Licensing decisions and dependency exceptions follow the "Software Licensing and Dependency Policy" (../architecture/software-licensing-and-dependency-policy.md) and its governing ADR.

Do not duplicate decision identifiers or approval status across these documents. When a decision changes, update its authoritative source and review dependent documents for consistency.

Changes to these standards require review and explicit approval. Changes that affect architecture or technology selections must also update the relevant authoritative document.

18. Approval and Completion

Approval requires:

- Alignment with the approved product requirements and system architecture
- Consistency with the Technology Stack and applicable ADRs
- Clear security, testing, documentation, and operational responsibilities
- Identified owners for responsibilities introduced by these standards
- Resolution or explicit acceptance of material governance gaps

Implementation requires:

- Approved technology selections and required ADRs
- Defined supported versions and development workflows
- Validated architecture boundaries
- Security and recovery controls appropriate to the milestone
- Configured quality gates
- An approved implementation milestone

A milestone is complete when its scope and acceptance criteria are met, required tests pass, documentation is reviewed, risks are recorded, and the review outcome is explicit.
