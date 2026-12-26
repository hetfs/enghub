EngHub System Architecture

Document status: Draft for review
Document version: 1.0.0
Document owner: EngHub Architecture Team
Document type: System architecture
Repository: "hetfs/enghub"
Path: "docs/architecture/system-architecture.md"
Last updated: 2026-12-26
Approval status: Pending

---

1. Introduction

1.1 Purpose

This document defines the proposed system architecture for EngHub. It translates the product direction and requirements into a logical architecture that establishes:

- System boundaries and architectural principles.
- Domain responsibilities and ownership.
- Shared platform capabilities.
- Domain interaction and integration rules.
- Data ownership and information flow.
- Security, privacy, and governance boundaries.
- Deployment and operational concerns.
- Architectural decisions requiring approval.

This document describes the logical architecture. It does not finalize the technology stack, prescribe every implementation detail, or authorize implementation of unapproved requirements.

1.2 Relationship to product documents

Document| Responsibility
"docs/product/product-vision.md"| Long-term direction, product pillars, central journey, and non-goals.
"docs/product/product-requirements.md"| Functional and non-functional requirements.
"docs/product/scope.md"| Proposed release boundaries, exclusions, and open decisions.
"docs/architecture/system-architecture.md"| Logical system structure, domain boundaries, and architecture constraints.
Architecture Decision Records| Specific decisions, alternatives, rationale, and consequences.

The product documents remain in draft or proposed states. This architecture is therefore a proposal, not an approved implementation baseline.

1.3 Established architectural direction

The current baseline incorporates these established decisions:

- Modular monolith as the initial application architecture.
- Shared identity, authorization, discovery, notifications, and audit capabilities.
- PostgreSQL as the proposed primary relational data store.
- Object storage for uploaded files and media.
- Explicit domain ownership and module boundaries.
- Hybrid educational content, learning delivery, governance, and assessment models.
- Integrated professional development and community capabilities.
- No microservices-first or blockchain dependency.

1.4 Terminology

Term| Definition
Domain| A business capability area with defined responsibilities and rules.
Module| An implementation boundary that owns a cohesive part of the application.
Bounded context| A model boundary in which domain concepts and rules have consistent meanings.
Aggregate| A consistency boundary that protects domain invariants.
Domain event| A statement that a meaningful state transition has occurred within a domain.
Integration event| A published event intended for consumers outside its owning module.
Projection| A derived representation optimized for reading or discovery.
Evidence| A traceable artifact, observation, or record used to support an evaluation or competency claim.

---

2. Architectural Drivers

2.1 Product drivers

EngHub supports five connected product pillars:

1. Education and Learning.
2. Competency Development and Verification.
3. Professional Growth and Development.
4. Earning and Economic Participation.
5. Community, Collaboration, and Knowledge.

The central journey is:

Learn → Practice → Build → Verify → Showcase → Connect → Earn → Advance

This journey is not a mandatory linear workflow. Users may enter at different stages, repeat stages, or participate in several activities simultaneously.

2.2 System drivers

The architecture must:

- Support multiple engineering, technology, and applied disciplines.
- Connect structured learning with practical activities and evidence.
- Separate course completion from competency verification.
- Support organizational ownership and delegated governance.
- Protect personal, professional, educational, and assessment data.
- Provide permission-aware search and discovery.
- Support technical communities without becoming a general-purpose social network.
- Enable opportunity discovery without assuming a full transaction marketplace.
- Preserve provenance, version history, and auditability.
- Support future integrations without requiring premature service distribution.

2.3 Quality attributes

Attribute| Architectural response
Security| Centralized authentication, policy-based authorization, and least privilege.
Privacy| Purpose limitation, data minimization, explicit visibility, and controlled disclosure.
Maintainability| Cohesive modules, explicit ownership, stable contracts, and automated tests.
Reliability| Transactional consistency within modules and reliable integration handling.
Scalability| Optimize the modular monolith before considering service extraction.
Interoperability| Use documented interfaces and established standards where justified.
Accessibility| Treat accessibility as a product and design constraint.
Auditability| Record security-sensitive and governance-relevant actions.
Extensibility| Support new disciplines, providers, assessment methods, and integrations.

---

3. Architectural Principles

3.1 Modular monolith first

EngHub starts as a modular monolith: one deployable application organized into independently governed domain modules.

Each module must have:

- A defined business responsibility.
- An explicit owner.
- A documented domain model.
- A controlled data boundary.
- Public application interfaces.
- Defined events and integration contracts.
- Unit and integration tests for its invariants.

Modules must not access another module's private implementation or tables directly.

Service extraction is a later option. It requires demonstrated operational, scaling, deployment, security, or organizational justification.

3.2 Domain ownership

Each business capability has one authoritative owner. Other modules may reference its public identifiers and consume its contracts, but they must not independently mutate its authoritative data.

3.3 Explicit authorization

Authentication establishes caller identity. Authorization determines whether that caller may perform an action on a specific resource in a specific context.

Authorization must be enforced by trusted application services and data-access boundaries. Hiding a user-interface control is not an authorization mechanism.

3.4 Evidence and provenance

Evidence must retain its source, owner, timestamp, context, version, and relevant evaluation history.

A file hash can help detect content changes. It does not prove authorship, authenticity, or competency.

3.5 Versioned definitions

Published educational content, competency frameworks, assessments, rubrics, and governance policies must preserve the versions used by historical learner and evaluation records.

3.6 Permission-aware discovery

Search indexes and read projections are derived data. They must not become authorization authorities or expose records that the caller cannot access through the owning domain.

3.7 Cross-domain consistency

Cross-domain workflows must use explicit application contracts and reliable integration mechanisms. A module must not access another module's storage directly to complete a workflow.

3.8 No premature distribution

Network boundaries, distributed transactions, independently deployed services, and additional operational complexity must not be introduced without a demonstrated need.

---

4. System Context

4.1 System boundary

EngHub is the system of record for its own accounts, organizations, learning records, assessments, evidence references, professional profiles, communities, opportunities, governance records, and audit history, subject to approved product and data policies.

External systems remain authoritative for the information and services they own. Examples include identity providers, email delivery, object-storage infrastructure, external learning providers, credential ecosystems, and future payment providers.

4.2 External actors

