EngHub Technology Stack

Attribute| Value
Version| 2.1.0
Status| Draft for review
Approval| Pending
Owner| HETFS LTD
Last updated| 2026-12-27

This document defines the technology direction and technology-selection decisions for EngHub.

It does not authorize implementation, vendor contracts, spending, infrastructure provisioning, or production deployment.

1. Technology Principles

EngHub selects technologies according to these principles:

- Give each technology a defined responsibility.
- Preserve domain ownership and architectural boundaries.
- Prefer the simplest solution that satisfies demonstrated requirements.
- Avoid introducing infrastructure before its operational value is established.
- Evaluate licensing, security, interoperability, portability, maintenance, and cost.
- Measure performance before introducing specialized components.
- Record significant technology decisions and their rationale.

The "Engineering Standards" (engineering-standards.md) define implementation, testing, security, quality, and operational requirements.

2. Technology Direction

Area| Technology direction
Frontend| TypeScript, React, Next.js
Core application| Python, Django
API framework| Django REST Framework
Specialized components| Rust, when measurable requirements justify it
Primary database| PostgreSQL
Object storage| S3-compatible storage
API contracts| REST, OpenAPI
Application architecture| Modular monolith
Infrastructure| Infrastructure as Code
Observability| OpenTelemetry-compatible instrumentation

This table establishes the intended direction. Individual selections retain the approval status defined in the decision register.

3. Technology Decision Register

This register is the authoritative source for technology-selection status.

- Accepted: Direction formally accepted. Implementation still requires an approved milestone.
- Proposed: Candidate awaiting approval.
- Conditional: May be adopted only when its stated need is demonstrated.
- Required: The capability is mandatory; its implementation remains to be selected.
- Open: No selection has been made.

ID| Area| Selection or direction| Status
TECH-001| Frontend language| TypeScript| Proposed
TECH-002| Frontend framework| React, Next.js| Proposed
TECH-003| Core language| Python| Accepted
TECH-004| Core framework| Django| Proposed
TECH-005| API framework| Django REST Framework| Proposed
TECH-006| Specialized language| Rust| Accepted, conditional implementation
TECH-007| Primary database| PostgreSQL| Proposed
TECH-008| ORM and migrations| Django ORM and migrations| Proposed
TECH-009| Object storage| S3-compatible storage| Accepted direction; provider open
TECH-010| API contract| REST, OpenAPI| Proposed
TECH-011| Search| PostgreSQL capabilities initially| Proposed
TECH-012| Cache| No initial selection| Open
TECH-013| Background processing| Core application mechanisms initially| Proposed
TECH-014| Task queue| No initial selection| Open
TECH-015| Message broker| No initial selection| Open
TECH-016| Frontend testing tools| To be evaluated| Open
TECH-017| Python testing tools| To be evaluated| Open
TECH-018| Rust testing and quality tools| Standard Rust toolchain, when Rust is adopted| Proposed
TECH-019| Container tooling| Docker and Docker Compose| Proposed
TECH-020| CI platform| To be evaluated| Open
TECH-021| Instrumentation| OpenTelemetry-compatible| Proposed
TECH-022| Hosting provider| To be evaluated| Open
TECH-023| Identity provider| To be evaluated| Open
TECH-024| Infrastructure as Code| OpenTofu candidate; licensing and compatibility review required| Open
TECH-025| Database schema strategy| To be evaluated| Open
TECH-026| Email provider| To be evaluated| Open
TECH-027| Monitoring backend| To be evaluated| Open
TECH-028| Deployment model| Container-based deployment candidate| Proposed
TECH-029| Network and ingress| Controlled ingress and TLS| Required capability
TECH-030| Secrets management| Dedicated secrets-management approach| Required capability
TECH-031| Backup and recovery| Automated backups and verified restoration| Required capability
TECH-032| Environment strategy| Separate local, test, staging, and production environments| Required capability
TECH-033| Runtime and dependency lifecycle| Supported versions and upgrade policy| Required capability

