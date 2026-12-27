# EngHub

A platform for learning, practising, verifying and applying engineering, technology and applied skills.

## Status

**Phase:** product, architecture and engineering foundation review. The repository is documentation-focused; no application implementation is approved yet.

Documents marked *Draft for review* are proposals, not approved baselines.

## Product Pillars

Five equally important pillars, supported by shared platform services:

| Pillar | Scope |
|---|---|
| Education and Learning | Pathways, courses, labs, simulations, projects, progress tracking |
| Competency Verification | Frameworks, assessments, evidence, independent review, credentials |
| Professional Growth | Profiles, portfolios, mentorship, networking, career development |
| Economic Participation | Employment, freelance work, products, consulting, grants, entrepreneurship |
| Community and Knowledge | Discussion, collaboration, research, events, knowledge sharing |

See [Product Vision](docs/product/product-vision.md) for the canonical definition.

## Core Requirements

- Keep these distinct: knowledge acquired, skills practised, work completed, competency demonstrated, competency independently verified, and qualifications issued by authorized bodies.
- Each discipline defines its own pathways, assessments, evidence, professional standards and safety constraints.
- Regulated disciplines enforce supervision, authorization and licensing requirements.
- Economic participation is transparent, consent-based and safeguarded. Financial and regulated services need separate product, legal and operational decisions.

The initial set of disciplines is **unresolved** and will be defined in [Product Scope](docs/product/scope.md).

## Technical Direction

**Established**

- Apache-2.0 default license for eligible software, with DCO 1.1 and no CLA ([ADR-LIC-001](docs/decisions/ADR-LIC-001-software-licensing.md)).

**Planned (pending approval)**

- Modular monolith with explicit domain ownership; no initial microservices.
- Python for the core application; Rust only where it has measurable value.
- TypeScript, React and Next.js frontend.
- PostgreSQL, S3-compatible object storage, REST with OpenAPI.

**Unresolved**

- Django and Django REST Framework.
- Container and infrastructure-as-code approach.
- Observability tooling (OpenTelemetry-compatible).

See [System Architecture](docs/architecture/system-architecture.md) and [Technology Stack](docs/engineering/technology-stack.md).

## Roadmap

| Milestone | Objective |
|---|---|
| 00 | Repository initialization |
| 01 | Product requirements and scope |
| 02 | System architecture and domain boundaries |
| 03 | Technology stack and engineering standards |
| 04 | Repository structure and tooling |
| 05 | Architecture validation and foundational tests |
| 06 | Application foundation |
| 07+ | Incremental capabilities |

Each milestone needs defined scope, dependencies, acceptance criteria, validation and a recorded review outcome.

## Documentation

Start with the [Documentation Index](docs/README.md).

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), [Engineering Standards](docs/engineering/engineering-standards.md) and the [Licensing and Dependency Policy](docs/architecture/software-licensing-and-dependency-policy.md). Keep changes within the approved milestone and include tests, documentation and validation evidence.