Actor| Primary interaction
Visitor| Browses public information, catalogs, communities, and opportunities.
Learner| Enrolls in learning, completes activities, and submits evidence.
Educator| Authors and manages educational content and activities.
Assessor| Evaluates submissions within an authorized discipline and assessment scope.
Organization administrator| Manages organization membership, roles, and resources.
Content reviewer| Reviews content against governance and publication policies.
Community moderator| Reviews reports and applies authorized moderation actions.
Opportunity publisher| Publishes and maintains opportunity information.
Platform administrator| Performs platform-level governance and administration.
External identity provider| Authenticates users through an approved federation protocol.
Email provider| Delivers verification, recovery, and notification messages.
Object-storage provider| Stores file objects under EngHub-controlled access policies.
External integration| Exchanges approved data through documented interfaces.

A person may hold several roles. Roles do not automatically grant expertise, ownership, or unrestricted access.

4.3 Context view

flowchart LR
    Users[Visitors and Users]
    Organizations[Organizations]
    Administrators[Platform Administrators]
    IdentityProvider[External Identity Provider]
    EmailProvider[Email Provider]
    Storage[Object Storage]
    External[Approved External Systems]

    EngHub[EngHub Platform]

    Users --> EngHub
    Organizations --> EngHub
    Administrators --> EngHub
    EngHub <--> IdentityProvider
    EngHub --> EmailProvider
    EngHub <--> Storage
    EngHub <--> External

This diagram describes logical relationships, not a finalized deployment topology.

---

5. Logical Architecture

5.1 Architecture layers

The architecture is organized into five layers:

1. Experience layer: Web and other approved client experiences.
2. Application layer: Use cases, workflow orchestration, input validation, and transaction coordination.
3. Domain layer: Business rules, entities, aggregates, policies, and domain events.
4. Infrastructure layer: Persistence, object storage, search adapters, messaging, email, and external integrations.
5. Operational foundation: Configuration, secrets, observability, deployment, backup, recovery, and security operations.

Dependencies should point toward domain policy. Domain modules must not depend on specific user-interface frameworks or infrastructure vendors.

5.2 Logical component view

flowchart TB
    Clients[Web and Approved Clients]
    Entry[Application Entry and Request Controls]
    App[Application Services and Workflow Orchestration]

    subgraph Core[EngHub Modular Monolith]
      Identity[Identity and Access]
      Organizations[Organizations]
      Taxonomy[Taxonomy and Competencies]
      Education[Education and Content]
      Learning[Learning Delivery]
      Assessment[Assessment and Verification]
      Credentials[Credentials]
      Professional[Professional Development]
      Economic[Economic Participation]
      Community[Community and Knowledge]
      Discovery[Discovery and Search]
      Notifications[Notifications]
      Governance[Administration and Governance]
      Audit[Audit and Reporting]
      Media[Media and Files]
    end

    Database[(PostgreSQL)]
    Objects[(Object Storage)]
    External[External Providers]

    Clients --> Entry --> App
    App --> Identity
    App --> Organizations
    App --> Taxonomy
    App --> Education
    App --> Learning
    App --> Assessment
    App --> Credentials
    App --> Professional
    App --> Economic
    App --> Community
    App --> Discovery
    App --> Notifications
    App --> Governance
    App --> Audit
    App --> Media

    Core --> Database
    Media --> Objects
    Core <--> External

The component view is logical. It does not mean every module is a separate process, database, or deployable service.

5.3 Experience layer

The experience layer presents capabilities according to user identity, organization memberships, permissions, and resource visibility.

It must:

- Avoid embedding authoritative business rules in the client.
- Treat client-supplied identifiers and state as untrusted.
- Handle authorization failures without disclosing restricted resource details.
- Support accessible interaction patterns.
- Distinguish self-declared, assessed, verified, and externally recognized information.
- Use documented application interfaces rather than direct data-store access.

The initial client technology remains a separate technology decision.

5.4 Application layer

The application layer coordinates user-facing use cases. It is responsible for:

- Validating request shape and application-level constraints.
- Resolving caller identity and authorization context.
- Invoking domain operations through public module interfaces.
- Coordinating workflows across modules.
- Managing transaction boundaries.
- Applying idempotency where repeated requests could create duplicate effects.
- Translating domain outcomes into stable application responses.
- Publishing integration events through reliable infrastructure.

Application services coordinate domain behavior. They must not become a second location for domain rules.

5.5 Domain layer

The domain layer owns business invariants and state transitions. It must remain independent of delivery frameworks, persistence vendors, and external service implementations.

A domain module exposes only the operations and data contracts required by other modules. Internal entities, repositories, and persistence mappings remain private to the owning module.

5.6 Infrastructure layer

Infrastructure implements the interfaces required by application and domain layers. It includes:

- Relational persistence.
- Object and media storage.
- Search indexing and retrieval adapters.
- Email and notification delivery.
- External identity federation.
- Background job execution.
- Integration event delivery.
- Logging, metrics, and tracing.

Infrastructure failures must be observable and must not silently produce successful business outcomes.

---

6. Domain Architecture and Ownership

6.1 Domain map

Domain| Primary responsibility| Owns
Identity and Access| Account identity, authentication, sessions, and authorization enforcement.| Accounts, credential references, sessions, access policies, role assignments.
Organizations| Organizational identity, membership, and administration.| Organizations, memberships, invitations, organization roles.
Taxonomy and Competencies| Governed classification and competency definitions.| Disciplines, subject areas, topics, concepts, frameworks, outcomes.
Education and Content| Educational authoring, ownership, review, publication, and catalog definitions.| Courses, modules, lessons, content resources, versions, catalog ownership.
Learning Delivery| Enrollment, learning access, activity participation, and progress.| Enrollments, learning-path instances, activity attempts, progress records.
Assessment and Verification| Assessment definitions, submissions, evidence evaluation, and competency decisions.| Assessments, rubrics, submissions, evidence records, evaluation decisions, competency records.
Credentials| Issuance, lifecycle, and controlled verification of credentials.| Credential definitions, issuance records, status, revocation, disclosures.
Professional Development| Professional identity, portfolios, developmental relationships, and career growth.| Professional profiles, portfolio entries, experience records, mentorship relationships.
Economic Participation| Opportunity publication, discovery policies, and future commercial engagement.| Opportunity listings, publisher terms, opportunity status, future engagement records.
Community and Knowledge| Communities, discussions, Q&A, knowledge resources, and contribution governance.| Communities, memberships, discussions, answers, knowledge resources, moderation context.
Discovery and Search| Unified discovery across authorized resources.| Search projections, indexing metadata, query policies, relevance configuration.
Notifications| Notification preferences and delivery lifecycle.| Notification records, delivery attempts, channel preferences, templates.
Administration and Governance| Administrative workflows and platform-wide governance.| Governance policies, administrative actions, policy versions, review assignments.
Audit and Reporting| Audit event retention and authorized operational reporting.| Audit records, reporting definitions, report access records.
Media and Files| File lifecycle, metadata, access mediation, and storage integration.| File metadata, storage references, validation results, access records.

