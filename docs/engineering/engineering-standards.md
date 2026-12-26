# EngHub Engineering Standards

| Attribute | Value |
|---|---|
| Version | 2.0.0 |
| Status | Draft for review |
| Approval | Pending (project owner) |
| Owner | EngHub Engineering Team |
| Last updated | 2026-12-26 |

These standards define how EngHub is built, tested, reviewed, released and operated. They apply to everyone who changes project resources.

They become mandatory once approved. Approval does not approve technology selections, product scope, spending or deployment.

## Related Documents

- [Product Vision](../product/product-vision.md), [Requirements](../product/product-requirements.md) and [Scope](../product/scope.md)
- [System Architecture](../architecture/system-architecture.md) and [Domain Model](../architecture/domain-model.md)
- [Technology Stack](technology-stack.md) and [Repository Structure and Tooling](repository-structure-and-tooling.md)
- [Architecture Validation and Foundational Tests](architecture-validation-and-foundational-tests.md)
- [Licensing and Dependency Policy](../architecture/software-licensing-and-dependency-policy.md)
- [Contributing](../../CONTRIBUTING.md) and [Architecture Decision Records](../decisions/)

Approved requirements and architecture decisions take precedence. Record and resolve conflicts at the authoritative source.

## 1. Principles

- Document behavior, boundaries and decisions before implementing.
- Deliver small, authorized increments with acceptance criteria.
- Decide from evidence.
- Give every capability, record, interface and component one owner.
- Design security, recovery and infrastructure from the start.
- Prefer simple, maintainable solutions.
- Test beyond the happy path.

## 2. Work Control

Work must trace to an accepted requirement, approved decision, defect or authorized maintenance task. A draft requirement does not authorize implementation.

**Ready to implement:**

- [ ] Accepted and within release scope
- [ ] Testable acceptance criteria
- [ ] Ownership and dependencies identified
- [ ] Security, privacy and infrastructure impacts understood
- [ ] Testing approach and required ADRs in place

Keep documentation proportionate to risk. Changes to requirements, architecture or scope need formal review.

## 3. Architecture

### 3.1 Modular Monolith

- Each module has a defined responsibility, public interface, data and tests.
- No access to another module's private implementation, no direct writes to its data and no circular dependencies.
- Business rules live in the owning domain or application layer, not in handlers, serializers, UI, models or adapters.
- Shared capabilities and infrastructure must not absorb business rules or bypass boundaries.

| Layer | Responsibility |
|---|---|
| Presentation or API | Requests, validation, responses |
| Application | Use cases and transactions |
| Domain | Rules and invariants |
| Infrastructure | Persistence, messaging, integrations |

### 3.2 Workflows and Events

- Avoid large cross-domain transactions.
- Cross-module workflows define an owner, states, retries, failure handling and audit trail.
- Events carry an ID, type, version, timestamp, owner, resource ID and correlation data.
- Consumers tolerate duplicates. Events expose no unnecessary personal data.

## 4. Languages

| Technology | Responsibility |
|---|---|
| TypeScript, React, Next.js | Frontend experience |
| Python, Django | Core application, domain workflows, APIs |
| Rust | Specialized systems work with measured justification |
| PostgreSQL | Authoritative relational data |

### 4.1 Cross-Language Rules

- One owner per business capability.
- Rust must not duplicate Python-owned rules, bypass authorization or mutate another domain's data.
- Integrate through HTTP, versioned messages or processes. Use native bindings only when justified.
- Each interface defines its owner, contract, errors, timeouts, retries, authorization, versioning, tracing and tests.
- A language boundary does not automatically create a service.
- Both languages follow common security, configuration, logging and release rules.

### 4.2 Rust

Avoid `unsafe` unless justified and reviewed. Define resource and concurrency behavior, provide diagnostics and benchmark performance-driven components.

## 5. Code Standards