Technology status must be changed through review and approval. A candidate, experiment, or successful local installation does not constitute an accepted selection.

4. Application Technology

4.1 Frontend

The intended frontend direction is TypeScript, React, and Next.js.

The final selection must account for:

- Application routing and rendering requirements.
- Authentication and session integration.
- Accessibility and localization.
- API integration and contract validation.
- Performance and deployment requirements.
- Long-term maintenance and ecosystem compatibility.

The frontend does not own authoritative business rules, domain records, or authorization decisions.

4.2 Core Application

Python owns the EngHub core modular monolith.

Django and Django REST Framework are the proposed framework choices for the application and API layers.

The core application owns:

- Domain and application workflows.
- Business rules and invariants.
- API orchestration.
- Administration.
- Authoritative business transactions.
- Ordinary application and background processing.

4.3 Specialized Components

Rust is reserved for specialized workloads that demonstrate a measurable benefit.

Rust adoption requires a documented workload, representative measurements, an explicit component boundary, an integration contract, and approval within an authorized milestone.

Rust does not become a second owner of Python-managed business capabilities.

The authoritative language responsibilities are defined in "ADR-TECH-001: Language Architecture" (../decisions/ADR-TECH-001-language-architecture.md).

5. Data Technology

5.1 Relational Database

PostgreSQL is the proposed primary relational database.

The application architecture must preserve domain ownership regardless of whether modules use a shared database instance.

The final schema strategy remains open. It must account for:

- Domain ownership.
- Access boundaries.
- Migration ordering.
- Transaction requirements.
- Reporting and derived data.
- Backup and recovery.
- Operational complexity.

5.2 Object Storage

S3-compatible object storage is the accepted direction for file content.

The provider remains open.

PostgreSQL is intended to retain authoritative file metadata and references. Object storage holds file content.

The selected provider must support the application's access-control, lifecycle, retention, integrity, and recovery requirements.

5.3 Search

PostgreSQL's built-in search capabilities are the initial direction.

A dedicated search platform must not be introduced without evidence that PostgreSQL cannot meet the relevant workload or product requirements.

Search results must respect authorization and must not become authoritative sources for eligibility, competency, or access decisions.

6. Background Processing and Messaging

The initial application foundation does not require Redis, Celery, or a separate message broker.

Ordinary application processing should use the simplest mechanism that satisfies the initial workload.

Additional infrastructure requires evidence.

Capability| Initial direction| Adoption condition
Background processing| Core application mechanisms| Introduce a dedicated worker when workload or reliability needs justify it
Task queue| None selected| Demonstrated asynchronous workload and delivery requirements
Cache| None selected| Measured database or application performance requirement
Message broker| None selected| Explicit event-delivery, durability, ordering, or throughput requirements

Redis is not an approved initial dependency.

Valkey may be evaluated if a caching or messaging requirement emerges. Its exact version, license, compatibility, operational requirements, and distribution implications must be reviewed under the "Software Licensing and Dependency Policy" (../architecture/software-licensing-and-dependency-policy.md).

A technology must not be adopted merely because it is commonly used with Django.

7. Infrastructure Technology

Infrastructure architecture and operational requirements must be considered from the beginning.

Implementation and provisioning should grow with validated application requirements.

7.1 Infrastructure as Code

Infrastructure as Code is a required capability.

OpenTofu is a candidate for evaluation. Its licensing, provider compatibility, state management, operational maturity, and maintenance requirements must be reviewed before selection.

Terraform must not be assumed to be an approved choice. Its exact version and license require review under the project's dependency policy.

No IaC tool is approved by this document.

7.2 Containers

Docker and Docker Compose are proposed for local development and reproducible application environments.

Container adoption does not establish Kubernetes or a distributed deployment architecture.

7.3 Environments

The intended environment model separates:

