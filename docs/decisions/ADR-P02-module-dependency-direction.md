# ADR-P02 — Module Dependency Direction

## Status

**Approved**

## Context

EngHub uses a modular monolith architecture.

Without explicit dependency direction, modules may access private implementations, share persistence directly, or create circular dependencies.

These practices weaken module boundaries and make independent evolution difficult.

## Decision

- Every module owns its internal implementation and authoritative records.
- Modules interact through published public contracts.
- Platform modules must not depend on Business module implementations.
- Business modules must not access another module's private persistence.
- Committed cross-module changes are communicated through domain events where asynchronous propagation is appropriate.
- Governance submits decisions through target-domain contracts. The target domain validates and applies them.
- Workflow Coordination tracks execution but does not modify participant business records.
- Circular module dependencies are prohibited.
- Dependency direction must be enforced through public interfaces, restricted persistence access, architecture tests, contract tests, and event compatibility validation.
- Exceptions require explicit review and approval.

## Rationale

Published contracts preserve module ownership and allow modules to evolve independently within a single deployable application.

Prohibiting circular dependencies prevents the modular monolith from becoming an inseparable dependency graph.

## Consequences

- Private persistence access is an architectural violation.
- Cross-module interactions must use declared contracts.
- Domain events communicate committed facts.
- Dependency exceptions must be documented and governed.

## Approval boundary

This decision establishes dependency rules only.

It does not require microservices, prescribe deployment topology, or approve implementation of deferred capabilities.
