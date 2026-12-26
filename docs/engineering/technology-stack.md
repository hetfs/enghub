# EngHub Technology Stack

| Attribute | Value |
|---|---|
| Version | 2.0.0 |
| Status | Draft for review |
| Approval | Pending (project owner) |
| Owner | EngHub Architecture Team |
| Last updated | 2026-12-26 |

This document proposes how EngHub will be built, tested, deployed, secured and operated. It does not authorize implementation, vendor contracts, spending or production deployment.

## Direction

| Layer | Technology |
|---|---|
| Frontend | TypeScript, React, Next.js |
| Core platform | Python, Django (modular monolith) |
| Specialized systems | Rust, where measurably justified |
| Data | PostgreSQL, S3-compatible object storage |
| Contracts | REST with OpenAPI |
| Delivery | Containers, Infrastructure as Code |
| Observability | OpenTelemetry-compatible |

Infrastructure is designed early and implemented as application needs grow.

## Related Documents

- [Product Vision](../product/product-vision.md), [Requirements](../product/product-requirements.md) and [Scope](../product/scope.md)
- [System Architecture](../architecture/system-architecture.md) and [Domain Model](../architecture/domain-model.md)
- [Engineering Standards](engineering-standards.md) and [Repository Structure and Tooling](repository-structure-and-tooling.md)
- [Architecture Validation and Foundational Tests](architecture-validation-and-foundational-tests.md)
- [Licensing and Dependency Policy](../architecture/software-licensing-and-dependency-policy.md)
- [Architecture Decision Records](../decisions/)

## 1. Principles

Evaluate significant choices for product and architectural fit, quality, maintainability, interoperability, operations, cost and team capability.

- Choose each technology by responsibility.
- Give every capability and business rule one owner.
- Communicate through explicit contracts.
- Prefer the simplest sufficient, portable solution.
- Measure before scaling.
- Design security and recovery from the start.
- Record significant decisions in ADRs.

## 2. Decision Register

- **Agreed:** direction accepted, not permission to implement
- **Proposed:** needs formal approval
- **Conditional:** needs a demonstrated need
- **Required:** capability is mandatory; implementation may be open
- **Open:** not yet decided

| ID | Area | Selection | Status |
|---|---|---|---|
| TECH-001 | Frontend language | TypeScript | Proposed |
| TECH-002 | Frontend framework | React, Next.js | Proposed |
| TECH-003 | Core language | Python | Agreed |
| TECH-004 | Core framework | Django | Proposed |
| TECH-005 | API framework | Django REST Framework | Proposed |
| TECH-006 | Systems language | Rust | Agreed |
| TECH-007 | Database | PostgreSQL | Proposed |
| TECH-008 | ORM and migrations | Django | Proposed |
| TECH-009 | Rust data access | Within component ownership | Open |
| TECH-010 | API contract | REST, OpenAPI | Proposed |
| TECH-011 | Object storage | S3-compatible | Agreed; provider open |
| TECH-012 | Search | PostgreSQL full-text, trigram | Proposed |
| TECH-013 | Cache | Redis | Conditional |
| TECH-014 | Background tasks | Celery | Conditional |
| TECH-015 | Frontend testing | Vitest, React Testing Library, Playwright | Proposed |
| TECH-016 | Python testing | pytest, Django utilities | Proposed |
| TECH-017 | Rust quality | cargo test, rustfmt, Clippy | Proposed |
| TECH-018 | Containers | Docker, Docker Compose | Proposed |
| TECH-019 | CI/CD | GitHub Actions | Proposed |
| TECH-020 | Instrumentation | OpenTelemetry-compatible | Proposed |
| TECH-021 | Hosting provider | To be evaluated | Open |
| TECH-022 | Identity provider | To be evaluated | Open |
| TECH-023 | Infrastructure as Code | Tool to be evaluated | Required |
| TECH-024 | Database schema strategy | To be evaluated | Open |
| TECH-025 | Message broker | Redis is a candidate | Conditional |
| TECH-026 | Email provider | To be evaluated | Open |
| TECH-027 | Monitoring backend | To be evaluated | Open |
| TECH-028 | Deployment | Container-based | Proposed |
| TECH-029 | Edge | Reverse proxy, TLS, controlled ingress | Proposed |
| TECH-030 | Secrets management | Dedicated approach | Required |
| TECH-031 | Backup and recovery | Automated, restore-tested | Required |
| TECH-032 | Environments | Local, test, staging, production | Required |
| TECH-033 | Runtime and dependency policy | Supported versions and lifecycle | Open |