This map establishes logical ownership. It does not require one physical package, schema, or service per domain.

6.2 Identity and Access

Purpose: Establish the identity and authorization foundation used across EngHub.

Responsibilities:

- Account registration and lifecycle.
- Authentication and session management.
- Password recovery and security controls.
- Federated identity integration when approved.
- Role and permission assignment.
- Resource-level authorization policy evaluation.
- Authentication and authorization security events.

Boundaries:

- Identity owns account identity and authentication state.
- Organizations own organization membership and organizational roles.
- Product domains own resource-specific policy requirements.
- The authorization layer evaluates access using caller identity, roles, resource attributes, organization context, and action.
- Professional profiles are not authentication accounts.

Authentication, organization membership, platform administration, and discipline-specific assessor authorization are distinct concepts.

6.3 Organizations

Purpose: Represent institutions, companies, communities, and other organizational participants.

Responsibilities:

- Organization registration and lifecycle.
- Membership and invitation management.
- Organization-level role assignments.
- Organizational profile and visibility.
- Ownership relationships for organizational resources.
- Organization deactivation and archival.

Boundaries:

- Organization membership does not grant access to every organization resource.
- Resource ownership remains with the domain that owns the resource.
- Institutional verification requires a separately defined authority and workflow.
- An individual may belong to multiple organizations.

6.4 Taxonomy and Competencies

Purpose: Provide governed classification and reusable competency definitions across disciplines.

Responsibilities:

- Discipline and subject-area hierarchy.
- Topics and concepts.
- Competency frameworks and capabilities.
- Learning outcomes and prerequisite relationships.
- Taxonomy and framework versioning.
- Historical references and change traceability.

The taxonomy hierarchy is:

Discipline → Subject Area → Topic → Concept

Competency frameworks define capabilities and measurable outcomes. They are related to taxonomy entries but are not the same data structure.

Boundaries:

- Taxonomy owns canonical definitions and identifiers.
- Education references taxonomy and competency versions.
- Assessment references the exact competency and framework versions used for evaluation.
- Discovery uses taxonomy data for classification and filtering.
- Discipline-specific governance may extend shared definitions without silently changing historical records.

6.5 Education and Content

Purpose: Support the creation, governance, publication, and discovery of structured educational content.

Responsibilities:

- Course and learning-path definitions.
- Modules, lessons, activities, and educational resources.
- Content authoring and ownership.
- Review and approval workflows.
- Publication and version lifecycle.
- Catalog entries and provider-managed catalogs.

The educational content model is hybrid. It combines structured courses and learning paths with practical activities, projects, assessments, and supported external learning resources.

Content governance is also hybrid:

- Contributors may include EngHub, institutions, educators, industry partners, and approved contributors.
- Ownership, authoring, review, approval, and publication are separate responsibilities.
- EngHub establishes platform-wide standards and governance.
- Organizations manage authorized content and catalogs within those standards.

Published content versions are immutable. Changes create new versions. Historical learner records reference the version actually used.

The catalog is a federated hybrid catalog:

- Providers manage their authorized content.
- EngHub offers unified discovery.
- A catalog entry is a discovery projection, not the authoritative content record.
- Search indexes are derived and rebuildable.

6.6 Learning Delivery

Purpose: Deliver learning experiences and record learner participation and progress.

Responsibilities:

- Enrollment and access rules.
- Course and learning-path participation.
- Learning activity delivery.
- Exercise and practical activity attempts.
- Learner progress and completion.
- Submission of activity outputs.
- Instructor-led learning participation where supported.

Learning delivery is hybrid. It may include structured self-paced courses, interactive exercises, browser-based activities, isolated practical environments, simulations, physical or field activities, instructor-led sessions, and engineering projects.

Delivery modality is separate from the educational offering definition. A course may use more than one delivery modality.

Boundaries:

- Education owns course and learning-path definitions.
- Learning Delivery owns learner enrollment and progress state.
- Assessment owns formal assessment and competency evaluation.
- Completing an activity or course does not automatically establish verified competency.

6.7 Assessment and Verification

Purpose: Evaluate submitted work and evidence, and record defensible competency decisions.

Responsibilities:

- Assessment definition and versioning.
- Rubric and evaluation criteria versioning.
- Assessment attempts and submissions.
- Evidence provenance and version history.
- Automated and human evaluation.
- Assessor qualification and scope enforcement.
- Competency claims and verification decisions.
- Reassessment and appeal capabilities when approved.

Assessment is hybrid. It supports automated evaluation, human evaluation, and combined workflows.

The conceptual verification flow is:

1. A learner makes a competency claim.
2. The learner supplies evidence or completes a required assessment.
3. The system validates submission requirements and provenance.
4. An authorized evaluator reviews the evidence.
5. The evaluator records a decision and its rationale.
6. The system updates the competency record.
7. Credential eligibility is evaluated separately when applicable.

Proposed verification states include Pending, Under Review, Additional Evidence Required, Verified, Not Verified, Expired, Revoked, and Superseded. The final state model requires domain validation.

Evidence and artifacts are different concepts:

- An artifact is a file, link, project output, or other work product.
- Evidence is an artifact or observation submitted and evaluated in a defined context to support a claim.

Evidence reuse across unrelated claims requires an explicit and auditable justification.

A verifier must have the qualifications and authorization scope required for the assessment. A role assignment alone does not establish expertise.

6.8 Credentials

