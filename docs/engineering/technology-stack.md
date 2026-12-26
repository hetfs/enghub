EngHub Technology Stack

Document version: 1.0.0
Document status: Draft for review
Approval status: Pending
Document owner: EngHub Architecture Team
Document type: Technology architecture
Repository: "hetfs/enghub"
Target path: "docs/engineering/technology-stack.md"
Last updated: 2026-12-26

---

1. Introduction

1.1 Purpose

This document defines the proposed technology stack for EngHub.

It establishes the technologies, tools, infrastructure capabilities, and technical selection criteria required to build, test, deploy, secure, and operate the platform.

The document translates the approved architectural direction into an actionable technology baseline.

It addresses:

- Frontend and user interface technologies.
- Backend application technologies.
- Database and persistence.
- File and object storage.
- Authentication and authorization integration.
- API design and interoperability.
- Background processing and event handling.
- Search and discovery.
- Testing and quality assurance.
- Development tooling and automation.
- Deployment and infrastructure.
- Observability and operational support.
- Technology governance and lifecycle management.

1.2 Scope

This document defines a proposed technology baseline.

It does not authorize implementation, establish final vendor contracts, or approve infrastructure expenditure.

All proposed selections remain subject to technical evaluation and explicit approval.

1.3 Relationship to other documents

Document| Responsibility
"docs/product/product-vision.md"| Defines the product direction and long-term capabilities.
"docs/product/product-requirements.md"| Defines functional and non-functional requirements.
"docs/product/scope.md"| Defines initial release boundaries.
"docs/architecture/system-architecture.md"| Defines the system architecture.
"docs/architecture/domain-model.md"| Defines bounded contexts and domain responsibilities.
"docs/engineering/technology-stack.md"| Defines technology selection and technical platform direction.
"docs/engineering/engineering-standards.md"| Will define implementation conventions and engineering practices.
"docs/decisions/"| Records significant architecture and technology decisions.

---

2. Technology Selection Principles

Technology selection must support EngHub's product requirements and architectural direction rather than dictate them.

2.1 Selection principles

1. Architectural alignment: Technologies must support a modular monolith and explicit domain boundaries.
2. Maintainability: Prefer mature ecosystems, understandable implementations, and predictable upgrades.
3. Security: Support secure authentication, authorization, data protection, and auditability.
4. Scalability: Support progressive growth without requiring premature infrastructure complexity.
5. Interoperability: Prefer established protocols and standards.
6. Developer productivity: Provide efficient development, testing, debugging, and documentation workflows.
7. Operational simplicity: Avoid infrastructure that creates unnecessary maintenance responsibilities.
8. Portability: Avoid unnecessary dependence on a single infrastructure provider.
9. Community and ecosystem: Prefer technologies with active maintenance, reliable documentation, and established adoption.
10. Total cost of ownership: Evaluate licensing, hosting, maintenance, training, and operational costs.

2.2 Technology evaluation criteria

Every significant technology selection should be evaluated against:

Criterion| Evaluation question
Functional fit| Does it support the required platform capabilities?
Architectural fit| Does it preserve the intended architecture and domain boundaries?
Security| Does it provide suitable security controls and integration capabilities?
Reliability| Is it sufficiently mature and dependable?
Performance| Can it meet expected workload requirements?
Scalability| Can it grow without disproportionate complexity?
Maintainability| Can the team maintain and upgrade it effectively?
Ecosystem| Are suitable libraries, integrations, and expertise available?
Portability| Can the technology operate across supported environments?
Cost| Is its total ownership cost acceptable?
Vendor risk| Does it introduce unacceptable provider dependency?
Operational burden| Can the team operate it reliably?

Technology decisions should be documented with evidence rather than popularity or personal preference alone.

---

3. Proposed Technology Stack

3.1 Stack overview

The following table establishes the initial candidate baseline.

