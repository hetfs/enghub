EngHub Development Roadmap

Document status: Draft for review
Version: 1.0.0
Last updated: 2026-12-27

---

1. Purpose

This directory contains the detailed development roadmap for EngHub.

It translates the approved product direction, architecture, engineering standards, and repository governance into an incremental sequence of verifiable development milestones.

The roadmap defines:

- Development phases and milestones.
- Objectives and scope boundaries.
- Dependencies and prerequisites.
- Expected deliverables.
- Acceptance criteria and exit conditions.
- Milestone status and completion evidence.
- Dependencies between product, architecture, engineering, and implementation work.

The repository root "README" (../../README.md) retains the high-level project overview and milestone sequence. This directory provides the detailed execution plan.

2. Roadmap Principles

All roadmap planning and execution must follow these principles.

2.1 Incremental delivery

Develop EngHub through clearly defined milestones. Each milestone must establish a verifiable foundation for subsequent work.

2.2 Documentation before implementation

Establish and review the relevant requirements, architecture, technical decisions, and implementation specifications before introducing corresponding application functionality.

2.3 Explicit scope ownership

Each milestone must identify what it owns and what belongs to subsequent milestones. Avoid introducing implementation responsibilities prematurely.

2.4 Verifiable completion

Milestone completion requires evidence that its deliverables and acceptance criteria have been satisfied.

Approval of a milestone's scope does not constitute completion.

2.5 Traceable decisions

Roadmap changes must remain consistent with approved architecture, product requirements, engineering standards, and Architecture Decision Records (ADRs).

2.6 Controlled progression

Do not advance to dependent implementation work while critical prerequisites remain unresolved.

3. Milestone Status Definitions

The following statuses describe the lifecycle of roadmap milestones.

Status| Meaning
Not Started| Work has not begun.
Planned| Scope and intended outcomes have been identified.
In Progress| Milestone activities are actively underway.
In Review| Deliverables are awaiting technical or architectural review.
Blocked| Progress depends on an unresolved issue or prerequisite.
Approved| Scope or deliverables have received the required approval.
Completed| All acceptance criteria have been satisfied and completion evidence has been reviewed.
Deferred| Work has been intentionally postponed.
Superseded| A newer milestone or approved decision replaces the previous direction.

Important: Approved and Completed represent different states. A milestone can have approved scope while its implementation or verification remains incomplete.

4. Development Milestone Register

The following register represents the established high-level development sequence.

ID| Milestone| Objective| Current Assessment
M00| Repository Initialization| Establish the initial repository and project identity.| Verification Required
M01| Product Requirements and Scope| Establish product requirements, target users, and boundaries.| Verification Required
M02| System Architecture and Domain Boundaries| Define the system architecture and domain ownership.| Verification Required
M03| Technology Stack and Engineering Standards| Establish the technology direction and engineering standards.| Documentation Review Pending
M04| Repository Structure and Tooling| Establish repository foundations, documentation, and quality tooling.| Approved Scope; Verification Required
M05| Architecture Validation and Foundational Tests| Validate architectural decisions and repository foundations.| Pending
M06| Application Foundation| Establish the initial application implementation.| Not Started
M07+| Incremental Product Capabilities| Deliver product capabilities through independently verifiable increments.| Not Started

The milestone register must be updated whenever milestone status changes.

Detailed milestone specifications will be maintained as individual documents in this directory.

5. Milestone Execution Requirements

Every detailed milestone specification must include the following sections.

1. Purpose: Why the milestone exists.
2. Objectives: What the milestone must achieve.
3. Prerequisites: Required decisions, approvals, and completed work.
4. Scope: Included responsibilities and deliverables.
5. Out of Scope: Explicit exclusions.
6. Implementation Plan: Ordered activities and dependencies.
7. Deliverables: Expected documents, configurations, code, or other outputs.
8. Acceptance Criteria: Conditions required for acceptance.
9. Verification: Tests, reviews, and evidence required.
10. Exit Conditions: Requirements for completing the milestone.
11. Risks and Dependencies: Known blockers and external dependencies.
12. Status and Review History: Current state and recorded review outcomes.