Purpose: Represent achievements and qualifications with controlled issuance and disclosure.

Responsibilities:

- Credential definitions and eligibility.
- Issuer identity and authorization.
- Credential issuance and identifiers.
- Expiration, renewal, suspension, and revocation where applicable.
- Controlled public verification.
- External credential references and verification status.

Credential categories may include course completion, assessment achievement, competency badges, skills certificates, project achievements, program completion, and external credentials.

Boundaries:

- Assessment and Verification owns evaluation decisions.
- Credentials owns issuance and credential lifecycle.
- Credential issuance references the applicable achievement and issuer.
- EngHub-issued credentials must not be presented as professional licensure or external accreditation unless an authorized external body grants that recognition.
- Public verification must disclose only permitted information.

Potential interoperability standards include "Open Badges 3.0" (https://www.imsglobal.org/spec/ob/v3p0/) and the "W3C Verifiable Credentials Data Model 2.0" (https://www.w3.org/TR/vc-data-model-2.0/). Adoption requires a separate interoperability decision. Blockchain is not an architectural dependency.

6.9 Professional Development

Purpose: Help individuals establish professional identities, present their work, and develop professional relationships.

Responsibilities:

- Professional profiles.
- Education and work history.
- Portfolio composition and visibility.
- Project and achievement references.
- Developmental mentorship relationships.
- Professional networking when approved.

Boundaries:

- Identity and Access owns the account.
- Professional Development owns the professional profile.
- Assessment owns evaluation and verification records.
- Credentials owns issued credential records.
- Portfolio entries reference source records and enforce ownership, licensing, confidentiality, and visibility constraints.
- Developmental mentorship belongs here.
- Paid mentorship and advisory services belong to Economic Participation.

Professional profiles must distinguish self-declared information, assessed achievements, verified competencies, EngHub-issued credentials, and external qualifications.

6.10 Economic Participation

Purpose: Connect individuals and organizations with legitimate opportunities to create economic value.

Responsibilities:

- Opportunity categories and publication.
- Publisher identity and declared terms.
- Opportunity moderation and lifecycle.
- Opportunity discovery and filtering.
- Future commercial engagement workflows when separately approved.

Opportunity categories may include employment, freelance services, paid mentorship, educational products, research participation, funding, and entrepreneurship.

Initial opportunity discovery must not imply that EngHub guarantees eligibility, hiring, payment, or commercial success.

Boundaries:

- Professional Development owns career readiness and professional identity.
- Economic Participation owns commercial opportunity listings and future commercial engagement.
- Opportunity publishers remain responsible for the accuracy and legality of their listings.
- Publisher-declared requirements must be distinguished from independently verified eligibility.
- Payment processing, escrow, payouts, refunds, taxes, financial settlement, contract execution, and commercial dispute resolution are outside the proposed R1 boundary.

6.11 Community and Knowledge

Purpose: Provide an integrated environment for technical exchange, collaboration, and knowledge contribution.

Responsibilities:

- Community creation and membership.
- Discussions and Q&A.
- Technical knowledge resources.
- Contribution and publication workflows.
- Reporting and moderation.
- Connections to learning, professional development, and opportunities.

Community is an integrated ecosystem capability, not a standalone social network.

Collaboration and contribution are cross-cutting activities. They may connect learning, projects, research, professional development, and knowledge resources.

Boundaries:

- Community membership is distinct from organization membership and professional connections.
- An accepted answer is not automatically an independently verified technical fact.
- Community moderation does not replace assessment or professional qualification.
- Research collaboration requires appropriate authorship, citation, provenance, ethics, and intellectual-property controls.
- Events and attendance do not automatically establish competency.
- Collaborative workspaces and advanced real-time collaboration require separate scope and communication decisions.

6.12 Discovery and Search

Purpose: Provide unified discovery across authorized EngHub resources.

Searchable resources may include educational content and catalogs, taxonomy and competency definitions, communities and knowledge resources, professional profiles and portfolios, opportunities, and credentials where public disclosure is permitted.

Responsibilities:

- Indexing and query processing.
- Classification and filtering.
- Relevance configuration.
- Permission-aware result filtering.
- Index update and rebuild workflows.

The owning domain remains the source of truth. Search documents are projections and must be rebuildable.

Authorization must be enforced at query time or through an equivalent policy-safe retrieval design. Index filtering alone must not be treated as the only security boundary. Direct access to a result must re-check authorization against its owning domain.

The initial search implementation is a technology decision. Relational search may be sufficient for the first release; a dedicated search engine requires measured justification.

6.13 Notifications

Purpose: Inform users about relevant security, learning, assessment, professional, community, and opportunity events.

Responsibilities:

- Notification preferences.
- In-app notification records.
- Email delivery where approved.
- Delivery attempts and outcomes.
- Template and channel management.
- Retry and failure handling.

Notifications are delivered from authorized domain events or application workflows. They must not expose passwords, authentication secrets, private assessment information, or data the recipient cannot access.

The communication model is unresolved. Notification delivery must not be interpreted as approval for direct messaging, chat, or real-time communication.

6.14 Administration and Governance

Purpose: Provide controlled administration and enforce platform-wide governance.

Responsibilities:

- Administrative roles and access.
- Platform and discipline governance settings.
- Content review policy.
- Moderation policy and escalation configuration.
- Administrative workflows.
- Takedown and rights-holder complaint processes.
- Policy versioning and traceability.

Administrative access follows least privilege. Elevated actions require explicit authorization and audit records.

Governance policy ownership must be explicit. A platform administrator must not automatically receive authority to make discipline-specific professional or assessment decisions.

6.15 Audit and Reporting

Purpose: Preserve accountability and support authorized operational reporting.

Responsibilities:

- Security and authorization audit events.
- Administrative and governance actions.
- Assessment and credential lifecycle events.
- Relevant data-access records where policy requires them.
- Operational reporting.
- Controlled report access.

Audit records must preserve actor, timestamp, action, target, and relevant context. They should be tamper-evident and protected from unauthorized modification.

Audit retention, deletion exceptions, and access policies depend on the approved jurisdiction and retention schedule.

Reporting must enforce the requesting user's authorization and data-minimization requirements.

6.16 Media and Files

Purpose: Manage files referenced by educational, assessment, professional, community, and other product workflows.

Responsibilities:

- Upload initiation and validation.
- File metadata and object references.
- File type, size, and content validation.
- Access mediation.
- Deletion and retention behavior.
- Access logging where required.

Object storage holds file bytes. The owning domain retains responsibility for the business object and its authorization policy. Media and Files manages storage references and file lifecycle; it does not grant access independently of the parent resource.

Files must not be exposed through predictable public URLs when the parent resource is private or restricted. Access should use controlled delivery mechanisms, such as short-lived authorized access, where appropriate.

---

7. Cross-Cutting Platform Capabilities

7.1 Identity and authorization model

Authorization combines identity, role, resource attributes, relationship context, and action.

A policy decision may consider:

- Authenticated account.
- Platform role.
- Organization membership and role.
- Resource owner.
- Resource visibility.
- Discipline or assessor scope.
- Workflow state.
- Explicit grants or restrictions.
- Applicable governance policy.

The architecture should support role-based access control (RBAC) and attribute-based access control (ABAC). The final policy model and evaluation implementation require a dedicated decision.

Every domain operation that reads or changes protected data must enforce authorization. Authorization must be checked again when a resource is accessed through search, API, file delivery, notification links, or other indirect paths.

7.2 Multi-tenancy and organizational isolation

Organizations are first-class participants, but organization membership alone does not define a tenant boundary.

The initial tenancy model must distinguish:

- Platform-wide resources.
- Organization-owned resources.
- Organization-restricted resources.
- Individually owned resources.
- Public resources.
- Private or unlisted resources.

Tenant isolation requirements must be defined for each resource type. Shared database storage does not remove the need for explicit organization and resource authorization.

7.3 Content and record versioning

Versioning is required where historical interpretation depends on the exact definition used at the time.

At minimum, versioned records include:

- Published educational content.
- Learning-path definitions.
- Competency frameworks.
- Assessment definitions.
- Rubrics.
- Governance policies.
- Credential definitions where changes affect issuance or verification.

Historical records must retain references to the versions that governed the original activity or decision.

7.4 Evidence provenance

Evidence records should capture, as applicable:

- Evidence identifier and type.
- Submitter or observed subject.
- Source and submission method.
- Timestamp and relevant context.
- Referenced artifact or external resource.
- Content version or integrity metadata.
- Associated claim, assessment, or competency.
- Access and visibility policy.
- Evaluation history and decision references.

Evidence provenance does not, by itself, prove authorship or authenticity. Discipline-specific verification procedures must define how those claims are evaluated.

7.5 Audit and domain events

Domain events describe meaningful state changes inside a domain. Integration events are explicit contracts published for other modules or external consumers.

Illustrative events include:

- "AccountRegistered"
- "OrganizationMembershipChanged"
- "ContentPublished"
- "EnrollmentCreated"
- "LearningActivityCompleted"
- "AssessmentSubmitted"
- "AssessmentEvaluated"
- "CompetencyVerified"
- "CredentialIssued"
- "OpportunityPublished"
- "CommunityContentReported"
- "FileQuarantined"

These names are illustrative. Event schemas, versioning, ownership, and publication rules must be defined before implementation.

Events must not contain unnecessary personal data or secrets. Consumers must tolerate duplicate delivery and out-of-order arrival where applicable.

7.6 Background processing

Long-running or retryable work should execute outside the interactive request path when appropriate. Examples include:

- Email delivery.
- Search indexing.
- File scanning and processing.
- Report generation.
- Bulk operations.
- Integration synchronization.

Background jobs must have explicit ownership, retry limits, failure visibility, idempotency behavior, and recovery procedures.

---

8. Data Architecture

8.1 Data ownership

Each domain owns the authoritative records required for its business responsibility.

Other domains may store references, snapshots, or projections for a specific purpose. Such copies must identify their source and update strategy.

Cross-domain reads must use published application interfaces, approved query contracts, or derived projections. Direct access to another domain's private tables is prohibited.

8.2 Logical persistence model

The proposed persistence foundation is:

- PostgreSQL: Primary relational persistence for transactional domain records.
- Object storage: Binary files and media.
- Search projection: Derived search documents, initially eligible to use relational search capabilities.
- Background processing: Durable execution of asynchronous work and integration tasks.

These are logical choices. Database schema design, deployment topology, provider selection, and operational configuration belong to technology and engineering decisions.

8.3 Data classification

Classification| Examples| Default handling
Public| Published courses, public opportunities, public profiles.| Discoverable according to publication and visibility policy.
Internal| Draft content, internal operational records.| Restricted to authorized users and staff.
Confidential| Private portfolios, organization records, unpublished work.| Access limited to explicitly authorized parties.
Sensitive| Personal data, private assessment evidence, identity and security records.| Strong access controls, minimization, and purpose limitation.
Secret| Password material, tokens, private keys, integration credentials.| Never exposed in ordinary responses, logs, or notifications.

The final classification policy must align with the initial jurisdiction and applicable legal obligations.

8.4 Data lifecycle

Data lifecycle controls must cover:

1. Creation and ownership.
2. Validation and classification.
3. Access and authorized processing.
4. Versioning and retention.
5. Archival where applicable.
6. Deletion or anonymization.
7. Legal or policy-based retention exceptions.
8. Audit of lifecycle actions.

Evidence, assessment records, credentials, audit records, and personal data may have different retention obligations. A single global deletion rule is insufficient.

8.5 Consistency boundaries

Strong transactional consistency should be used within a domain's own transaction boundary.

Cross-domain workflows should avoid distributed transactions. Where multiple domains must react to a state change, use explicit workflow orchestration and reliable event delivery.

A workflow must define:

- The authoritative state owner.
- The sequence of domain operations.
- Retry and idempotency behavior.
- Partial-failure handling.
- Compensation or manual recovery where necessary.
- User-visible pending and failure states.

8.6 Derived data and projections

Search indexes, dashboards, reporting aggregates, and read-optimized views are derived data.

They must:

- Identify their authoritative source.
- Define update and rebuild behavior.
- Avoid becoming the only record of a business decision.
- Respect deletion and visibility changes.
- Apply authorization before disclosure.
- Expose freshness limitations where relevant.

---

9. Domain Interaction and Integration

9.1 Interaction rules

Modules interact through:

1. Synchronous application contracts for operations requiring an immediate result.
2. Asynchronous integration events for independent follow-up work.
3. Explicit workflow orchestration for multi-domain processes.
4. Read projections for cross-domain discovery and reporting.

Modules must not:

- Import another module's private domain implementation.
- Write directly to another module's tables.
- Treat an integration event as proof that a downstream operation succeeded.
- Assume events are delivered exactly once.
- Expose internal persistence models as public contracts.

9.2 Learning-to-verification flow

sequenceDiagram
    actor Learner
    participant Learning as Learning Delivery
    participant Assessment as Assessment and Verification
    participant Media as Media and Files
    participant Audit as Audit
    participant Notifications

    Learner->>Learning: Complete practical activity
    Learning->>Learning: Record activity completion
    Learning->>Audit: Publish completion event
    Learner->>Assessment: Submit assessment attempt
    Assessment->>Media: Validate and reference evidence files
    Assessment->>Assessment: Create submission and evaluation task
    Assessment->>Audit: Record submission event
    Assessment-->>Learner: Return submission status
    Assessment->>Notifications: Request status notification
    Notifications-->>Learner: Notify when appropriate

The flow is illustrative. Final sequencing, event contracts, and evidence-storage rules must be defined with the relevant domain designs.

9.3 Content publication flow

1. An authorized contributor creates or updates a content draft.
2. Education and Content validates ownership and required metadata.
3. The content enters the configured review workflow.
4. An authorized reviewer evaluates the exact content version.
5. An authorized publisher approves publication.
6. The published version becomes immutable.
7. Education and Content publishes a content-publication event.
8. Discovery updates its catalog and search projections.
9. Notifications inform subscribed users where policy and preferences permit.

Discovery must not expose content before its publication state permits access.

9.4 Opportunity publication flow

1. An authorized publisher creates an opportunity.
2. Economic Participation validates required fields and publisher authority.
3. Governance applies the configured moderation policy.
4. The opportunity becomes published or remains restricted.
5. Discovery indexes permitted public fields.
6. Users search and view the opportunity under its visibility rules.
7. Reports and moderation actions remain traceable.

This flow does not include applications, employer selection, contracts, payments, or settlement unless those capabilities are separately approved.

9.5 Integration contracts

Every integration contract must document:

- Contract owner.
- Purpose and supported operations.
- Request and response schemas, or event schema.
- Authentication and authorization requirements.
- Versioning and compatibility policy.
- Error and retry behavior.
- Idempotency requirements.
- Data classification.
- Rate and workload expectations.
- Observability and support ownership.

9.6 External integrations

External integrations must be isolated behind adapters or provider interfaces.

Potential integrations include identity federation through approved standards such as OpenID Connect, email delivery, object storage, external learning resources, credential verification ecosystems, and future payment providers after a separate product and compliance decision.

A provider outage must not corrupt authoritative domain records. Integration failures must be visible and recoverable.

---

10. Security and Privacy Architecture

10.1 Security boundaries

Security controls apply across the client, application, domain, infrastructure, and operational layers.

Minimum controls include:

- Encrypted transport.
- Secure password hashing where local credentials are used.
- Session lifecycle and revocation.
- Multi-factor authentication support.
- Rate limiting and abuse protection.
- Input validation and output encoding.
- Least-privilege access.
- Secure secrets management.
- Dependency and vulnerability management.
- Security event logging.
- Backup protection and recovery testing.

10.2 Authorization enforcement

Authorization must be enforced at the point where protected operations occur.

Tests must cover:

- Anonymous versus authenticated access.
- User-owned versus other-user resources.
- Organization membership and role changes.
- Cross-organization access.
- Public, private, unlisted, and restricted visibility.
- Assessor qualification and discipline scope.
- Administrative privilege boundaries.
- Search result and direct-resource access.
- File download and media access.
- Stale permissions after ownership or visibility changes.

10.3 Privacy by design

The system must:

- Collect only data required for defined purposes.
- Make visibility and disclosure behavior explicit.
- Separate private assessment evidence from public portfolio material.
- Avoid exposing personal data in search and notifications without authorization.
- Support applicable access, export, correction, and deletion rights.
- Apply approved retention schedules.
- Record access to sensitive records where required.
- Assess cross-border processing under the selected jurisdiction.

10.4 Intellectual property and confidentiality

Portfolio, project, educational, research, and community resources may contain third-party or jointly owned material.

The system must preserve:

- Ownership and attribution metadata.
- License and reuse conditions.
- Confidentiality restrictions.
- Contributor and team permissions.
- Publication approval.
- Takedown and rights-holder complaint workflows.

A user's ability to upload a file does not establish ownership or publication rights.

10.5 Threat modeling

Threat modeling must be completed for critical workflows before production release. Priority areas include:

- Account takeover.
- Privilege escalation.
- Cross-organization data exposure.
- Private evidence disclosure.
- Search-index data leakage.
- Malicious file uploads.
- Fraudulent opportunities.
- Content and community abuse.
- Credential forgery or misleading verification.
- Integration credential compromise.

---

11. Reliability, Performance, and Scalability

11.1 Reliability

Critical user workflows must define expected behavior during:

- Database unavailability.
- Object-storage failures.
- Email delivery failures.
- Search indexing delays.
- Background job failures.
- External identity-provider outages.
- Duplicate requests and event delivery.
- Partial completion of multi-domain workflows.

The system must distinguish a completed operation from a pending asynchronous operation.

11.2 Performance

Performance targets must be validated against documented workloads.

The product requirements propose p95 targets for interactive operations and search. These targets remain proposed until workload assumptions, test environments, measurement boundaries, and acceptance criteria are approved.

Performance validation must cover:

- Authentication and session operations.
- Catalog and search queries.
- Course and lesson access.
- Assessment submission and review.
- Portfolio and profile discovery.
- Opportunity search.
- File upload and download.
- Administrative reporting.

11.3 Scalability

The initial architecture should scale through:

- Efficient database access and indexing.
- Stateless application instances where practical.
- Background processing for long-running tasks.
- Object storage for binary content.
- Caching only where invalidation and authorization are understood.
- Read projections for expensive cross-domain queries.

A modular monolith may be deployed with multiple application instances. Horizontal scaling does not require splitting the system into microservices.

11.4 Service extraction criteria

A domain may be considered for independent deployment only when evidence demonstrates one or more of the following:

- Independent scaling needs that cannot be met efficiently within the monolith.
- Independent availability or fault-isolation requirements.
- Distinct deployment cadence or release ownership.
- Organizational ownership that justifies an independent service boundary.
- Regulatory or security isolation requirements.
- A stable domain contract and manageable data ownership transition.

Extraction must include a migration plan for data ownership, integration contracts, observability, operations, security, and failure handling.

---

12. Observability and Operations

12.1 Observability

The platform must provide structured logs, metrics, and traces sufficient to investigate failures and understand system behavior.

Observability must include:

- Request and workflow correlation identifiers.
- Domain operation outcomes.
- Integration and background job status.
- Error rates and latency.
- Database and object-storage health.
- Search indexing freshness.
- Notification delivery outcomes.
- Security-relevant events.

Logs and traces must not contain passwords, tokens, secrets, or unnecessary personal data.

12.2 Operational readiness

Before production deployment, the platform must have:

- Documented configuration and secrets management.
- Repeatable deployment and upgrade procedures.
- Database migration and rollback strategy.
- Backup and restore procedures.
- Monitoring and alerting.
- Incident response ownership.
- Security vulnerability response process.
- Operational support and escalation model.
- Documented recovery objectives.

Recovery time objectives (RTO) and recovery point objectives (RPO) require explicit business and operational decisions.

12.3 Environment separation

Development, test, staging, and production environments must have explicit separation of configuration, secrets, data access, external provider accounts, deployment permissions, and observability policies.

Production data must not be copied into lower environments without an approved, privacy-safe process.

---

13. Deployment Architecture

13.1 Logical deployment units

The initial deployment is expected to contain:

- EngHub application.
- PostgreSQL database.
- Object-storage service.
- Background worker process.
- Scheduled task execution where required.
- External provider connections.
- Monitoring and logging infrastructure.

These units do not prescribe a cloud vendor, hosting provider, container platform, or orchestration technology.

13.2 Deployment view

flowchart TB
    Users[Users and Organizations]
    App[EngHub Application]
    Worker[Background Workers]
    DB[(PostgreSQL)]
    Objects[(Object Storage)]
    Providers[External Providers]
    Observability[Logs, Metrics, and Traces]

    Users --> App
    App <--> DB
    App <--> Objects
    App <--> Providers
    App --> Worker
    Worker <--> DB
    Worker <--> Objects
    Worker <--> Providers
    App --> Observability
    Worker --> Observability

13.3 Deployment constraints

The deployment design must account for:

- The selected jurisdiction and data residency obligations.
- Database and object-storage backup.
- Network security and restricted administrative access.
- Secret rotation.
- Application and worker health checks.
- Safe database migrations.
- Deployment rollback.
- External provider failure.
- Capacity and workload targets.
- Operational ownership and support coverage.

The initial hosting model remains an open decision.

---

14. Testing and Architecture Validation

14.1 Testing strategy

Testing must validate domain behavior, module contracts, security boundaries, and critical user journeys.

Test level| Purpose
Unit tests| Validate domain rules, invariants, and application logic.
Module integration tests| Validate a module with its persistence and infrastructure adapters.
Contract tests| Validate public module and external integration contracts.
Authorization tests| Validate access decisions across roles, attributes, ownership, and visibility.
Workflow tests| Validate end-to-end cross-domain behavior.
Performance tests| Validate targets against documented workload models.
Security tests| Validate threat mitigations and common attack paths.
Accessibility tests| Validate interface and content accessibility requirements.
Recovery tests| Validate backup, restore, retry, and failure recovery behavior.

14.2 Required negative and regression scenarios

Tests must go beyond successful workflows. They must include:

- Missing and malformed input.
- Invalid state transitions.
- Duplicate requests and submissions.
- Replayed events.
- Unauthorized and cross-organization access.
- Stale or revoked permissions.
- Missing or deleted referenced resources.
- Out-of-order asynchronous events.
- External provider timeouts and failures.
- Partial workflow completion.
- File type, size, and content validation failures.
- Version changes after a learner or assessor has started an activity.
- Retention and deletion edge cases.
- Search-index lag and stale projections.

14.3 Architecture fitness checks

Automated checks should enforce:

- No unauthorized dependency from one domain into another domain's internals.
- No direct cross-domain database writes.
- No client-only authorization.
- No secrets in logs or committed configuration.
- No unversioned changes to immutable published definitions.
- No public search projection of restricted resources.
- Required audit events for sensitive operations.
- Module-level test and coverage expectations.

The specific tooling and enforcement mechanism belong in engineering standards.

---

15. Architecture Decisions and Constraints

15.1 Established architectural direction

ID| Decision| Status
ARCH-001| Use a modular monolith as the initial application architecture.| Established direction; formal ADR required.
ARCH-002| Keep explicit domain ownership and module boundaries.| Established direction.
ARCH-003| Use shared identity and authorization capabilities.| Established direction; detailed policy model pending.
ARCH-004| Use PostgreSQL as the proposed primary relational data store.| Proposed; technology decision pending.
ARCH-005| Use object storage for binary files and media.| Established direction; provider pending.
ARCH-006| Use a federated hybrid catalog with provider-owned content and unified discovery.| Product architecture decision.
ARCH-007| Use hybrid educational content governance and delivery.| Product architecture decision.
ARCH-008| Use hybrid assessment and evidence-based competency verification.| Product architecture decision.
ARCH-009| Integrate professional development and community capabilities.| Product architecture decision.
ARCH-010| Treat search indexes and read projections as derived data.| Architectural constraint.
ARCH-011| Do not require microservices or blockchain for the initial architecture.| Architectural constraint.

15.2 Decisions requiring Architecture Decision Records

The following topics require explicit decisions before affected implementation begins:

- Detailed RBAC and ABAC policy model.
- Organization tenancy and isolation strategy.
- Domain module and package dependency enforcement.
- Database schema ownership and migration strategy.
- Transactional outbox and event delivery mechanism.
- Background job and scheduling mechanism.
- Search implementation and indexing strategy.
- File scanning, processing, and controlled delivery.
- Identity federation and supported providers.
- Credential interoperability standards.
- API versioning and external integration policy.
- Caching strategy and invalidation rules.
- Deployment platform and environment topology.
- Backup, restore, RTO, and RPO.
- Observability stack and operational ownership.

15.3 Product decisions that constrain architecture

Scope decision| Architectural impact
SD-001: Initial disciplines| Taxonomy, competency frameworks, content, assessment, and discipline governance.
SD-002: Identity providers| Authentication adapters and federation configuration.
SD-003: Assessor qualification| Assessor authorization, verification workflow, and governance.
SD-004: Communication model| Messaging boundaries, notification behavior, and real-time infrastructure.
SD-005: Moderation policy| Governance workflows, escalation, and audit.
SD-006: Initial jurisdiction| Data residency, privacy, retention, and compliance.
SD-007: Capacity and workload| Performance, database sizing, and deployment topology.
SD-008: Content governance| Authoring, review, approval, and publication permissions.
SD-009: Email and storage providers| Integration adapters, reliability, and data location.
SD-010: Evidence retention| Evidence lifecycle, audit, deletion, and legal holds.
SD-011: Third-party accessibility| Content acceptance and accessibility review.
SD-012: Operational support| Deployment, monitoring, incident response, and recovery ownership.

An unresolved product decision must not be converted into an undocumented technical assumption.

---

16. Risks and Mitigations

Risk| Impact| Mitigation
Unclear domain ownership| Data duplication and inconsistent rules.| Establish module ownership and public contracts before implementation.
Premature microservices| Unnecessary operational and integration complexity.| Start with a modular monolith and require evidence for extraction.
Cross-domain data access| Tight coupling and inconsistent state.| Enforce module interfaces and prohibit direct cross-domain writes.
Weak authorization boundaries| Exposure of private user and organization data.| Centralize policy evaluation and test every access path.
Unclear evidence provenance| Reduced trust in competency decisions.| Define evidence metadata, versioning, and qualified evaluation.
Search data leakage| Unauthorized disclosure through discovery.| Use permission-aware indexing and re-check access at resource retrieval.
Uncontrolled content publication| Incorrect, unlicensed, or unsafe content.| Separate ownership, review, approval, and publication authority.
Unresolved communication scope| Overbuilding or incompatible interaction models.| Resolve SD-004 before designing messaging or real-time capabilities.
Unclear retention policy| Legal, privacy, and audit failures.| Resolve jurisdiction and evidence retention before production workflows.
External provider dependency| Interrupted user journeys.| Use adapters, retries, observability, and documented fallback behavior.
Excessive initial scope| Delayed delivery and incomplete workflows.| Implement approved end-to-end journeys and defer advanced capabilities.

---

17. Architecture Governance

17.1 Change control

Changes to this architecture must:

1. Identify affected domains and interfaces.
2. Explain the product or technical problem.
3. Describe alternatives considered.
4. Evaluate security, privacy, reliability, and operational impact.
5. Identify data migration and compatibility consequences.
6. Define testing and rollout requirements.
7. Update relevant diagrams and contracts.
8. Record significant decisions in an ADR.
9. Obtain approval from the designated architecture authority.

17.2 Architecture Decision Records

An ADR should include:

- Decision identifier and title.
- Status.
- Context and problem statement.
- Decision drivers.
- Options considered.
- Selected decision.
- Rationale.
- Consequences and trade-offs.
- Security and privacy implications.
- Operational implications.
- Related requirements and documents.

17.3 Implementation gate

A domain may enter implementation only when:

- Relevant product requirements are accepted.
- The capability is included in an approved release scope.
- Domain ownership and boundaries are agreed.
- Required product and architecture decisions are resolved.
- Data ownership and authorization rules are documented.
- Interfaces and state transitions are defined.
- Acceptance criteria and test strategy are available.
- Operational and security implications are understood.

This architecture document alone does not authorize implementation.

---

18. Open Architecture Questions

The following questions remain for architecture review:

1. What exact module and package structure will enforce domain boundaries?
2. Will each domain own a separate PostgreSQL schema, or will ownership use another database organization strategy?
3. Which transactional outbox and background processing approach will be used?
4. What is the initial API boundary between the web client and application layer?
5. Which search implementation satisfies the initial workload and permission requirements?
6. What file scanning and quarantine process is required before files become available?
7. What policy model and evaluation mechanism will enforce RBAC and ABAC?
8. What are the approved data residency, backup, RTO, and RPO requirements?
9. Which external standards and integrations are required for the initial release?
10. What deployment and operational support model can be maintained reliably?

These questions should be resolved through focused architecture decisions. They do not all need to be settled before every domain can be designed, but unresolved questions must be tracked against the capabilities they affect.

---

19. Architecture Validation Criteria

This document is ready for architecture approval when:

- The architecture is consistent with the approved product vision, requirements, and scope.
- Domain responsibilities and ownership are clear.
- Cross-domain data access rules are explicit.
- Authentication and authorization responsibilities are defined.
- Data classification, ownership, and lifecycle constraints are documented.
- Versioning and evidence provenance requirements are addressed.
- Search and file access respect resource authorization.
- Integration and failure-handling principles are defined.
- Security, privacy, reliability, and operational concerns are represented.
- Open decisions have owners and resolution plans.
- Required ADRs are identified.
- The architecture can support the approved initial release without requiring premature distribution.

---

20. References

- "EngHub README" (../../README.md)
- "Product vision" (../product/product-vision.md)
- "Product requirements" (../product/product-requirements.md)
- "Product scope" (../product/scope.md)
- "Open Badges 3.0" (https://www.imsglobal.org/spec/ob/v3p0/)
- "W3C Verifiable Credentials Data Model 2.0" (https://www.w3.org/TR/vc-data-model-2.0/)

---

21. Document Control

Attribute| Value
Document owner| EngHub Architecture Team
Document status| Draft for review
Document version| 1.0.0
Approval authority| Project owner
Approval status| Pending
Last updated| 2026-12-26

Change history

Version| Change
1.0.0| Initial system architecture proposal covering system context, logical architecture, domain ownership, cross-cutting capabilities, data architecture, integration, security, operations, deployment, testing, and governance.

End of document.