- **Naming:** Use domain terminology and descriptive names.
- **Functions:** Keep them focused, with explicit inputs and minimal side effects.
- **Validation:** Check all untrusted input at system boundaries, including types, limits, state, duplicates and files.
- **Errors:** Never ignore them. Distinguish validation, authorization, conflict, dependency and internal errors. Keep diagnostics for operators without exposing secrets or internals.
- **Comments:** Explain reasons and trade-offs.
- **Technical debt:** Record the reason, risk, owner and remediation condition.

## 6. Frontend

- The backend enforces authorization and business rules.
- Validate API data at runtime; types are not validation.
- Give state a clear owner and avoid duplicating server state.
- Use components with clear contracts and a consistent design system.
- Handle loading, empty, error and success states.
- Render untrusted content safely and expose no secrets or unneeded data.
- Support semantic markup, keyboard use, focus, labels, contrast, screen readers and reduced motion.

## 7. Data, APIs and Integrations

### 7.1 Data

- Each authoritative record has one owning domain.
- Enforce integrity with constraints and application validation.
- Version, review and test migrations. Destructive changes need a data-impact assessment and recovery plan.
- Check queries for indexing, pagination, N+1 and locking problems.
- Define retention, access, correction, export and deletion.
- Caches, indexes and projections are rebuildable, never authoritative.
- Audit security, administrative, governance and verification actions.

### 7.2 APIs

Contracts define endpoints, schemas, authorization, errors, pagination, filtering, identifiers, versioning and deprecation. Breaking changes need a migration plan. External standards follow the [Technology Stack](technology-stack.md).

### 7.3 Integrations and Retries

- Use adapters with defined authentication, timeouts, rate limits, validation and monitoring.
- Bound retries with backoff.
- Protect repeatable operations with idempotency keys or constraints.
- External providers never own EngHub domain records.

## 8. Security and Privacy

- Deny by default and grant least privilege.
- Authorize on the server using identity, ownership, organization, role, state, delegation and assessor scope.
- Protect sessions, input, output, uploads and transport; apply CSRF protection and rate limits.
- Keep secrets out of source, bundles and logs. Define rotation and revocation.
- Minimize personal data. Do not use production data elsewhere without approval and protection.
- Test privilege escalation, cross-organization access, data exposure and dependency and configuration flaws.
- Assess findings by severity, exploitability, exposure and impact. Escalate critical ones immediately.

## 9. Infrastructure

- Version, review and reproduce infrastructure through IaC, with protected state and no uncontrolled manual changes.
- Separate local, test, staging and production configuration, secrets, permissions and data.
- Define compute, network, ingress, TLS, storage, workers, secrets, monitoring, backup and deployment, marking each required or conditional.
- Do not expose databases, brokers, caches or management interfaces publicly without justification and protection.
- Build minimal, pinned, scanned, non-root images where supported, with health checks and protected build secrets.
- High-risk changes need impact analysis and a recovery plan.
- Kubernetes, service mesh, multiple brokers, multi-region active-active and extra databases need approval.

## 10. Testing

| Scope | Test types |
|---|---|
| Logic | Unit, domain invariant, application service |
| Boundaries | API, database, integration, contract, cross-language, architecture fitness |
| System | End-to-end, security, performance, accessibility |
| Change and operations | Migration, infrastructure, recovery, regression |

**Cover where relevant:** missing or invalid input, boundaries, duplicates, unauthorized access, bad state transitions, expired records, concurrency, out-of-order events, timeouts, outages and partial failures.

- Tests are deterministic, isolated and free of personal data.
- Coverage figures do not prove correctness.
- A failing required test blocks acceptance unless an exception is approved.
- Fix flaky tests; do not retry until they pass.

## 11. Version Control and Review

- Version all code, configuration, migrations, infrastructure and documentation. Exclude secrets and local artifacts.
- Keep commits coherent and signed off as described in [Contributing](../../CONTRIBUTING.md).
- Protect the default branch with reviews and required checks before implementation starts.
- Pull requests state the purpose, requirement, test evidence, impacts and limitations.
- Reviewers check scope, architecture, correctness, security, tests, operations and documentation, and separate blocking issues from suggestions.

