# ADR-P01 — Module Responsibility Classification

## Status

**Approved**

## Context

EngHub requires a consistent classification of logical module responsibilities.

Without an explicit classification, platform capabilities, product domains, governance functions, and cross-domain workflow execution may acquire overlapping responsibilities.

## Decision

Classify logical modules into four responsibility classes.

### 1. Platform

Shared technical capabilities used by product domains.

### 2. Business

Product capabilities and authoritative business records.

### 3. Governance

Governance cases, policy administration, and formal decisions.

### 4. Workflow Coordination

Cross-domain workflow execution state and recovery.

### Initial module allocation

| Responsibility class | Modules |
|---|---|
| Platform | Identity and Access, Media, Audit, Notifications, Discovery |
| Business | Organizations, Education, Learning, Assessment, Credentials, Professional Development, Economic Participation, Community |
| Governance | Governance |
| Workflow Coordination | Workflow Coordination |

## Rationale

The classification separates shared technical capabilities from product-domain authority, formal governance, and cross-domain process execution.

It establishes a consistent foundation for dependency rules, ownership boundaries, and architecture validation.

## Consequences

- Every module must have a clearly defined responsibility.
- Module classification informs dependency and validation rules.
- A module's classification does not determine its deployment topology.
- Classification does not establish that a capability belongs to the initial release.

## Approval boundary

This decision establishes logical responsibility classification only.

It does not establish deployment boundaries, implementation completion, or authorization for any capability in release R1.
