# EngHub

A multidisciplinary platform for learning, practising, verifying and applying engineering, technology and applied skills.

## Project Status

**Phase:** product, architecture and engineering foundation review.

The repository is documentation-focused and contains no application source code. Application implementation is not approved.

*Draft for review* documents are proposals. An accepted decision does not authorize implementation outside an approved milestone.

## Product Pillars

The five pillars are strategically equal; delivery priority may differ.

| Pillar | Scope |
|---|---|
| Education and Learning | Pathways, courses, labs, simulations, projects, progress tracking |
| Competency Development and Verification | Frameworks, assessments, evidence, qualified review, credentials |
| Professional Growth | Profiles, portfolios, mentorship, networking, career development |
| Economic Participation | Employment, freelance work, products, consulting, grants, entrepreneurship |
| Community and Knowledge | Discussion, collaboration, research, events, knowledge sharing |

See [Product Vision](docs/product/product-vision.md).

## Core Requirements

- Keep these distinct: knowledge acquired, skills practised, work completed, competency demonstrated, competency independently verified, and qualifications issued by authorized bodies.
- Each discipline defines its pathways, assessments, evidence requirements, professional standards and safety constraints.
- Regulated disciplines enforce supervision, authorization and licensing requirements.
- Economic participation is transparent, consent-based and safeguarded. Regulated services need separate product, legal and operational decisions.
- Shared services support all pillars without merging their domain responsibilities.

The initial disciplines are unresolved. See [Product Scope](docs/product/scope.md).

## Technical Direction

### Accepted

- Modular monolith with explicit domain ownership; microservices are not the default.
- Python for the core application, business workflows, APIs and administration.
- Rust only for justified specialized components, deferred until there is a measured workload, a defined boundary and an approved milestone.
- S3-compatible object storage (provider open).
- Apache-2.0 for eligible original software; DCO 1.1, no CLA.

See [ADR-TECH-001](docs/decisions/ADR-TECH-001-language-architecture.md) and [ADR-LIC-001](docs/decisions/ADR-LIC-001-software-licensing.md).

### Proposed

TypeScript, React, Next.js, Django, Django REST Framework, PostgreSQL (including initial search), REST with OpenAPI, and OpenTelemetry-compatible instrumentation.

### Unresolved

Containers and deployment, infrastructure as code, hosting, identity, cache, task queue, message broker, and monitoring.

The [Technology Stack](docs/engineering/technology-stack.md) register is authoritative. Do not add a dependency until it is approved and within an authorized milestone.

## Roadmap

| Milestone | Objective | Status |
|---|---|---|
| M00 | Repository initialization | Verification Required |
| M01 | Product requirements and scope | Verification Required |
| M02 | System architecture and domain boundaries | Verification Required |
| M03 | Technology stack and engineering standards | Documentation Review Pending |
| M04 | Repository structure and tooling | Approved Scope; Verification Required |
| M05 | Architecture validation and foundational tests | Pending |
| M06 | Application foundation | Not Started |
| M07+ | Incremental product capabilities | Not Started |

Scope approval is not completion. See [Roadmap Overview](docs/roadmap/README.md).

## Documentation

Start with the [Documentation Index](docs/README.md).

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Where applicable, follow [Engineering Standards](docs/engineering/engineering-standards.md), [Repository Structure and Tooling](docs/engineering/repository-structure-and-tooling.md), and the [Licensing and Dependency Policy](docs/architecture/software-licensing-and-dependency-policy.md).

Keep changes within the approved milestone, with tests, documentation and validation evidence. Never describe proposed or unverified work as implemented.
