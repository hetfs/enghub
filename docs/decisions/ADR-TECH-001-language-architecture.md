
ADR-TECH-001: EngHub Language Architecture

Attribute| Value
Status| Accepted
Decision date| 2026-12-27
Decision owner| HETFS LTD
Project| EngHub
Decision category| Technology architecture

---

1. Context

EngHub requires a maintainable application architecture that supports a broad engineering and applied-skills ecosystem.

The platform includes domain capabilities such as identity, organizations, learning, assessments, competencies, credentials, community, professional development, and administration.

The architecture must support:

- Clear ownership of business capabilities and domain rules.
- Efficient development of the core application.
- Reliable integration between specialized components.
- Maintainable APIs and internal contracts.
- Secure data access and predictable transaction boundaries.
- Performance-sensitive workloads where evidence justifies specialized implementation.
- Operational simplicity across development, testing, deployment, and maintenance.

Using multiple languages introduces additional build, testing, integration, security, and operational costs. Each language must therefore have a defined responsibility.

2. Decision

EngHub adopts a deliberate Python and Rust architecture.

Python owns the core application and business domain. Rust supports specialized components when measurable technical requirements justify its use.

Technology| Responsibility| Decision
Python| Core modular monolith, domain workflows, APIs, administration, and ordinary application processing| Accepted
Django| Core application framework| Accepted direction
Django REST Framework| Core API implementation| Accepted direction
Rust| Specialized performance-sensitive, systems-level, or resource-intensive components| Accepted conditionally
TypeScript, React, Next.js| Frontend application| Governed separately by the frontend technology decision

The decision establishes language responsibilities. It does not authorize implementation of every proposed framework, library, service, or infrastructure component.

3. Python Ownership

Python is the authoritative implementation language for the EngHub core platform.

Python owns:

- Core modular-monolith application structure.
- Domain and application workflows.
- Business rules and invariants.
- Identity and authorization integration.
- Domain APIs and application administration.
- Ordinary background processing.
- Application-level orchestration.
- Authoritative business transactions and their consistency requirements.

Django provides the core application framework. Django REST Framework provides the intended API framework.

The core application remains the owner of its domain capabilities, business records, authorization decisions, and application workflows.

A specialized Rust component must not become an alternative owner of these responsibilities.

4. Rust Responsibilities

Rust is reserved for specialized components where its performance, memory safety, concurrency, or systems-level capabilities provide measurable value.

Potential use cases include:

- Performance-sensitive engineering computation.
- High-throughput or resource-intensive processing.
- Specialized file, media, or event processing.
- Systems-level integrations.
- Isolated utilities that benefit from Rust's execution and memory characteristics.

These are potential applications, not approved implementation commitments.

4.1 Adoption Criteria

A Rust component requires a documented technical justification before implementation.

The justification must establish:

1. Workload: A specific workload or technical limitation has been identified.
2. Evidence: Profiling, benchmarks, or a representative technical experiment demonstrates a meaningful benefit.
3. Baseline: The existing Python implementation or a reasonable Python alternative has been measured.
4. Trade-offs: Development, integration, testing, deployment, and maintenance costs have been evaluated.
5. Ownership: The component has a clearly defined owner and responsibility.
6. Integration: Its interface and operational failure behavior are documented.
7. Approval: The proposed work is authorized within an approved milestone.

A Rust implementation must not be introduced solely because a workload might become expensive in the future.

If a suitable Python implementation meets the requirements, Python remains the preferred implementation.

4.2 Implementation Forms

A justified Rust component may be implemented as:

- A library integrated with the Python application.
- A separately executed worker.
- A command-line utility.
- An independently deployed component.

The integration form must be selected according to the component's requirements.

A separate process or deployment is not the default. It requires an explicit operational and architectural justification.

5. Language and Domain Boundaries

Language boundaries must preserve domain ownership.

The following rules apply:

- Each business capability has one authoritative owner.
- Python remains authoritative for core EngHub business workflows.
- Rust must not duplicate Python-owned business rules.
- Rust must not bypass application authorization.
- Rust must not directly modify records owned by another domain.
- A language boundary does not automatically create a microservice.
- Shared implementation details must not become public contracts.
- Cross-language communication must use explicit, versioned interfaces.

Rust may perform specialized computation or processing on behalf of a Python-owned workflow. The owning application remains responsible for business decisions and the resulting domain state.

6. Integration Contracts

Every cross-language integration must define:

- Interface ownership.
- Input and output schemas.
- Contract and versioning rules.
- Validation responsibilities.
- Authentication and authorization requirements.
- Error and failure semantics.
- Timeouts and cancellation behavior.
- Retry and idempotency requirements.
- Resource limits.
- Logging, metrics, tracing, and correlation.
- Compatibility and testing requirements.

Supported integration patterns include:

- HTTP APIs.
- Versioned messages.
- Process execution.
- Native library bindings when justified.

The selected pattern must fit the workload and must not weaken module boundaries.

7. Data and Transaction Ownership

PostgreSQL remains the intended primary relational database for EngHub.

