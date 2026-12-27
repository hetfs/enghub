EngHub Documentation

This directory contains the product, architecture, engineering, governance, and roadmap documentation for EngHub.

Use this page as the entry point to the documentation set. The repository root "README" (../README.md) provides the project overview and high-level development milestones. This index identifies the purpose and current location of each maintained document.

Documentation Principles

EngHub documentation follows these principles:

- One source of truth: Each subject has a canonical document. Other documents should link to it rather than duplicate its requirements or decisions.
- Explicit status: Proposed, draft, accepted, and superseded material must be distinguishable.
- Traceability: Requirements, architecture, decisions, implementation work, and verification should be linked where applicable.
- Progressive development: Documentation should reflect the current approved milestone and avoid presenting future plans as implemented capabilities.
- Clear authority: Architecture Decision Records (ADRs) record decisions. Policies define operational requirements. Specifications describe proposed or approved designs within their stated scope.

Product

Product documents define what EngHub is intended to deliver, whom it serves, how participants use the platform, and the boundaries of the product.

Document| Purpose
"Product Vision" (product/product-vision.md)| Canonical product vision, strategic direction, product pillars, and non-goals.
"Product Requirements" (product/product-requirements.md)| Functional and non-functional requirements, user needs, acceptance criteria, and constraints.
"Product Scope" (product/scope.md)| Initial release boundaries, inclusions, exclusions, and prioritization.
"User Personas" (product/user-personas.md)| User groups, needs, goals, motivations, and relevant constraints.
"User Journeys" (product/user-journeys.md)| End-to-end participant journeys and interactions across EngHub's product pillars.
"Success Metrics" (product/success-metrics.md)| Product outcomes, measurement definitions, and indicators of progress.
"Economic Participation" (product/economic-participation.md)| Economic participation model, opportunity categories, commercial boundaries, and related product requirements.

Architecture

Architecture documents define the system structure, domain boundaries, and cross-cutting architectural policies.

Document| Purpose
"System Architecture" (architecture/system-architecture.md)| System context, logical architecture, module boundaries, workflows, and cross-cutting concerns.
"Domain Model" (architecture/domain-model.md)| Domain concepts, responsibilities, relationships, and invariants.
"Software Licensing and Dependency Policy" (architecture/software-licensing-and-dependency-policy.md)| Operational requirements for software licensing, copyright notices, third-party materials, and dependencies.

Engineering

Engineering documents define the technology direction, engineering expectations, repository organization, and validation approach.

Document| Purpose
"Technology Stack" (engineering/technology-stack.md)| Technology choices, decision status, rationale, and unresolved selections.
"Engineering Standards" (engineering/engineering-standards.md)| Engineering practices, quality expectations, security requirements, and implementation controls.
"Repository Structure and Tooling" (engineering/repository-structure-and-tooling.md)| Repository organization, development tooling, and repository-level quality foundations.
"Architecture Validation and Foundational Tests" (engineering/architecture-validation-and-foundational-tests.md)| Validation strategy and foundational tests for architecture and repository foundations.

Architecture Decision Records

ADRs capture decisions, their context, considered alternatives, and consequences. An ADR is not a substitute for the policy or specification that defines how an accepted decision is applied.

ADR| Status| Decision
"ADR-LIC-001: EngHub Software Licensing" (decisions/ADR-LIC-001-software-licensing.md)| Accepted| Apache-2.0 is the default license for eligible original EngHub software. The contribution model uses DCO 1.1; a CLA is not required.
"ADR-TECH-001: EngHub Language Architecture" (decisions/ADR-TECH-001-language-architecture.md)| Accepted| Python owns the core modular-monolith application and domain workflows. Rust is reserved for specialized components when measurable requirements justify its use.

Roadmap

The roadmap documents define the development sequence, milestone scope, deliverables, acceptance criteria, and progress.

Document| Purpose
"Roadmap Overview" (roadmap/README.md)| Roadmap principles, milestone sequence, status definitions, and development progression.
"M00: Repository Initialization" (roadmap/M00-repository-initialization.md)| Repository initialization scope, deliverables, verification requirements, and milestone exit criteria.

The repository root "README" (../README.md#development-roadmap) also provides the high-level milestone sequence. The roadmap documents provide more detailed milestone-level guidance.

Milestone statuses must reflect verified repository evidence. A documented plan or acceptance criterion does not, by itself, establish that implementation or completion has occurred.

Recommended Reading Order

For contributors and reviewers who are new to EngHub:

1. "Project overview" (../README.md)
2. "Product Vision" (product/product-vision.md)
3. "Product Scope" (product/scope.md)
4. "Product Requirements" (product/product-requirements.md)
5. "User Personas" (product/user-personas.md)
6. "User Journeys" (product/user-journeys.md)
7. "System Architecture" (architecture/system-architecture.md)
8. "Domain Model" (architecture/domain-model.md)
9. "Technology Stack" (engineering/technology-stack.md)
10. "Engineering Standards" (engineering/engineering-standards.md)
11. "Repository Structure and Tooling" (engineering/repository-structure-and-tooling.md)
12. "Contribution Guidelines" (../CONTRIBUTING.md)

Read the relevant ADR and policy whenever a change affects a recorded decision, licensing, copyright, technology responsibilities, or third-party dependencies.

For milestone-specific work, consult the "Roadmap Overview" (roadmap/README.md) and the relevant milestone document.

Document Governance

- Update this index when documents are added, moved, renamed, or retired.
- Keep document status and approval state in the document itself.
- Do not describe a proposal as an approved decision until the appropriate review has accepted it.
- Do not describe planned directories, workflows, tests, or application components as implemented until they exist and have been verified.
- Keep decisions in ADRs and their operational requirements in the corresponding policies or specifications.
- Preserve links between related requirements, architecture, decisions, roadmap milestones, and validation evidence.
- Verify internal links whenever documents are moved or renamed.

For contribution workflow and repository expectations, see "CONTRIBUTING.md" (../CONTRIBUTING.md).