Layer| Proposed technology| Decision status
Frontend language| TypeScript| Proposed
Frontend framework| React with Next.js| Proposed
Backend language| Python| Proposed
Backend framework| Django| Proposed
API framework| Django REST Framework| Proposed
Relational database| PostgreSQL| Proposed by system architecture
Database access| Django ORM| Proposed
Database migrations| Django migrations| Proposed
API documentation| OpenAPI| Proposed
Binary storage| S3-compatible object storage| Architectural direction established; provider pending
Initial search| PostgreSQL full-text search and trigram indexes| Proposed
Cache| Redis, when justified| Conditional
Background processing| Celery with a suitable broker| Conditional
Frontend testing| Vitest and Playwright| Proposed
Backend testing| pytest and Django testing utilities| Proposed
Containerization| Docker| Proposed
CI/CD| GitHub Actions| Candidate
Observability| OpenTelemetry-compatible instrumentation| Proposed
Deployment| Container-based deployment| Proposed
Infrastructure provisioning| Infrastructure as Code| Required direction; tool pending

This is a candidate stack, not an approved implementation specification.

3.2 Recommended initial direction

The proposed application stack is:

- Frontend: TypeScript, React, and Next.js.
- Backend: Python, Django, and Django REST Framework.
- Persistence: PostgreSQL.
- File storage: S3-compatible object storage.
- API contract: REST with OpenAPI documentation.
- Search: PostgreSQL-native search initially.
- Deployment: Container-based application deployment.

The backend should remain a single modular application initially. The frontend and backend may have separate deployment artifacts without turning the backend domain modules into independent microservices.

The selection must be validated against the team's capabilities, expected workload, hosting constraints, and non-functional requirements.

---

4. Frontend Technology

4.1 Requirements

The frontend must support:

- Responsive desktop and mobile experiences.
- Accessible user interfaces.
- Authentication and session-aware navigation.
- Role- and permission-aware interactions.
- Educational content presentation.
- Interactive learning experiences.
- Assessment and evidence submission.
- Professional profiles and portfolios.
- Community discussions and knowledge discovery.
- Opportunity discovery.
- Administrative interfaces.
- Localization readiness.
- Integration with backend APIs.

4.2 Proposed language: TypeScript

TypeScript is proposed for frontend development.

Reasons:

- Static type checking.
- Strong ecosystem integration with React.
- Better maintainability for large application interfaces.
- Shared API contract types generated from OpenAPI.
- Improved editor support and refactoring.
- Reduced reliance on unvalidated data structures.

Runtime validation remains necessary. TypeScript types do not validate untrusted data received from APIs or external systems.

4.3 Proposed framework: React and Next.js

React with Next.js is the proposed frontend foundation.

The selection should be validated against:

- Routing and navigation requirements.
- Server-side rendering needs.
- Authentication integration.
- Accessibility.
- Performance.
- API consumption patterns.
- Deployment constraints.
- Long-term framework maintenance.

Frontend architecture must separate presentation, application state, API communication, and domain-specific user experiences.

The frontend must not become an authority for business rules or authorization decisions.

4.4 Frontend architecture constraints

- Use reusable components for consistent interface behavior.
- Keep domain-specific interfaces organized around product capabilities.
- Avoid embedding business logic in presentation components.
- Validate API responses at trust boundaries.
- Keep authentication and authorization decisions server-controlled.
- Avoid unnecessary global state.
- Support accessible keyboard and screen-reader interaction.
- Provide explicit loading, empty, success, and failure states.
- Avoid exposing private information in client-side state or browser storage.

4.5 Frontend testing

The proposed testing tools are:

Tool| Responsibility
Vitest| Unit and component-level tests.
React Testing Library| User-oriented component tests.
Playwright| Browser-based end-to-end tests.
Accessibility testing tools| Automated accessibility checks.

The final test tooling must be selected after the frontend framework is approved.

---

5. Backend Technology

5.1 Requirements

The backend must support:

- Modular domain boundaries.
- Transactional business operations.
- Authentication and authorization.
- Organization and membership management.
- Content governance and publication.
- Learning delivery.
- Assessment and competency verification.
- Credential management.
- Professional development.
- Economic opportunity workflows.
- Community and knowledge management.
- Notifications.
- Audit and reporting.
- File management.
- Background processing.
- External integrations.

5.2 Proposed language: Python

Python is proposed for backend development.

Evaluation considerations include:

- Mature web application ecosystem.
- Strong database and data-processing support.
- Readable application code.
- Established testing and automation tooling.
- Integration with scientific, engineering, and educational technologies.
- Availability of libraries for external integrations.

The project must establish supported Python versions and upgrade policies before implementation.

5.3 Proposed framework: Django

Django is the proposed backend framework.

Reasons:

- Mature application framework.
- Integrated authentication foundations.
- ORM and database migration support.
- Administrative capabilities.
- Established security practices.
- Suitable application lifecycle and request handling.
- Strong testing ecosystem.

Django's framework capabilities must not replace explicit domain design.

The application must preserve bounded contexts, ownership rules, and domain invariants independently of framework conventions.

5.4 API framework: Django REST Framework

Django REST Framework is proposed for REST API development.

The API layer must provide:

- Explicit serializers and validation.
- Authentication integration.
- Permission enforcement.
- Consistent error responses.
- Pagination and filtering.
- API versioning policy.
- OpenAPI documentation.
- Rate limiting where required.
- Request correlation and audit integration.

API serializers must not become the authoritative location for domain invariants.

5.5 Backend architecture constraints

The backend must follow a modular monolith architecture.

Each bounded context must have:

- A defined ownership boundary.
- Domain-specific application operations.
- Explicit interfaces.
- Controlled persistence access.
- Domain invariants.
- Relevant domain events.
- Unit and integration tests.

The backend must not allow unrestricted cross-context imports or direct writes to another context's private persistence structures.

---

6. Database and Persistence

6.1 Primary database: PostgreSQL

PostgreSQL is the proposed primary relational database.

It is aligned with the system architecture and the platform's transactional domain requirements.

Expected responsibilities include:

- Account and organization records.
- Educational definitions and publication metadata.
- Enrollment and progress.
- Assessment and verification records.
- Credential records.
- Professional profiles.
- Community data.
- Opportunity listings.
- Governance records.
- Audit metadata.
- Notification records.

6.2 Database design principles

- Model data according to domain ownership.
- Use database constraints to reinforce critical invariants.
- Use transactions for operations requiring strong consistency.
- Apply explicit indexing based on query requirements.
- Avoid premature denormalization.
- Preserve historical versions where required.
- Use migrations for schema evolution.
- Protect sensitive data through appropriate access and storage controls.
- Establish backup and recovery procedures before production.

6.3 Domain schema ownership

The physical schema organization remains open.

Possible approaches include:

1. Separate PostgreSQL schemas for bounded contexts.
2. Explicit table ownership within a shared schema.
3. A hybrid approach based on application and operational constraints.

The chosen approach must prevent uncontrolled cross-domain persistence access.

6.4 ORM strategy

Django ORM is proposed for application persistence.

The ORM must not obscure:

- Transaction boundaries.
- Aggregate ownership.
- Query performance.
- Database constraints.
- Migration behavior.
- Data integrity.

Raw SQL may be used where justified by measured performance or database-specific functionality. Such usage must remain reviewed and tested.

6.5 Migration strategy

Database migrations must:

- Be version-controlled.
- Be reviewed.
- Be repeatable.
- Support safe deployment.
- Avoid unnecessary data loss.
- Include data migration tests where applicable.
- Have documented recovery procedures.

Destructive schema changes require an explicit rollout and recovery plan.

---

7. File and Object Storage

7.1 Storage requirements

EngHub must support files such as:

- Course resources.
- Learning materials.
- Assessment submissions.
- Evidence artifacts.
- Project deliverables.
- Portfolio resources.
- Community knowledge resources.
- Credential-related documents.
- Profile media.

7.2 Proposed approach

Use S3-compatible object storage for binary files and media.

PostgreSQL should store file metadata and storage references rather than large binary objects by default.

7.3 Storage constraints

- Every file must have an identifiable owner or owning context.
- File access must be authorization-controlled.
- Storage keys must not be treated as public access permissions.
- File validation must occur before controlled availability.
- File size and type restrictions must be enforced.
- Upload and download operations must be observable.
- Temporary access links must be scoped and expire.
- Retention and deletion must follow approved policies.
- Malware scanning requirements must be evaluated.
- File integrity checks must not be presented as proof of authorship.