## 3. Frontend

- Keep business rules and authorization server-controlled.
- Separate presentation, state, API access and domain experiences.
- Validate API responses at runtime.
- Avoid unnecessary global state.
- Keep private information out of browser storage and client state.
- Build accessible, responsive, localizable interfaces.
- Handle loading, empty, success, failure and recovery states.

Validate Next.js against routing, rendering, authentication, performance, deployment and maintenance needs.

## 4. Backend

### 4.1 Language Responsibilities

| Python | Rust |
|---|---|
| Accounts, profiles, organizations | Performance-sensitive processing |
| Learning, assessments, competencies, credentials | Engineering computation |
| Community, portfolios, opportunities | File, media and event processing |
| Administration, public API | Secure utilities and developer tooling |
| Domain rules and ordinary background work | Systems and infrastructure integrations |

### 4.2 Boundaries

- Each bounded context defines its ownership, interfaces, rules, events, persistence and tests.
- No unrestricted cross-context imports or direct writes to another context's data.
- Rust must not duplicate Python-owned rules or bypass authorization and persistence boundaries.
- Integrate through versioned contracts: HTTP, messages or processes. Use native bindings only when justified.
- Justify Rust with requirements and benchmarks.
- A Rust component may be a library, executable, worker or service.
- Extract services only for isolation, scaling, security, deployment or workload needs.
- Both languages share configuration, security, logging, tracing and release conventions.

### 4.3 APIs and Standards

API contracts define schemas, validation, errors, authentication, authorization, pagination, filtering, rate limits, versioning, deprecation and request correlation. Internal interfaces are not public APIs by default. GraphQL is not required initially.

Candidate standards, each needing its own assessment: OpenID Connect, OAuth 2.0, Open Badges 3.0, W3C Verifiable Credentials 2.0 and LTI.

## 5. Data and Storage

### 5.1 Database

- Model data by domain ownership and enforce rules with constraints.
- Keep transactions explicit and preserve required history.
- Index for real queries; avoid premature denormalization.
- Review and test migrations and any raw SQL.
- Plan rollout, rollback and recovery for destructive changes.

The schema strategy (separate schemas, owned tables or hybrid) must define access, migration order, transactions, reporting, permissions and recovery.

### 5.2 Object Storage

PostgreSQL holds file metadata; object storage holds content.

- Authorize all access. A storage key is not a credential.
- Validate type, size and content before release.
- Evaluate malware scanning and quarantine.
- Use expiring links and approved retention rules.
- Integrity checks do not prove authorship or authenticity.

### 5.3 Consistency

- PostgreSQL is the authoritative business record.
- Caches, indexes and projections must be rebuildable.
- Avoid dual writes; evaluate a transactional outbox.
- Define reconciliation for failed integrations.

## 6. Identity and Authorization

- **Authentication:** sessions, revocation, recovery, federation, multi-factor where required, abuse prevention and audit events.
- **Authorization:** server-side checks for roles, resources, organizations, ownership, delegation, assessor scope and separation of duties.
- **Ownership:** the identity provider authenticates. EngHub owns profiles, learning, organization, competency, credential and permission records.

## 7. Search, Cache and Background Work

- **Search:** results, filters and snippets respect authorization. Ranking is not eligibility or verification. Adopt OpenSearch or Elasticsearch only for measured limits.
- **Cache:** never authoritative. Define expiry, invalidation and memory limits. Stale data must not grant access.
- **Tasks:** idempotent where practical, with timeouts, bounded retries, backoff, visible status and dead-letter handling.
- **Broker:** choose by delivery guarantees, ordering, durability, throughput and operational cost.

## 8. Infrastructure and Operations

### 8.1 Infrastructure

