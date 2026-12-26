# ADR-P03 — Evidence Eligibility Ownership

## Status

**Approved**

## Context

Evidence files have technical lifecycle states, while their acceptability for a particular assessment depends on assessment policy and context.

Combining these responsibilities would allow Media to make academic decisions or Assessment to control file storage and security lifecycle.

## Decision

### Media

Media owns:

- File identity.
- Immutable file versions.
- Storage references.
- Scan status.
- File availability.

### Assessment

Assessment owns:

- Assessment-specific evidence eligibility.
- Evidence policy.
- Assessment decisions.
- Competency decisions.

### Credentials

Credentials owns:

- Credential issuance.
- Credential lifecycle.
- Credential eligibility decisions based on competency records owned by Assessment.

### Cross-domain rules

- Evidence decisions identify the exact immutable file version and the Media status/version observed when the decision was made.
- Media must not make assessment-specific eligibility decisions.
- Assessment must not modify Media's file lifecycle.
- Credentials must not reinterpret Media file status as a competency decision.
- The system does not assume an atomic transaction spanning a Media status check and an Assessment decision.
- The resulting race is handled through versioned references, lifecycle events, downstream invalidation or review, credential policy evaluation, and reconciliation.

## Rationale

Technical file safety and academic evidence eligibility are different authorities.

Separating them preserves ownership and allows assessment decisions to remain traceable to the exact evidence version considered.

## Consequences

- Assessment records must retain evidence version identity and observed lifecycle status/version.
- Media lifecycle changes may require downstream review or invalidation.
- Cross-domain consistency is eventual rather than globally atomic.
- Historical decisions remain explainable when evidence later changes state.

## Approval boundary

This decision establishes ownership and interaction responsibilities only.

It does not eliminate the file-scan race, guarantee atomic cross-domain decisions, authorize implementation, or expand R1.