7.4 Provider selection

The object storage provider remains undecided.

Selection must consider:

- S3 API compatibility.
- Ghana and West Africa access performance.
- Data residency and jurisdiction.
- Availability and durability.
- Encryption.
- Access control.
- Lifecycle management.
- Backup and recovery.
- Egress and storage costs.
- Provider portability.

---

8. API and Integration Technologies

8.1 API style

REST is the proposed initial API style.

It provides a widely supported integration model for:

- Web applications.
- Mobile applications.
- External educational systems.
- Organizational integrations.
- Future third-party clients.

GraphQL is not required for the initial release. It should only be considered when concrete client requirements justify its additional complexity.

8.2 API contracts

OpenAPI is proposed for API specification and documentation.

API contracts must define:

- Resource identifiers.
- Request and response schemas.
- Validation rules.
- Authentication requirements.
- Authorization expectations.
- Error structures.
- Pagination.
- Filtering.
- Versioning.
- Rate limits where applicable.

API documentation must remain consistent with implemented behavior.

8.3 API versioning

The API versioning strategy must support controlled evolution.

Breaking changes require an explicit migration and deprecation policy.

Internal application interfaces should not be treated as public API contracts unless explicitly designated.

8.4 External interoperability

Potential integration standards include:

- OpenID Connect and OAuth 2.0 for identity federation and authorization integration.
- OpenAPI for API contracts.
- Open Badges 3.0 for interoperable achievement credentials.
- W3C Verifiable Credentials Data Model 2.0 for verifiable credential representations.
- LTI standards for future educational platform integration where justified.

Standards adoption requires individual compatibility and implementation decisions.

---

9. Authentication and Authorization

9.1 Identity requirements

The platform must support:

- Secure account authentication.
- Session management.
- Account recovery.
- Authentication provider integration.
- Multi-factor authentication where required.
- Secure session revocation.
- Appropriate protection against automated abuse.

9.2 Authorization requirements

Authorization must support:

- Role-based access control.
- Resource-specific permissions.
- Organization-scoped permissions.
- Contextual access policies.
- Ownership checks.
- Delegated authority.
- Assessor qualification and scope checks.
- Administrative separation of duties.

9.3 Identity provider decision

The external identity provider strategy remains undecided.

The evaluation must consider:

- Standards support.
- Account lifecycle control.
- Multi-factor authentication.
- Social and institutional identity integration.
- Account linking.
- Recovery workflows.
- Security and audit capabilities.
- Hosting and data residency.
- Cost and operational responsibility.

The identity provider must not become the owner of EngHub's professional, learning, organizational, or competency domain records.

---

10. Search and Discovery

10.1 Initial search approach

PostgreSQL full-text search and trigram indexes are proposed for the initial release.

This approach should be evaluated against actual search requirements and expected data volume.

10.2 Search responsibilities

Search must support discovery across:

- Courses and learning paths.
- Educational resources.
- Competency frameworks.
- Professional profiles.
- Portfolios.
- Communities and discussions.
- Knowledge resources.
- Opportunities.
- Organizations.

10.3 Search constraints

- Search results must respect authorization.
- Search projections must not become authoritative records.
- Private information must not appear in snippets or filters.
- Index updates must be recoverable.
- Search must handle stale projections safely.
- Ranking must not be confused with eligibility or verification.

10.4 Dedicated search engine

OpenSearch or Elasticsearch may be evaluated later.

Adoption requires evidence of a limitation in the initial search approach, such as:

- Measured query latency.
- Search relevance limitations.
- Indexing throughput requirements.
- Complex filtering needs.
- Operational scale.

A dedicated search platform is not an initial architectural requirement.

---

11. Caching and Background Processing

11.1 Caching

Redis is a candidate for caching and transient coordination.

It should only be introduced when justified by specific requirements.

Potential uses include:

- Frequently accessed derived data.
- Rate limiting.
- Short-lived application state.
- Background task coordination.
- Temporary coordination mechanisms.

Redis must not become the authoritative store for business records.

Cache invalidation and consistency behavior must be explicitly defined.

11.2 Background processing

Some workflows should not execute entirely within synchronous HTTP requests.

Potential candidates include:

- Email delivery.
- Notification processing.
- File validation.
- Media processing.
- Search indexing.
- Report generation.
- Long-running imports.
- Scheduled lifecycle transitions.

11.3 Proposed task processing

Celery is a candidate background task framework.

Redis or another supported broker may be evaluated as its message transport.

The final selection must consider reliability, retries, task observability, scheduling, deployment complexity, and operational cost.

11.4 Processing constraints

- Background tasks must be idempotent where practical.
- Retries must have explicit limits and backoff policies.
- Failed tasks must be observable.
- Long-running tasks must expose meaningful state.
- Duplicate delivery must not create duplicate business outcomes.
- Business transactions must not depend on unreliable external side effects.
- Durable event publication must use an appropriate transactional mechanism.

---

12. Testing and Quality Assurance

12.1 Testing principles

Testing must validate domain behavior, integration boundaries, security, reliability, and user experience.

Testing must go beyond successful inputs.

It must include:

- Missing values.
- Invalid inputs.
- Duplicate requests.
- Unauthorized access.
- Unexpected state transitions.
- Concurrent operations.
- Expired records.
- Failed integrations.
- Retry behavior.
- Data integrity.
- Regression scenarios.

12.2 Proposed testing tools

Area| Candidate tool
Backend unit tests| pytest
Backend integration tests| pytest with Django testing utilities
Frontend unit tests| Vitest
Component tests| React Testing Library
End-to-end tests| Playwright
API contract validation| OpenAPI-based tooling
Security testing| Dedicated static and dynamic security tools
Performance testing| A suitable load-testing tool selected during engineering planning

12.3 Required test layers

1. Unit tests.
2. Domain invariant tests.
3. Application service tests.
4. API tests.
5. Database integration tests.
6. Cross-context integration tests.
7. End-to-end tests.
8. Security tests.
9. Performance tests.
10. Migration and recovery tests.

12.4 Quality gates

Changes must pass the required checks before merge.

The final gate definitions will be established in the engineering standards document.

They should include:

- Formatting.
- Linting.
- Static analysis.
- Type checking.
- Unit tests.
- Integration tests.
- Security checks.
- Dependency checks.
- Documentation validation.
- Build verification.

---

13. Development Environment and Tooling

13.1 Development environment requirements

The development environment must support:

- Reproducible setup.
- Local application execution.
- Database development.
- Automated testing.
- Debugging.
- Dependency management.
- Configuration management.
- Documentation authoring.
- Container-based development where useful.

13.2 Proposed tools

Area| Candidate
Version control| Git
Source hosting| GitHub
CI/CD| GitHub Actions
Containers| Docker
Container composition| Docker Compose
Python dependency management| uv or another approved Python package manager
JavaScript package management| pnpm
API documentation| OpenAPI
Editor configuration| EditorConfig
Documentation| Markdown
Markdown linting| markdownlint-cli2
Documentation style| Vale
Pre-commit validation| pre-commit or an equivalent controlled workflow

These tools require compatibility evaluation and final approval.

13.3 Configuration management

- Configuration must be externalized from application code.
- Secrets must never be committed to source control.
- Environment-specific configuration must be explicit.
- Development, testing, staging, and production must be separated.
- Configuration validation must fail clearly when required values are missing.
- Defaults must not silently weaken production security.

---

14. Deployment and Infrastructure

14.1 Deployment architecture

The initial deployment should support:

- A frontend application.
- A modular backend application.
- PostgreSQL.
- Object storage.
- Optional background workers.
- Optional cache and message broker.
- External identity and notification integrations.

These are logical deployment units. They do not imply microservices.

14.2 Containerization

Docker is proposed for packaging application components.

Containers should provide:

- Reproducible builds.
- Explicit runtime configuration.
- Health checks.
- Predictable startup and shutdown.
- Controlled dependency versions.
- Non-root execution where supported.
- Minimal production images.

14.3 Infrastructure as Code

Infrastructure must be reproducible and reviewable.

The provisioning technology remains undecided.

Candidates may include Terraform, OpenTofu, or provider-native infrastructure tooling.

Selection must consider:

- Provider support.
- State management.
- Portability.
- Team capability.
- Security.
- Cost.
- Operational complexity.

14.4 Environments

The platform should define separate environments for:

1. Local development.
2. Automated testing.
3. Staging.
4. Production.

Each environment must have controlled configuration, secrets, data access, external integrations, and deployment permissions.

14.5 Hosting provider

The hosting provider remains undecided.

Evaluation must consider:

- Geographic performance.
- Reliability.
- Data residency.
- Regulatory obligations.
- Managed PostgreSQL availability.
- Object storage availability.
- Backup and recovery.
- Security controls.
- Monitoring capabilities.
- Pricing and egress.
- Operational support.

The final choice must reflect the initial deployment jurisdiction and support model.

---

15. Observability and Operations

15.1 Requirements

The platform must provide:

- Structured application logs.
- Metrics.
- Distributed tracing where appropriate.
- Error reporting.
- Health checks.
- Background task monitoring.
- Database health monitoring.
- Storage health monitoring.
- Security event monitoring.
- Operational alerts.

15.2 Proposed direction

Use OpenTelemetry-compatible instrumentation to avoid unnecessary coupling to one observability vendor.

The monitoring and visualization stack remains undecided.

15.3 Operational constraints

- Logs must not expose passwords, tokens, or unnecessary personal information.
- Metrics must support service and business health evaluation.
- Alerts must have defined owners and response expectations.
- Failed background processing must be visible.
- Backup jobs must be monitored.
- Recovery procedures must be tested.
- Operational changes must be traceable.

---

16. Security and Dependency Management

16.1 Application security

The technology stack must support:

- Secure password handling.
- Session protection.
- Input validation.
- Output encoding.
- CSRF protection where applicable.
- Secure cookie configuration.
- Rate limiting.
- Authorization enforcement.
- File upload validation.
- Secure secret handling.
- Audit logging.
- Encryption in transit.
- Appropriate encryption at rest.

16.2 Dependency management

Dependencies must be:

- Explicitly declared.
- Version-controlled.
- Reviewed before adoption.
- Updated through controlled processes.
- Scanned for known vulnerabilities.
- Removed when no longer required.

16.3 Software supply chain

The engineering process should establish:

- Dependency lockfiles.
- Reproducible builds where practical.
- Software composition analysis.
- Build artifact provenance.
- Controlled release permissions.
- Dependency update policies.
- Security vulnerability response procedures.

---

17. Performance and Scalability

17.1 Performance principles

Performance targets must be based on approved non-functional requirements and measurable workloads.

The technology stack must support:

- Efficient database access.
- Pagination.
- Query optimization.
- Appropriate indexing.
- Controlled background processing.
- Resource limits.
- Performance monitoring.

17.2 Scaling strategy

The initial approach should favor:

1. Correct domain boundaries.
2. Efficient application and database queries.
3. Appropriate indexing.
4. Controlled caching.
5. Background processing for long-running operations.
6. Horizontal application scaling when justified.
7. Dedicated infrastructure only when measurements support it.

17.3 Service extraction

Microservices are not an initial requirement.

A domain may be extracted into an independent service only when demonstrated operational, scaling, deployment, security, or organizational requirements justify the change.

---

18. Technology Decision Register

The following register tracks proposed selections and unresolved choices.

ID| Area| Proposed decision| Status
TECH-001| Frontend language| TypeScript| Proposed
TECH-002| Frontend framework| React and Next.js| Proposed
TECH-003| Backend language| Python| Proposed
TECH-004| Backend framework| Django| Proposed
TECH-005| API framework| Django REST Framework| Proposed
TECH-006| Relational database| PostgreSQL| Proposed by architecture
TECH-007| ORM| Django ORM| Proposed
TECH-008| API contract| OpenAPI| Proposed
TECH-009| Object storage| S3-compatible storage| Direction established; provider pending
TECH-010| Search| PostgreSQL full-text and trigram search| Proposed
TECH-011| Cache| Redis| Conditional
TECH-012| Background tasks| Celery| Conditional
TECH-013| Frontend testing| Vitest and Playwright| Proposed
TECH-014| Backend testing| pytest| Proposed
TECH-015| Containerization| Docker| Proposed
TECH-016| CI/CD| GitHub Actions| Candidate
TECH-017| Observability| OpenTelemetry-compatible tooling| Proposed
TECH-018| Hosting provider| To be evaluated| Open
TECH-019| Identity provider| To be evaluated| Open
TECH-020| Infrastructure as Code| To be evaluated| Open
TECH-021| Database schema strategy| To be evaluated| Open
TECH-022| Message broker| To be evaluated| Conditional
TECH-023| Email provider| To be evaluated| Open
TECH-024| Monitoring backend| To be evaluated| Open