- Local development.
- Automated testing.
- Staging.
- Production.

Each environment must have appropriately separated configuration, credentials, permissions, and data.

Production provisioning remains outside the initial documentation and repository-foundation work.

7.4 Infrastructure Capabilities

The infrastructure design must account for:

- Compute and application runtime.
- Network boundaries and controlled ingress.
- TLS and certificate management.
- Database and object storage.
- Secrets management.
- Logging, metrics, and tracing.
- Backup and restoration.
- Deployment and recovery.
- Environment separation.
- Cost and operational ownership.

These are architectural requirements, not approval to provision every component immediately.

8. CI and Documentation Tooling

The CI platform remains open.

GitHub Actions is a candidate for evaluation, not an approved selection.

After the CI platform is selected, the repository should establish appropriate automated documentation checks, including:

- Markdown linting with "markdownlint-cli2".
- Vale prose and style checks.
- Link validation.
- Docusaurus build validation if Docusaurus is adopted for the documentation site.

Local development tools may include EditorConfig and pre-commit. Their final configuration belongs to the repository tooling documentation.

The "Repository Structure and Tooling" (repository-structure-and-tooling.md) document owns the repository-level tooling design.

9. Initial Validation Sequence

The first application validation should be a thin end-to-end slice.

It should demonstrate:

1. A user can sign in.
2. The authenticated user can create and retrieve one learning record.
3. The application can execute one automated test that verifies the intended behavior.

The slice should validate:

- The application framework and runtime.
- The frontend-to-backend integration.
- Authentication and authorization boundaries.
- Database persistence.
- Domain ownership.
- Application testing and development workflows.

It must not introduce Redis, Celery, a message broker, or a separately deployed Rust component merely to demonstrate architectural completeness.

Further infrastructure and specialized components should be introduced only when the validated application requirements justify them.

10. Deferred Technology

The following are not part of the initial technology baseline:

- Redis or Valkey as a default dependency.
- Celery or another dedicated task queue.
- A separate message broker.
- Kubernetes.
- Service mesh.
- Default microservices.
- Dedicated distributed search infrastructure.
- Multi-region active-active deployment.
- Per-domain databases.
- Independently deployed Rust services without a justified workload.

Deferral does not prohibit future adoption. It requires a documented need, technical evaluation, licensing review, and approval.

11. Open Technology Decisions

The decision register in Section 3 is the authoritative list of technology selections and their status.

Open entries require an owner, evaluation criteria, evidence, and an approval path before they can be resolved.

This document must not maintain a second list of technology decisions.

Engineering practices, testing requirements, security controls, and operational standards remain governed by the "Engineering Standards" (engineering-standards.md).

12. Approval and Change Control

Approval of this document requires:

- Alignment with the accepted system architecture.
- Consistency with the language architecture ADR.
- Licensing and dependency compatibility.
- Clear ownership of unresolved technology decisions.
- An agreed initial application validation scope.
- Defined responsibility for evaluating and approving technology selections.

Approval does not authorize production deployment, spending, vendor contracts, or the adoption of every proposed technology.

Changes to technology ownership, significant architectural boundaries, or major infrastructure decisions require an ADR where appropriate.

Technology status must be updated only after the relevant decision has been reviewed and approved.

13. References

- "System Architecture" (../architecture/system-architecture.md)
- "Domain Model" (../architecture/domain-model.md)
- "Language Architecture ADR" (../decisions/ADR-TECH-001-language-architecture.md)
- "Engineering Standards" (engineering-standards.md)
- "Repository Structure and Tooling" (repository-structure-and-tooling.md)
- "Architecture Validation and Foundational Tests" (architecture-validation-and-foundational-tests.md)
- "Software Licensing and Dependency Policy" (../architecture/software-licensing-and-dependency-policy.md)
- "ADR-LIC-001: Software Licensing" (../decisions/ADR-LIC-001-software-licensing.md)