The language architecture does not establish a shared database ownership model.

- Domain modules own their authoritative records.
- Python application workflows control core business transactions.
- Rust components receive only the data and permissions required for their responsibilities.
- Rust components must not write directly to Python-owned domain records outside an explicitly defined and approved integration contract.
- Cross-component operations must define consistency, failure, retry, and reconciliation behavior.
- Database access must not be used as a substitute for an explicit integration contract.

A specialized Rust component may own isolated technical data when its approved responsibility requires it. This does not transfer ownership of EngHub business capabilities.

8. Security and Reliability

Both languages must follow the same project-wide security and operational requirements.

Implementations must address:

- Input validation and safe handling of untrusted data.
- Least-privilege access.
- Authentication and authorization at appropriate boundaries.
- Secret handling and configuration.
- Resource limits and failure isolation.
- Structured diagnostics and correlation.
- Dependency and license compliance.
- Testing and release traceability.

Rust's memory-safety properties do not remove the need for application-level security, authorization, validation, or operational controls.

Python's flexibility does not justify bypassing type, contract, or runtime validation.

9. Testing and Quality

Each language must have its own appropriate development and test tooling while sharing project-wide quality expectations.

Python responsibilities include:

- Unit and domain tests.
- Application service tests.
- API and database tests.
- Integration and authorization tests.
- Migration and workflow tests.

Rust responsibilities include, when adopted:

- Unit and integration tests.
- Contract compatibility tests.
- Error and resource-boundary tests.
- Concurrency tests where relevant.
- Performance benchmarks for performance-driven components.
- Formatting and static analysis.

Cross-language components require integration tests that verify their contracts and failure behavior.

Performance claims must be supported by repeatable measurements using representative workloads.

10. Alternatives Considered

10.1 Python Only

Status: Not selected as the exclusive long-term language strategy.

A Python-only implementation would reduce language and integration complexity. However, it would limit the option to introduce specialized Rust components when measurable systems-level or performance requirements justify them.

Python remains the default and authoritative language for the core application.

10.2 Python and Rust Across the Platform

Status: Rejected.

Using both languages throughout the application without clear ownership boundaries would increase complexity, duplicate business rules, and create unnecessary integration costs.

Rust is restricted to justified specialized responsibilities.

10.3 Independent Microservices by Default

Status: Rejected.

Creating independently deployed services for ordinary domain capabilities would introduce network, deployment, observability, security, and data-consistency overhead before those costs are justified.

EngHub retains its modular-monolith architecture. Independent Rust deployments require a separate technical justification.

11. Consequences

11.1 Positive Consequences

- The core application has a clear implementation owner.
- Business rules remain within the Python-owned application.
- Rust can address specialized workloads without restructuring the entire platform.
- Cross-language integrations have explicit ownership and contracts.
- Performance-driven decisions require evidence.
- The architecture avoids unnecessary microservices and duplicated domain logic.

11.2 Trade-offs

- Rust components introduce additional build and testing requirements.
- Cross-language contracts require compatibility management.
- Developers may need to maintain proficiency in both languages.
- Specialized components introduce integration and operational costs.
- Benchmarking and technical experiments require additional planning.

These costs must be justified by the workload being addressed.

12. Implementation Constraints

This ADR does not authorize immediate Rust implementation.

The initial application foundation should validate the architecture through a thin end-to-end Python application slice.

Rust implementation remains deferred until:

- A concrete workload has been identified.
- A measurable limitation or requirement exists.
- A representative benchmark or technical experiment supports adoption.
- The component boundary and integration contract have been reviewed.
- The work has been authorized within an approved milestone.

The initial application foundation must not introduce Redis, Celery, a message broker, or independently deployed Rust services merely to demonstrate the language architecture.

These technologies require separate evidence and approval.

13. Governance and Change Control

This ADR establishes the language ownership model.

Changes to the following require a reviewed and recorded architectural decision:

- The authoritative language for core business workflows.
- Python and Rust ownership boundaries.
- Cross-language integration patterns that affect architectural boundaries.
- Introduction of independently deployed Rust components.
- Transfer of domain ownership between languages.

Implementation details that do not change these boundaries may be governed through the Technology Stack and Engineering Standards.

14. References

- "System Architecture" (../architecture/system-architecture.md)
- "Domain Model" (../architecture/domain-model.md)
- "Technology Stack" (../engineering/technology-stack.md)
- "Engineering Standards" (../engineering/engineering-standards.md)
- "Architecture Validation and Foundational Tests" (../engineering/architecture-validation-and-foundational-tests.md)

---

15. Approval Record

Attribute| Value
Decision| Accepted
Decision owner| HETFS LTD
Decision date| 2026-12-27
Core application language| Python
Core application framework| Django
API framework direction| Django REST Framework
Specialized language| Rust, conditional on measurable justification
Application architecture| Modular monolith
Rust implementation| Deferred until justified and approved

This ADR is the authoritative record of EngHub's Python and Rust language responsibilities. It does not approve individual Rust components, deployment models, or additional infrastructure.