**Do not merge** failing checks, critical vulnerabilities, unapproved scope, boundary violations, unreviewed destructive changes, unjustified exposure or missing tests.

## 12. CI and Release

The CI platform is undecided. GitHub Actions is a candidate under evaluation.

**Required checks:** formatting, linting, static and type analysis, unit, integration and contract tests, security and dependencies, documentation, build, migrations and infrastructure.

- Pipelines use minimal permissions, protect secrets and keep evidence.
- Production deployment needs explicit authorization, separate from passing CI.
- Releases record version, changes, migrations, infrastructure changes, limitations and recovery steps.
- Code rollback does not reverse migrations, infrastructure changes or external effects.

## 13. Operations and Reliability

- Use structured logs, metrics, traces and health checks, with correlation across languages and workers.
- Keep sensitive data out of logs, traces and health responses.
- Define incident classification, escalation, recovery and review.
- Base performance and capacity on measured workloads.
- Set recovery-point and recovery-time objectives before production, and test restoration.

## 14. Documentation and Dependencies

- Update documentation with any change to behavior, architecture or operations.
- Use clear headings, descriptive links and language-tagged code blocks.
- Validate with Vale, markdownlint-cli2, link checks and Docusaurus builds where applicable (proposed).
- Record significant decisions as ADRs with context, options, decision and consequences. Keep superseded ADRs.
- Manage dependencies under the [dependency policy](../architecture/software-licensing-and-dependency-policy.md), with lockfiles, tested updates and removal of unused packages.

## 15. Inclusive and Professional Boundaries

- Design text, dates, numbers, currencies and time zones for localization.
- Let disciplines differ in terminology, assessment, safety rules and evidence.
- Distinguish achievement, assessed competence, verified competency and professional licensure.

## 16. Exceptions

An exception records the standard waived, reason, scope, risks, compensating controls, owner, approval and expiry or review date.

Exceptions cannot bypass legal obligations, critical security, data ownership, authorization or scope approval.

## 17. Open Decisions

| ID | Decision |
|---|---|
| ENG-001 | Approve TypeScript, React, Next.js |
| ENG-002 | Approve Python, Django, Django REST Framework |
| ENG-003 | Runtime versions |
| ENG-004 | Formatting and linting tools |
| ENG-005 | Type-checking requirements |
| ENG-006 | Commit message convention |
| ENG-007 | Branching and release strategy |
| ENG-008 | Required review approvals |
| ENG-009 | CI platform and status checks |
| ENG-010 | Critical module coverage |
| ENG-011 | Security scanning and severity policy |
| ENG-012 | Dependency and vulnerability response |
| ENG-013 | API versioning and deprecation |
| ENG-014 | Accessibility target |
| ENG-015 | Performance and availability targets |
| ENG-016 | Backup, RPO and RTO |
| ENG-017 | Incident ownership and escalation |
| ENG-018 | Release versioning |
| ENG-019 | Documentation validation setup |
| ENG-020 | Rust packaging and integration |
| ENG-021 | IaC tool |
| ENG-022 | Hosting provider |
| ENG-023 | Network and environment architecture |
| ENG-024 | Secrets management |
| ENG-025 | Monitoring and alerting |
| ENG-026 | Infrastructure validation and deployment gates |
| ENG-027 | Container and image policy |
| ENG-028 | Operational ownership |

## 18. Approval and Completion

**Approval requires** alignment with the architecture and technology stack, agreed security, testing and operational responsibilities, and an owner and plan for each open decision.

**Implementation requires** approved technology and ADRs, defined versions and workflows, validated boundaries, security and recovery controls, configured quality gates and an approved milestone.

**A milestone is complete** when its scope and acceptance criteria are met, tests pass, documentation is reviewed, risks are recorded and the review outcome is explicit.