Milestone specifications must not claim that planned deliverables already exist.

6. Milestone Dependencies

Milestones follow a progressive development sequence.

M00 — Repository Initialization
 |
 v
M01 — Product Requirements and Scope
 |
 v
M02 — System Architecture and Domain Boundaries
 |
 v
M03 — Technology Stack and Engineering Standards
 |
 v
M04 — Repository Structure and Tooling
 |
 v
M05 — Architecture Validation and Foundational Tests
 |
 v
M06 — Application Foundation
 |
 v
M07+ — Incremental Product Capabilities

This represents the primary development sequence, not a prohibition on parallel documentation or independent review activities.

A dependent milestone must not bypass unresolved critical prerequisites.

7. Scope Boundaries

The roadmap preserves the following milestone boundaries.

M00–M03: Project Definition and Engineering Direction

Establish the project, define product requirements, establish architectural boundaries, and document the proposed technology and engineering direction.

M04: Repository Foundations

Establish the repository structure, documentation foundation, tooling decisions, quality automation, and repository governance.

M04 does not own application scaffolding, application dependencies, or application-level tests.

M05: Architecture Validation

Validate architectural assumptions, repository foundations, and applicable engineering contracts through documented review and foundational tests.

M06: Application Foundation

Introduce the initial application structure, application dependencies, foundational application configuration, and application-level testing infrastructure.

M07+: Product Capability Development

Deliver EngHub capabilities incrementally, following approved product requirements and architecture.

8. Roadmap Governance

The roadmap is governed by the following requirements:

- Changes to milestone scope must be reviewed and documented.
- Changes affecting approved architecture must follow the ADR process.
- Milestone dependencies must remain explicit.
- Acceptance criteria must be measurable or objectively verifiable.
- Completion claims must reference appropriate evidence.
- Deferred or superseded work must retain its historical context.
- Roadmap changes must be reflected in the relevant documentation index.
- Implementation must not silently expand an approved milestone's scope.

9. Documentation Structure

The intended directory structure is:

docs/
└── roadmap/
    ├── README.md
    ├── M00-repository-initialization.md
    ├── M01-product-requirements-and-scope.md
    ├── M02-system-architecture-and-domain-boundaries.md
    ├── M03-technology-stack-and-engineering-standards.md
    ├── M04-repository-structure-and-tooling.md
    ├── M05-architecture-validation-and-foundational-tests.md
    ├── M06-application-foundation.md
    └── M07-product-capabilities.md

This is the intended structure. Individual milestone documents must be created and reviewed before being represented as existing documentation.

Future capability milestones may receive separate specifications as their scope becomes sufficiently defined.

10. Related Documentation

Document| Relationship
"Project README" (../../README.md)| Project overview and high-level milestone sequence.
"Documentation Index" (../README.md)| Documentation navigation and governance.
"Product Vision" (../product/product-vision.md)| Product direction and principles.
"Product Requirements" (../product/product-requirements.md)| Product requirements and acceptance expectations.
"Product Scope" (../product/scope.md)| Product boundaries and prioritization.
"System Architecture" (../architecture/system-architecture.md)| Architectural direction and boundaries.
"Domain Model" (../architecture/domain-model.md)| Domain ownership and relationships.
"Technology Stack" (../engineering/technology-stack.md)| Technology selections and their approval status.
"Engineering Standards" (../engineering/engineering-standards.md)| Engineering practices and quality expectations.
"Repository Structure and Tooling" (../engineering/repository-structure-and-tooling.md)| M04 repository foundations.
"Architecture Validation and Foundational Tests" (../engineering/architecture-validation-and-foundational-tests.md)| M05 validation strategy.

---

11. Document Maintenance

This roadmap must evolve with the approved state of the project.

Changes must preserve consistency between the roadmap, milestone specifications, architecture, product documentation, and repository implementation.

The roadmap describes intended and approved development work. It must never be used as evidence that functionality has been implemented or verified.