A proposed decision becomes approved only after its evaluation and approval requirements have been satisfied.

---

19. Risks and Mitigations

Risk| Potential impact| Mitigation
Premature technology selection| Rework and unnecessary complexity| Validate against requirements and document decisions.
Framework-driven domain design| Weak domain boundaries| Keep domain rules independent of framework conventions.
Excessive infrastructure| High operational cost| Introduce components only when justified.
Provider lock-in| Reduced portability| Prefer standards and documented migration strategies.
Uncontrolled dependencies| Security and maintenance risks| Establish dependency review and update policies.
Inadequate testing| Production defects| Require layered testing and quality gates.
Unclear data ownership| Data inconsistency| Enforce bounded-context persistence ownership.
Weak operational readiness| Difficult incident recovery| Establish monitoring, backup, and recovery procedures.
Unmeasured performance assumptions| Poor user experience| Define workload-based performance targets.
Unsupported technology versions| Security and compatibility risks| Establish version support and upgrade policies.

---

20. Approval and Validation Criteria

This document is ready for approval when:

1. The proposed frontend and backend technologies have been evaluated.
2. The selected technologies support the modular monolith architecture.
3. Database and storage decisions align with domain ownership.
4. Authentication and authorization integration requirements are clear.
5. API and interoperability standards are agreed.
6. Testing tools and quality gates are defined.
7. Deployment and hosting constraints are understood.
8. Security and dependency management requirements are documented.
9. Operational ownership and monitoring expectations are clear.
10. Significant technology decisions have corresponding ADRs.
11. Initial release requirements can be implemented using the approved stack.
12. The team can operate and maintain the selected technologies.

---

21. Implementation Gate

No application implementation should begin solely because technologies appear in this document.

Before implementation:

- Proposed selections must be reviewed and approved.
- Required architecture decisions must be recorded.
- Supported runtime versions must be defined.
- Development and testing environments must be established.
- Dependency management must be configured.
- Database migration strategy must be validated.
- Security requirements must be translated into engineering controls.
- Deployment and recovery requirements must be documented.

The next engineering milestone should establish the detailed engineering standards and repository-level quality gates.

---

22. Open Decisions

The following questions require resolution:

1. Is the proposed React/Next.js and Python/Django combination acceptable?
2. Which external identity provider or authentication strategy should be adopted?
3. Which hosting provider and initial deployment jurisdiction should be selected?
4. Which S3-compatible object storage provider should be used?
5. Should bounded contexts use separate PostgreSQL schemas?
6. Is Redis required for the initial release?
7. Is Celery required initially, or can background processing begin with a simpler approach?
8. Which infrastructure-as-code tool should be adopted?
9. Which email delivery provider should be used?
10. What observability platform can the team reliably operate?
11. What initial workload and performance targets should guide infrastructure sizing?
12. What runtime and dependency support policy should govern upgrades?

These decisions must be resolved before the affected implementation work begins.

---

23. Document Control

Attribute| Value
Document owner| EngHub Architecture Team
Document status| Draft for review
Document version| 1.0.0
Approval authority| Project owner
Last updated| 2026-12-26
Approval date| Pending

23.1 Change history

Version| Change
1.0.0| Initial technology stack proposal covering application technologies, persistence, integration, testing, deployment, security, and operations.

23.2 Approval requirements

Approval requires:

- Review of proposed technology selections.
- Agreement on the application language and frameworks.
- Agreement on database and storage direction.
- Resolution of hosting and identity-provider constraints.
- Review of operational cost and maintenance responsibilities.
- Confirmation that the stack supports the approved product scope.

End of document.
