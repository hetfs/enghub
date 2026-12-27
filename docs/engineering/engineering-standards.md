# EngHub Engineering Standards

| Field | Value |
|---|---|
| Version | 2.2.0 |
| Status | Draft for review; approval pending |
| Owner | EngHub Engineering Team |
| Approval authority | Project owner |

Applies to everyone who changes project resources. Mandatory once approved. Approval does not approve technology, scope, spending or deployment.

Approved requirements and ADRs take precedence. Resolve conflicts at the authoritative source.

## 1. Principles

- Document behaviour, boundaries and decisions before implementation.
- Deliver small, authorized increments with measurable acceptance criteria.
- Base decisions on evidence and prefer simple solutions.
- Give every capability, record, interface and component one owner.
- Design security, recovery and infrastructure from the start.
- Test beyond the happy path.
- Keep changes traceable, reviewable and reversible where practical.

## 2. Work Control

Work traces to an accepted requirement, approved decision, defect or authorized maintenance task.

Ready to implement:

- [ ] Accepted and in release scope
- [ ] Testable acceptance criteria
- [ ] Owner and dependencies identified
- [ ] Security, privacy and infrastructure impact understood
- [ ] Test approach defined
- [ ] Required ADRs approved

## 3. Architecture

Follow [System Architecture](../architecture/system-architecture.md) (layers, dependencies, transactions, events, idempotency) and [Domain Model](../architecture/domain-model.md) (ownership, invariants).

- Each module has a responsibility, public contract, data ownership and tests.
- Business rules live in the owning domain, never in handlers, serializers, UI or adapters.
- Shared and infrastructure code holds no business rules.
- Events expose no unnecessary personal or confidential data.

## 4. Languages

Responsibilities follow [ADR-TECH-001](../decisions/ADR-TECH-001-language-architecture.md); selections follow the [Technology Stack](technology-stack.md).

- Cross-language contracts define owner, schema, errors, timeouts, retries, authorization, versioning, observability and tests.
- A language boundary does not duplicate rules or justify a separate service.
- Rust needs a documented workload and measured justification.
- Avoid `unsafe`; justify and review any use.
- Define Rust ownership, concurrency, errors, benchmarks and deployment impact.

## 5. Code

- Use domain terms; keep functions focused with explicit inputs.
- Validate untrusted input at boundaries: type, limits, state, duplicates, files.
- Never ignore errors; distinguish validation, authorization, conflict, dependency and internal failures.
- Comment reasons and constraints.
- Record technical debt with reason, risk, owner and remediation condition.
- Keep environment configuration outside code.
- Test compatibility when public interfaces or environments change.

## 6. Frontend

- The backend enforces authorization and business rules.
- Validate API data at runtime.
- Give state one owner and handle loading, empty, error and success.
- Render untrusted content safely; expose no secrets or unnecessary personal data.
- Support semantics, keyboard, focus, labels, contrast, screen readers and reduced motion.

## 7. Data, APIs and Integrations

- Enforce integrity with constraints and validation.
- Version, review and test migrations; destructive changes need an impact assessment and recovery plan.
- Check queries for indexing, pagination, N+1 and locking.
- Define retention, access, correction, export and deletion.
- API contracts define operations, schemas, authorization, errors, pagination, identifiers, versioning, deprecation and limits.
- Breaking changes need a migration plan and consumer notice.
- Integrations use adapters with authentication, timeouts, rate limits, validation, monitoring and bounded retries.
- Providers never own EngHub domain records.

## 8. Security and Privacy

- Deny by default; grant least privilege; enforce on the server.
- Protect sessions, input, output, uploads and transport; apply CSRF protection, rate limits and abuse controls.
- Keep secrets out of source, client bundles, logs and errors; define rotation and revocation.
- Minimize personal data; no unauthorized or unprotected production data elsewhere.
- Test privilege escalation, cross-organization access, data exposure and dependency and configuration weaknesses.
- Rate findings by severity, exploitability, exposure and impact.
- Critical findings are escalated immediately and block release until resolved.

## 9. Infrastructure

- Use reviewed, reproducible configuration and protect infrastructure state.
- Separate configuration, secrets, permissions and data per environment.
- Do not expose databases, brokers, caches or management interfaces publicly without justification and protection.
- Use minimal, pinned, scanned, non-root images; configure health checks.
- Define recovery before high-risk changes.
- Significant complexity, operational or cost increases need explicit approval.

## 10. Testing

| Scope | Tests |
|---|---|
| Logic | Unit, invariant, application service |
| Boundaries | API, database, integration, contract, cross-language, architecture fitness |
| System | End-to-end, security, performance, accessibility |
| Operations | Migration, infrastructure, recovery, regression |

- Cover invalid input, limits, duplicates, unauthorized access, invalid transitions, expiry and revocation, concurrency, event disorder, outages and recovery.
- Tests are deterministic, isolated and free of real personal data.
- Fix flaky tests; rerunning until pass is not acceptance.
- Coverage figures alone prove nothing. Keep test evidence.

See [Architecture Validation](architecture-validation-and-foundational-tests.md).

## 11. Version Control and Review

- Version code, configuration, migrations, infrastructure and documentation.
- Sign off commits per [Contributing](../../CONTRIBUTING.md).
- Protect the default branch before implementation begins.
- Pull requests state purpose, requirement, evidence, impact and limitations.
- Reviewers mark blocking and non-blocking findings.

**Never merge** unresolved critical vulnerabilities, unapproved scope, boundary violations or unreviewed destructive changes. Failing or missing required tests and checks block merging unless an exception is recorded (§15).

## 12. CI and Release

**Not implemented:** CI pipelines and automated architecture tests.

Required: formatting, linting, static analysis, types, tests, security and dependency checks, and documentation, build, migration and infrastructure validation.

- Pipelines use minimal permissions and protect secrets.
- Production deployment needs authorization separate from passing CI.
- Releases record version, changes, migrations, limitations and recovery steps.
- Code rollback does not reverse migrations or external effects.
- Define how failed deployments are detected and handled.

## 13. Operations

- Use structured logs, metrics, traces, health checks and correlation, without sensitive data.
- Define incident handling and production owners before release.
- Define recovery point and time objectives before production, and test restoration.
- Base capacity decisions on measured workloads.

## 14. Documentation and Dependencies

- Update documentation with behaviour, architecture, interface or operational changes.
- Separate accepted, proposed and unresolved.
- Retain superseded ADRs and link replacements.
- Follow the [Licensing and Dependency Policy](../architecture/software-licensing-and-dependency-policy.md).
- Use lockfiles, review maintenance and security, test updates and remove unused dependencies.
- Design for localization.
- Never imply that EngHub learning confers licensure or regulated status.

## 15. Exceptions

Record standard, reason, scope, risk, affected components, controls, owner, approver and expiry or review date. The project owner approves.

No exception may bypass law, critical security requirements, data ownership, authorization boundaries or scope approval. Licensing exceptions follow the licensing policy.

## 16. Approval and Completion

**Before approval:** approved requirements and architecture, consistency with the Technology Stack and ADRs, assigned responsibilities, and material gaps resolved or accepted.

**Before implementation:** approved technology and ADRs, supported versions, workflows, validated boundaries, security and recovery controls, quality gates and an approved milestone.

**Milestone complete:** criteria met, tests pass or exceptions recorded, documentation reviewed, risks recorded and outcome explicit.

## 17. Unresolved

- Required reviewers, including when only one maintainer is available.
- Response times for security findings.
- Emergency change process.
- Supported runtime versions.