- Version, review and reproduce infrastructure changes.
- Protect IaC state and secrets. Evaluate Terraform and OpenTofu.
- Define network boundaries, ingress, egress and administrative access.
- Do not expose databases, brokers or caches publicly without justification and protection.
- Build minimal, pinned, scanned images that run as non-root where supported.
- Docker Compose is not a complete production recovery strategy.

### 8.2 Environments

Separate configuration, secrets, permissions and data. Production data enters other environments only through an approved sanitization process.

### 8.3 Hosting

Assess Ghana and West Africa latency, availability, data residency, managed services, recovery, security, support, cost and portability.

### 8.4 Observability and Recovery

- Collect logs, metrics, traces, errors and security events with shared correlation IDs.
- Give every alert an owner, severity and response expectation.
- Set recovery-point and recovery-time objectives.
- Protect database and object backups, and test restoration.
- Define deployment, rollback, migration, incident, access review and secret rotation procedures.
- Keep secrets and unnecessary personal data out of logs.

## 9. Quality and Tooling

**Test layers:** unit, domain, service, API, database, cross-context, cross-language, end-to-end, security, performance, migration, recovery and infrastructure.

**Failure cases:** invalid input, duplicates, unauthorized access, bad state transitions, concurrency, expiry, outages, retries, partial failures and corrupted files.

**Merge gates:** formatting, linting, type checks, tests, contract tests, security and dependency checks, documentation, build and migration validation.

**Release gates:** artifact integrity, supported versions, deployment configuration and rollback readiness.

| Area | Candidate tools |
|---|---|
| Source control | Git, GitHub |
| Packages | uv, pnpm, Cargo |
| Linting | Ruff, ESLint, Clippy, rustfmt |
| Documentation | Markdown, markdownlint-cli2, Vale |
| Local checks | EditorConfig, pre-commit |

## 10. Security and Supply Chain

- Protect credentials, sessions and cookies.
- Validate input, encode output and apply CSRF protection and rate limits.
- Encrypt data in transit and at rest.
- Audit privileged actions.
- Follow the [dependency policy](../architecture/software-licensing-and-dependency-policy.md).
- Use lockfiles, vulnerability scanning, SBOM evaluation and build provenance.
- Trace artifacts to source and protect release credentials.

## 11. Performance and Resilience

Base targets on approved requirements and representative workloads. Optimize queries and resources before adding infrastructure.

Define behavior for process, database, storage, broker, network, provider and deployment failures without duplicating or corrupting outcomes.

**Deferred unless approved:** Kubernetes, default microservices, service mesh, distributed search, multiple brokers, multi-region active-active, streaming platforms and per-domain databases.

## 12. Delivery Sequence

| Stage | Outcome |
|---|---|
| Repository foundations | Engineering baseline |
| Architecture validation | Validated boundaries and contracts |
| Application foundation | Reproducible application environment |
| Infrastructure foundation | Repeatable provisioning |
| Platform capabilities | Operationally controlled platform |
| Specialized systems | Tested Rust components |
| Production readiness | Verified security, performance and recovery |

Stages may overlap within approved milestones. None bypasses architecture validation.

## 13. Open Decisions

- [ ] Approve the proposed frontend and backend frameworks
- [ ] Set runtime versions and upgrade policy
- [ ] Define Rust packaging, data access and API versioning
- [ ] Choose the schema strategy and file retention rules
- [ ] Decide on initial Redis, Celery and broker needs
- [ ] Define event delivery and authorization boundaries
- [ ] Select identity, email, storage and hosting providers, and jurisdiction
- [ ] Approve interoperability standards
- [ ] Choose IaC, secrets, monitoring and CI/CD tooling
- [ ] Choose scanning, accessibility and performance tools
- [ ] Set availability, performance and recovery targets

## 14. Approval and Implementation Gate

**Approval requires** agreed technology and data direction, defined security, quality and operational responsibilities, understood costs and team capability, ADRs, and owners for open decisions.

**Before implementation:**

1. Approve the relevant selections and record ADRs.
2. Set versions, environments and quality gates.
3. Validate domain, language and persistence boundaries.
4. Define security, deployment and recovery controls.
5. Confirm the work is in an approved milestone.

Significant changes need impact review and an ADR.
