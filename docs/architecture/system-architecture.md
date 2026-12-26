EngHub System Architecture

Document status: Draft for review
Document version: 1.1.0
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
- Architecture decisions requiring approval.
- Conditions for architecture validation and implementation readiness.

This document describes the logical architecture. It does not finalize the technology stack, prescribe every implementation detail, approve unresolved product decisions, or authorize implementation of unapproved requirements.

1.2 Relationship to product documents

Document| Responsibility
"docs/product/product-vision.md"| Long-term direction, product pillars, central journey, and non-goals.
"docs/product/product-requirements.md"| Functional and non-functional requirements.
"docs/product/scope.md"| Proposed release boundaries, exclusions, and open decisions.
"docs/architecture/system-architecture.md"| Logical system structure, domain boundaries, and architecture constraints.
"docs/architecture/domain-model.md"| Domain concepts, ownership, invariants, and domain events.
"docs/engineering/technology-stack.md"| Proposed technologies and technical dependencies.
"docs/engineering/engineering-standards.md"| Implementation, testing, security, and engineering quality requirements.
Architecture Decision Records| Specific technical decisions, alternatives, rationale, and consequences.

The architecture must remain consistent with approved product requirements and release scope. A requirement or architectural capability that remains proposed must not be treated as implementation authorization.

Where the architecture and domain model describe the same ownership boundary, both documents must remain consistent. Clarifications introduced in this revision require corresponding domain-model updates before the architecture is approved.

1.3 Established architectural direction

The current proposal incorporates these established directions:

- Modular monolith as the initial application architecture.
- Explicit domain ownership and module boundaries.
- Shared identity and authorization capabilities.
- PostgreSQL as the proposed primary relational data store.
- Object storage for uploaded files and media.
- Federated hybrid catalog with provider-managed content and unified discovery.
- Hybrid educational content, learning delivery, governance, and assessment.
- Integrated professional development and community capabilities.
- Evidence-based competency verification.
- Permission-aware discovery.
- No microservices-first or blockchain dependency.

These directions do not imply that every technology, provider, module, or implementation mechanism has been approved.

1.4 Terminology

Term| Definition
Domain| A business capability area with defined responsibilities and rules.
Module| An implementation boundary that owns a cohesive part of the application.
Bounded context| A model boundary in which domain concepts and rules have consistent meanings.
Aggregate| A consistency boundary that protects domain invariants.
Domain event| A statement that a meaningful state transition has occurred within its owning domain.
Integration event| A versioned contract published for consumers outside its owning module.
Audit record| A durable accountability record of a relevant action or event.
Projection| A derived representation optimized for reading, discovery, or reporting.
Authoritative record| The record maintained by the domain responsible for its lifecycle and business rules.
Evidence| A traceable artifact, observation, or record used to support an evaluation or competency claim.
Policy definition| A rule specifying which actors may perform which actions under defined conditions.
Policy evaluation| The process of evaluating a request against applicable policies and trusted context.
Workflow owner| The module or application capability responsible for coordinating a multi-step business process.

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
- Allow new disciplines and competency frameworks without changing unrelated domain rules.
- Maintain explicit ownership of authoritative records.
- Support reliable processing of cross-domain workflows.

2.3 Quality attributes

Attribute| Architectural response
Security| Authentication, explicit authorization policies, least privilege, and protected access paths.
Privacy| Purpose limitation, data minimization, explicit visibility, and controlled disclosure.
Maintainability| Cohesive modules, explicit ownership, stable contracts, and automated tests.
Reliability| Transactional consistency within domain boundaries and reliable integration handling.
Scalability| Optimize the modular monolith before considering independent service deployment.
Interoperability| Use documented interfaces and established standards where justified.
Accessibility| Treat accessibility as a product and design constraint.
Auditability| Preserve relevant accountability records independently of integration delivery.
Extensibility| Support new disciplines, providers, assessment methods, and integrations.
Recoverability| Define failure handling, backup, restoration, and operational recovery expectations.

---

3. Architectural Principles

3.1 Modular monolith first

EngHub starts as a modular monolith: one deployable application organized into independently governed domain modules.

Each module must have:

- A defined business responsibility.
- An explicit ownership boundary.
- A documented domain model.
- A controlled data boundary.
- Public application interfaces.
- Defined events and integration contracts where required.
- Unit and integration tests for its invariants.
- Explicit authorization requirements.
- Documented dependencies on other modules.

Modules must not access another module's private implementation, repositories, or authoritative tables directly.

Service extraction is a later option. It requires demonstrated operational, scaling, deployment, security, or organizational justification.

3.2 Domain ownership

Each authoritative business record has one owning domain.

The owning domain is responsible for:

- Its record lifecycle.
- Its business invariants.
- Its authoritative state transitions.
- Its data validation rules.
- Its public application contracts.
- Its domain events.
- Its data retention and deletion requirements, subject to platform-wide policy.

Other modules may reference public identifiers and consume approved contracts. They must not independently mutate another domain's authoritative data.

3.3 Explicit authorization

Authentication establishes caller identity. Authorization determines whether that caller may perform an action on a specific resource in a specific context.

Authorization must be enforced at trusted application boundaries and protected data-access paths.

The architecture distinguishes:

- Authentication identity.
- Platform roles and permissions.
- Organization memberships and roles.
- Resource ownership.
- Resource-specific authorization policies.
- Delegated authority.
- Professional qualifications.
- Discipline-specific assessor authorization.

These concepts must not be treated as interchangeable.

A role assignment alone does not establish professional expertise, institutional verification, or permission to perform every action within a domain.

3.4 Evidence and provenance

Evidence must retain its source, owner, timestamp, context, version, and relevant evaluation history.

A file hash can help detect content changes. It does not prove authorship, authenticity, or competency.

Evidence and artifacts are separate concepts. An artifact is a work product or reference. Evidence is an artifact or observation evaluated in a defined context to support a claim.

3.5 Versioned definitions

Published educational content, competency frameworks, assessments, rubrics, governance policies, and credential definitions must preserve the versions used by historical learner and evaluation records.

Changes that affect historical interpretation must create new versions rather than silently modifying published definitions.

3.6 Permission-aware discovery

Search indexes and read projections are derived data. They must not become authorization authorities or expose records that the caller cannot access through the owning domain.

Search access and direct resource access must both respect current authorization.

3.7 Reliable cross-domain consistency

Cross-domain workflows must use explicit application contracts and reliable integration mechanisms.

A module must not access another module's storage directly to complete a workflow.

Operations spanning several domains must identify:

- The workflow owner.
- Each authoritative state owner.
- Required state transitions.
- Transaction boundaries.
- Event and message dependencies.
- Retry and idempotency behavior.
- Partial-failure handling.
- Compensation or manual recovery.
- User-visible pending and failure states.

3.8 No premature distribution

Network boundaries, distributed transactions, independently deployed services, and additional operational complexity must not be introduced without a demonstrated need.

A modular monolith may use multiple application instances and background workers without becoming a microservices architecture.

3.9 Explicit technical decisions

Architectural constraints and technology selections are different.

The architecture may require reliable event publication, controlled file delivery, or module dependency enforcement without selecting a particular library, provider, or infrastructure product.

Implementation mechanisms must be selected through the appropriate technology decision or Architecture Decision Record (ADR).

---

4. System Context

4.1 System boundary

EngHub is the system of record for its own accounts, organizations, learning records, assessments, evidence references, competency decisions, professional profiles, communities, opportunities, governance records, and audit history, subject to approved product and data policies.

External systems remain authoritative for the information and services they own.

Examples include:

- External identity providers.
- Email delivery providers.
- Object-storage infrastructure.
- External learning providers.
- Credential ecosystems.
- External professional or licensing authorities.
- Future payment providers, subject to separate product and compliance decisions.

EngHub must preserve the distinction between information it creates or verifies and information supplied by external parties.

4.2 External actors

Actor| Primary interaction
Visitor| Browses public information, catalogs, communities, and opportunities.
Learner| Enrolls in learning, completes activities, and submits evidence.
Educator| Authors and manages educational content and activities.
Assessor| Evaluates submissions within an authorized discipline and assessment scope.
Organization administrator| Manages organization membership, roles, and authorized resources.
Content reviewer| Reviews content against governance and publication policies.
Community moderator| Reviews reports and applies authorized moderation actions.
Opportunity publisher| Publishes and maintains opportunity information.
Platform administrator| Performs authorized platform-level governance and administration.
External identity provider| Authenticates users through an approved federation protocol.
Email provider| Delivers verification, recovery, and notification messages.
Object-storage provider| Stores file objects under EngHub-controlled access policies.
External integration| Exchanges approved data through documented interfaces.
External credential authority| Issues or verifies qualifications outside EngHub.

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
2. Application layer: Use cases, module-owned application services, workflow orchestration, input validation, and transaction coordination.
3. Domain layer: Business rules, entities, aggregates, policies, and domain events.
4. Infrastructure layer: Persistence, object storage, search adapters, messaging, email, and external integrations.
5. Operational foundation: Configuration, secrets, observability, deployment, backup, recovery, and security operations.

Dependencies should point toward domain policy. Domain modules must not depend on specific user-interface frameworks or infrastructure vendors.

5.2 Logical component view

flowchart TB
    Clients[Web and Approved Clients]
    Entry[Application Entry and Request Controls]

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

    Infrastructure[Infrastructure Adapters]
    Database[(Relational Persistence)]
    Objects[(Object Storage)]
    Providers[External Providers]
    Workers[Background Processing]
    Observability[Operational Observability]

    Clients --> Entry
    Entry --> Identity
    Entry --> Education
    Entry --> Learning
    Entry --> Assessment
    Entry --> Professional
    Entry --> Economic
    Entry --> Community

    Core <--> Infrastructure
    Infrastructure <--> Database
    Infrastructure <--> Objects
    Infrastructure <--> Providers
    Infrastructure <--> Workers
    Core --> Observability
    Workers --> Observability

The component view is logical. It does not mean every module is a separate process, database, or deployable service.

It also does not imply that every listed module must be implemented in the initial release.

5.3 Experience layer

The experience layer presents capabilities according to user identity, organization memberships, permissions, and resource visibility.

It must:

- Avoid embedding authoritative business rules in the client.
- Treat client-supplied identifiers and state as untrusted.
- Handle authorization failures without disclosing restricted resource details.
- Support accessible interaction patterns.
- Distinguish self-declared, assessed, verified, and externally recognized information.
- Use documented application interfaces rather than direct data-store access.
- Avoid treating hidden controls as security enforcement.
- Present pending and failed asynchronous operations accurately.

The initial client technology remains a separate technology decision.

5.4 Application layer

The application layer coordinates user-facing use cases.

Application services are owned by the modules that expose the corresponding use cases. A module may provide public application operations for other modules to consume.

The application layer is responsible for:

- Validating request shape and application-level constraints.
- Resolving caller identity and trusted authorization context.
- Invoking domain operations through public module interfaces.
- Coordinating workflows across modules.
- Establishing transaction boundaries.
- Applying idempotency where repeated requests could create duplicate effects.
- Translating domain outcomes into stable application responses.
- Publishing integration events through reliable infrastructure.
- Handling partial workflow completion and recoverable failures.

Cross-domain orchestration must have an identifiable workflow owner. It may be implemented in a module-owned application service or an explicitly defined application workflow component.

There must not be an unrestricted central service layer that becomes the owner of every domain's business rules.

Application services coordinate domain behavior. They must not become a second location for domain invariants.

5.5 Domain layer

The domain layer owns business invariants and state transitions.

It must remain independent of delivery frameworks, persistence vendors, and external service implementations.

A domain module exposes only the operations and data contracts required by other modules. Internal entities, repositories, persistence mappings, and implementation details remain private to the owning module.

5.6 Infrastructure layer

Infrastructure implements the interfaces required by application and domain layers.

It includes:

- Relational persistence.
- Object and media storage.
- Search indexing and retrieval adapters.
- Email and notification delivery.
- External identity federation.
- Background job execution.
- Integration event delivery.
- Transactional event publication mechanisms.
- Logging, metrics, and tracing.

Infrastructure failures must be observable and must not silently produce successful business outcomes.

---

6. Domain Architecture and Ownership

6.1 Domain map

The following domains describe the long-term logical architecture.

Their inclusion in this map does not authorize implementation in R1.

Domain| Primary responsibility| Authoritative ownership
Identity and Access| Account identity, authentication, sessions, and shared authorization capabilities.| Accounts, credential references, sessions, platform role assignments, shared authorization infrastructure.
Organizations| Organizational identity, membership, and administration.| Organizations, memberships, invitations, organization roles, verification records.
Taxonomy and Competencies| Governed classification and competency definitions.| Disciplines, subject areas, topics, concepts, frameworks, outcomes, and versions.
Education and Content| Educational authoring, ownership, review, publication, and provider catalogs.| Courses, modules, lessons, content resources, versions, provider catalogs, authoritative catalog entries.
Learning Delivery| Enrollment, learning access, activity participation, and progress.| Enrollments, learning-path instances, activity attempts, progress records, completion records.
Assessment and Verification| Assessment definitions, submissions, evidence evaluation, and competency decisions.| Assessments, rubrics, submissions, evidence records, evaluation decisions, competency claims, verification records.
Credentials| Issuance, lifecycle, and controlled verification of credentials.| Credential definitions, issuance records, credential status, revocation, and disclosure records.
Professional Development| Professional identity, portfolios, developmental relationships, and career growth.| Professional profiles, portfolio organization, experience records, mentorship relationships.
Economic Participation| Opportunity publication and future commercial engagement.| Opportunity listings, publisher terms, opportunity status, future engagement records where approved.
Community and Knowledge| Communities, discussions, Q&A, knowledge resources, and contribution governance.| Communities, memberships, discussions, answers, knowledge resources, moderation cases.
Discovery and Search| Unified discovery across authorized resources.| Search projections, indexing metadata, query orchestration, relevance configuration.
Notifications| Notification preferences and delivery lifecycle.| Notification records, delivery attempts, channel preferences, templates.
Administration and Governance| Platform-wide governance policies and administrative workflows.| Governance policies, policy versions, administrative actions, review assignments, governance cases.
Audit and Reporting| Accountability records and authorized operational reporting.| Audit records, reporting definitions, report execution and access records.
Media and Files| File lifecycle, metadata, validation, and storage integration.| File metadata, storage references, validation results, processing records, file access records.

This map establishes logical ownership. It does not require one physical package, schema, or service per domain.

6.2 Identity and Access

Purpose: Establish the identity and shared authorization foundation used across EngHub.

Responsibilities:

- Account registration and lifecycle.
- Authentication and session management.
- Password recovery and security controls.
- Federated identity integration when approved.
- Platform-level role and permission assignment.
- Shared authorization interfaces and policy evaluation infrastructure.
- Authentication and authorization security events.

Ownership boundaries:

- Identity and Access owns account identity and authentication state.
- Organizations owns organization membership and organizational roles.
- Resource-owning domains define their resource-specific authorization requirements.
- Assessment and Verification owns assessor qualification and authorization records.
- Administration and Governance owns platform-wide governance policies and their lifecycle.
- Identity and Access provides shared authorization capabilities but does not own every domain's business rules or resource permissions.
- Professional profiles are not authentication accounts.

The shared authorization capability evaluates trusted context. It must not become an unrestricted owner of business permissions, domain expertise, or resource lifecycle.

6.3 Organizations

Purpose: Represent institutions, companies, professional associations, and other organizational participants.

Responsibilities:

- Organization registration and lifecycle.
- Membership and invitation management.
- Organization-level role assignments.
- Organizational profile and visibility.
- Ownership relationships for organizational resources.
- Organization deactivation and archival.
- Organization verification records where approved.

Boundaries:

- Organization membership does not grant access to every organization resource.
- Resource ownership remains with the domain that owns the resource.
- Institutional verification requires a separately defined authority and workflow.
- An individual may belong to multiple organizations.
- Organization roles do not automatically grant platform-wide administrative privileges.
- Organization membership and role changes must be reflected in authorization decisions using current trusted information.

6.4 Taxonomy and Competencies

Purpose: Provide governed classification and reusable competency definitions across disciplines.

Responsibilities:

- Discipline and subject-area hierarchy.
- Topics and concepts.
- Competency frameworks and capabilities.
- Learning outcomes and prerequisite relationships.
- Taxonomy and framework versioning.
- Historical references and change traceability.
- Governed cross-disciplinary mappings.

The taxonomy hierarchy is:

Discipline
└── Subject Area
    └── Topic
        └── Concept

Competency frameworks define capabilities and measurable outcomes. They are related to taxonomy entries but are not the same data structure.

Boundaries:

- Taxonomy owns canonical definitions and identifiers.
- Education references taxonomy and competency versions.
- Assessment references the exact competency and framework versions used for evaluation.
- Discovery uses taxonomy data for classification and filtering.
- Discipline-specific governance may extend shared definitions without silently changing historical records.
- A taxonomy classification does not independently prove competency.

6.5 Education and Content

Purpose: Support the creation, governance, publication, and provider-managed catalogs of structured educational content.

Responsibilities:

- Course and learning-path definitions.
- Modules, lessons, activities, and educational resources.
- Content authoring and ownership.
- Provider-managed catalogs.
- Authoritative catalog entries.
- Review and approval workflows.
- Publication and version lifecycle.
- Content ownership and licensing metadata.

The educational content model is hybrid. It combines structured courses and learning paths with practical activities, projects, assessments, and supported external learning resources.

Content governance is also hybrid:

- Contributors may include EngHub, institutions, educators, industry partners, and approved contributors.
- Ownership, authoring, review, approval, and publication are separate responsibilities.
- EngHub establishes platform-wide standards and governance.
- Organizations manage authorized content and catalogs within those standards.

Published content versions are immutable. Changes create new versions. Historical learner records reference the version actually used.

Catalog ownership model:

Concept| Owner| Responsibility
Provider catalog| Education and Content| Provider-managed catalog definition and lifecycle.
Provider catalog entry| Education and Content| Authoritative provider resource reference, metadata, and publication state.
Search projection| Discovery and Search| Derived representation for unified discovery.
Search index| Discovery and Search| Retrieval, filtering, and indexing infrastructure.

A provider catalog entry is an authoritative catalog record. A search projection is a derived discovery representation.

The two concepts must not be treated as interchangeable. Discovery projections must be rebuildable from authoritative provider catalog records and other approved source data.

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
- Learning team participation where approved.

Learning delivery is hybrid. It may include structured self-paced courses, interactive exercises, browser-based activities, isolated practical environments, simulations, physical or field activities, instructor-led sessions, and engineering projects.

Delivery modality is separate from the educational offering definition. A course may use more than one delivery modality.

Boundaries:

- Education owns course and learning-path definitions.
- Learning Delivery owns learner enrollment and progress state.
- Assessment owns formal assessment and competency evaluation.
- Completing an activity or course does not automatically establish verified competency.
- Enrollment and access entitlement are separate concepts.
- Historical progress must retain the relevant content and offering versions.

6.7 Assessment and Verification

Purpose: Evaluate submitted work and evidence, then record defensible competency decisions.

Responsibilities:

- Assessment definition and versioning.
- Rubric and evaluation criteria versioning.
- Assessment attempts and submissions.
- Evidence provenance and version history.
- Automated and human evaluation.
- Assessor qualification and scope enforcement.
- Competency claims and verification decisions.
- Competency records.
- Reassessment and appeal capabilities when approved.

Assessment is hybrid. It supports automated evaluation, human evaluation, and combined workflows.

The conceptual verification flow is:

1. A learner makes a competency claim.
2. The learner supplies evidence or completes a required assessment.
3. The system validates submission requirements and provenance.
4. An authorized evaluator reviews the evidence.
5. The evaluator records a decision and its rationale.
6. Assessment and Verification records the resulting competency decision and status.
7. Credential eligibility is evaluated separately when applicable.

Proposed verification states include Pending, Under Review, Additional Evidence Required, Verified, Not Verified, Expired, Revoked, and Superseded. The final state model requires domain validation.

Evidence and artifacts are different concepts:

- An artifact is a file, link, project output, or other work product.
- Evidence is an artifact or observation submitted and evaluated in a defined context to support a claim.

Evidence reuse across unrelated claims requires an explicit and auditable justification.

A verifier must have the qualifications and authorization scope required for the assessment. A role assignment alone does not establish expertise.

Ownership boundary:

Assessment and Verification owns competency claims, evaluation history, verification decisions, and competency records. Credentials owns the separate process of issuing and maintaining credentials that may reference those decisions.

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

- Assessment and Verification owns evaluation decisions and competency records.
- Credentials owns credential definitions, issuance, and credential lifecycle.
- Credential issuance references the applicable achievement and issuer.
- Credential issuance does not change the underlying competency decision.
- EngHub-issued credentials must not be presented as professional licensure or external accreditation unless an authorized external body grants that recognition.
- Public verification must disclose only permitted information.
- Private assessment evidence must not be exposed by default.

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
- Career development records.

Boundaries:

- Identity and Access owns the account.
- Professional Development owns the professional profile.
- Assessment and Verification owns evaluation and competency verification records.
- Credentials owns issued credential records.
- Portfolio entries reference source records and enforce ownership, licensing, confidentiality, and visibility constraints.
- Developmental mentorship belongs here.
- Paid mentorship and advisory services belong to Economic Participation.
- External qualifications must not be represented as EngHub-verified competencies without appropriate verification.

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
- Organizations own organizational identity and membership.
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
- Direct messaging and real-time communication must not be assumed while SD-004 remains unresolved.

6.12 Discovery and Search

Purpose: Provide unified discovery across authorized EngHub resources.

Searchable resources may include educational content and provider catalogs, taxonomy and competency definitions, communities and knowledge resources, professional profiles and portfolios, opportunities, and credentials where public disclosure is permitted.

Responsibilities:

- Indexing and query processing.
- Classification and filtering.
- Relevance configuration.
- Permission-aware result filtering.
- Index update and rebuild workflows.
- Search projection lifecycle and freshness tracking.

The owning domain remains the source of truth. Search documents are projections and must be rebuildable.

Authorization must be enforced at query time or through an equivalent policy-safe retrieval design. Index filtering alone must not be treated as the only security boundary.

Direct access to a search result must re-check authorization against its owning domain. Visibility changes, deletion, withdrawal, and access revocation must be reflected in discovery behavior.

The initial search implementation is a technology decision. Relational search may be sufficient for the first release. A dedicated search engine requires measured justification.

6.13 Notifications

Purpose: Inform users about relevant security, learning, assessment, professional, community, and opportunity events.

Responsibilities:

- Notification preferences.
- In-app notification records.
- Email delivery where approved.
- Delivery attempts and outcomes.
- Template and channel management.
- Retry and failure handling.

Notifications are delivered from authorized integration events or application workflows. They must not expose passwords, authentication secrets, private assessment information, or data the recipient cannot access.

A notification is not the authoritative business record. It must provide a controlled reference to the relevant resource where appropriate.

The communication model is unresolved. Notification delivery must not be interpreted as approval for direct messaging, chat, or real-time communication.

6.14 Administration and Governance

Purpose: Provide controlled administration and enforce platform-wide governance.

Responsibilities:

- Administrative roles and access.
- Platform-wide governance policies.
- Discipline governance coordination.
- Content review policy.
- Moderation policy and escalation configuration.
- Administrative workflows.
- Takedown and rights-holder complaint processes.
- Policy versioning and traceability.

Boundaries:

- Administration and Governance owns platform-wide governance policies and their lifecycle.
- Domain-specific policies remain owned by the relevant domain where they govern its business rules.
- Resource-owning domains enforce applicable governance requirements in their operations.
- Platform administrators must not automatically receive authority to make discipline-specific professional or assessment decisions.
- Administrative access follows least privilege.
- Elevated actions require explicit authorization and audit records.

6.15 Audit and Reporting

Purpose: Preserve accountability and support authorized operational reporting.

Responsibilities:

- Security and authorization audit records.
- Administrative and governance actions.
- Assessment and credential lifecycle accountability.
- Relevant data-access records where policy requires them.
- Operational reporting.
- Controlled report access.
- Audit retention and access controls.

Audit records must preserve actor, timestamp, action, target, outcome, and relevant context where applicable.

They must be protected against unauthorized modification and must not unnecessarily duplicate sensitive information.

Audit retention, deletion exceptions, and access policies depend on the approved jurisdiction and retention schedule.

Reporting must enforce the requesting user's authorization and data-minimization requirements.

Audit records are distinct from domain events and integration events. Their separate responsibilities are defined in Section 8.7.

6.16 Media and Files

Purpose: Manage files referenced by educational, assessment, professional, community, and other product workflows.

Responsibilities:

- Upload initiation and validation.
- File metadata and object references.
- File type, size, and content validation.
- Malware scanning and quarantine integration.
- Controlled file delivery.
- Deletion and retention behavior.
- File processing and lifecycle records.
- Access logging where required.

Object storage holds file bytes. The owning domain retains responsibility for the business object and its authorization policy.

Media and Files manages storage references and file lifecycle. It does not independently authorize access to the parent business resource.

File access contract:

1. A user requests access to a file.
2. The owning application boundary resolves the parent resource.
3. The owning domain evaluates the user's current authorization against that resource.
4. Media and Files validates the file's lifecycle state, availability, and processing status.
5. The system provides controlled access to the stored object.
6. Security-relevant access outcomes are recorded where required.

A file must not become accessible solely because a user knows its identifier or storage location.

Predictable public object URLs must not expose private or restricted files.

Short-lived authorized access may be used where appropriate. If immediate revocation is required, the delivery mechanism must support it; a previously issued access URL must not be assumed to become invalid when a parent permission changes.

File scanning, quarantine, signed access, download mediation, and storage-provider selection require focused technical decisions.

---

7. Cross-Cutting Platform Capabilities

7.1 Identity and authorization model

Authorization combines identity, roles, resource attributes, relationship context, workflow state, and requested action.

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
- Delegated authority.
- Relevant resource relationships.

The architecture supports a combination of role-based access control (RBAC) and attribute-based access control (ABAC). The final policy model and evaluation implementation require a dedicated decision.

Authorization ownership:

Responsibility| Owner
Account identity and authentication| Identity and Access
Shared authorization interfaces and evaluation infrastructure| Identity and Access
Platform role assignment| Identity and Access
Organization membership and organization roles| Organizations
Platform-wide governance policies| Administration and Governance
Domain-specific business policies| Relevant resource-owning domain
Assessor qualifications and authorization scope| Assessment and Verification
Resource-specific access requirements| Resource-owning domain
Enforcement of protected operations| Every domain's application boundary

The shared authorization capability evaluates trusted information. It does not independently invent resource permissions or replace domain-owned business rules.

Every domain operation that reads or changes protected data must enforce authorization.

Authorization must be evaluated again when a resource is accessed through search, API, file delivery, notification links, exports, or other indirect paths.

Default access must be denied unless an applicable policy explicitly permits the operation.

7.2 Multi-tenancy and organizational isolation

Organizations are first-class participants, but organization membership alone does not define a tenant boundary.

The initial tenancy model must distinguish:

- Platform-wide resources.
- Organization-owned resources.
- Organization-restricted resources.
- Individually owned resources.
- Public resources.
- Private resources.
- Unlisted resources.
- Restricted resources shared through explicit authorization.

Tenant isolation requirements must be defined for each resource type.

Shared database storage does not remove the need for explicit organization and resource authorization.

A module must not assume that an organization identifier supplied by a client proves membership, ownership, or authority.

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

Published definitions must not be silently modified in place.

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
- Retention classification and applicable lifecycle policy.

Evidence provenance does not, by itself, prove authorship or authenticity. Discipline-specific verification procedures must define how those claims are evaluated.

Evidence retention and deletion must follow approved product, legal, and jurisdictional requirements.

7.5 Domain events

Domain events describe meaningful state changes inside their owning domain.

Examples include:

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

Domain events are internal domain facts. They are not automatically public integration contracts or audit records.

7.6 Integration events

Integration events are explicit, versioned contracts published for consumers outside the owning module.

An integration event must identify:

- Unique event identifier.
- Event type.
- Event schema version.
- Occurrence timestamp.
- Owning source domain.
- Aggregate or resource identifier.
- Correlation identifier where applicable.
- Relevant business data.
- Data classification.
- Contract version and compatibility expectations.

Events must not contain unnecessary personal data, confidential information, or secrets.

Consumers must tolerate duplicate delivery and out-of-order arrival where applicable.

An integration event indicates that the source domain published a business fact. It does not prove that a downstream consumer completed its work.

7.7 Audit records

Audit records preserve accountability for relevant actions and outcomes.

They are separate from domain events and integration events.

Record type| Primary purpose| Owner
Domain event| Represent a meaningful state transition within a domain.| State-owning domain
Integration event| Communicate a versioned business fact to other modules or external consumers.| Publishing domain
Audit record| Preserve accountability and traceability for relevant actions.| Audit and Reporting, with source-domain responsibility for generating required audit information

An event may cause an audit record to be created, but event delivery must not be the sole guarantee that a required audit record exists.

Security-sensitive, administrative, governance, and competency-verification actions must preserve the audit information required by approved policy.

Audit retention, access, integrity, and deletion rules must be defined separately from integration event retention.

7.8 Background processing

Long-running or retryable work should execute outside the interactive request path when appropriate.

Examples include:

- Email delivery.
- Search indexing.
- File scanning and processing.
- Report generation.
- Bulk operations.
- Integration synchronization.
- Credential status checks.
- External provider synchronization.

Background jobs must have:

- Explicit ownership.
- Defined input and output contracts.
- Retry limits and backoff behavior.
- Idempotency behavior.
- Failure visibility.
- Dead-letter or equivalent failure handling where appropriate.
- Recovery procedures.
- Observability and correlation identifiers.

A background job must not silently convert a failed operation into a successful business outcome.

---

8. Data Architecture

8.1 Data ownership

Each domain owns the authoritative records required for its business responsibility.

Other domains may store references, snapshots, or projections for a specific purpose. Such copies must identify their source, purpose, and update strategy.

Cross-domain reads must use:

- Published application interfaces.
- Approved query contracts.
- Explicitly maintained read projections.

Direct access to another domain's private tables or repositories is prohibited.

8.2 Logical persistence model

The proposed persistence foundation is:

- PostgreSQL: Primary relational persistence for transactional domain records.
- Object storage: Binary files and media.
- Search projections: Derived search documents, initially eligible to use relational search capabilities.
- Background processing: Durable execution of asynchronous work and integration tasks.

These are logical choices. Database schema design, deployment topology, provider selection, and operational configuration belong to technology and engineering decisions.

8.3 Database ownership and isolation

The database organization strategy remains an open technical decision.

Regardless of whether domains use separate schemas or another organization strategy, these rules apply:

1. Each domain owns its authoritative tables and migrations.
2. Other domains must not write directly to those tables.
3. Other domains must not import private persistence models or repositories.
4. Cross-domain reads must use approved application interfaces or explicitly maintained projections.
5. Database constraints must protect data integrity but must not replace application authorization.
6. Shared database infrastructure must not imply shared data ownership.
7. Schema changes must be coordinated through the owning domain.
8. Data migration must preserve domain invariants and historical references.

A separate schema per domain may be evaluated through an ADR. It is not an approved requirement of this architecture version.

8.4 Data classification

Classification| Examples| Default handling
Public| Published courses, public opportunities, public profiles.| Discoverable according to publication and visibility policy.
Internal| Draft content, internal operational records.| Restricted to authorized users and staff.
Confidential| Private portfolios, organization records, unpublished work.| Access limited to explicitly authorized parties.
Sensitive| Personal data, private assessment evidence, identity and security records.| Strong access controls, minimization, and purpose limitation.
Secret| Password material, tokens, private keys, integration credentials.| Never exposed in ordinary responses, logs, or notifications.

The final classification policy must align with the initial jurisdiction and applicable legal obligations.

8.5 Data lifecycle

Data lifecycle controls must cover:

1. Creation and ownership.
2. Validation and classification.
3. Access and authorized processing.
4. Versioning and retention.
5. Archival where applicable.
6. Deletion or anonymization.
7. Legal or policy-based retention exceptions.
8. Audit of lifecycle actions.

Evidence, assessment records, credentials, audit records, and personal data may have different retention obligations.

A single global deletion rule is insufficient.

The retention policy must distinguish deletion of an authoritative record, removal of derived projections, retention of legally required audit information, and removal of underlying file objects.

8.6 Consistency boundaries

Strong transactional consistency should be used within a domain's own transaction boundary.

Cross-domain workflows should avoid distributed transactions.

Where multiple domains must react to a state change, use explicit workflow orchestration and reliable event delivery.

A workflow must define:

- The authoritative state owner.
- The sequence of domain operations.
- Transaction boundaries.
- Retry and idempotency behavior.
- Partial-failure handling.
- Compensation or manual recovery where necessary.
- User-visible pending and failure states.

A cross-domain workflow must not claim atomic completion when independent operations can fail separately.

8.7 Reliable event publication

Where an authoritative state change requires reliable integration event publication, the state change and the corresponding event-publication record must be committed atomically within the owning domain's transaction boundary.

A transactional outbox or an equivalent mechanism must be evaluated and selected through an ADR.

The implementation must ensure:

- A committed state change cannot silently lose its required integration event.
- An uncommitted state change cannot publish an event as though it succeeded.
- Event publication can resume after temporary infrastructure failure.
- Duplicate publication is safe for consumers.
- Publication failures are observable and recoverable.
- Event payloads follow approved data classification and minimization rules.

The specific outbox implementation, publisher, broker, or background processing technology remains a technical decision.

8.8 Derived data and projections

Search indexes, dashboards, reporting aggregates, and read-optimized views are derived data.

They must:

- Identify their authoritative source.
- Define update and rebuild behavior.
- Avoid becoming the only record of a business decision.
- Respect deletion and visibility changes.
- Apply authorization before disclosure.
- Expose freshness limitations where relevant.
- Tolerate duplicate and out-of-order updates.
- Support controlled recovery and rebuilding.

A projection must never become an alternative authority for a domain-owned business decision.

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
- Use another domain's private data structures as an integration contract.
- Bypass the owning domain's authorization requirements.

9.2 Learning-to-verification flow

sequenceDiagram
    actor Learner
    participant Learning as Learning Delivery
    participant Assessment as Assessment and Verification
    participant Media as Media and Files
    participant Audit as Audit and Reporting
    participant Notifications

    Learner->>Learning: Complete practical activity
    Learning->>Learning: Record activity completion
    Learning->>Learning: Publish required completion event
    Learner->>Assessment: Submit assessment attempt
    Assessment->>Media: Request file validation and reference
    Media-->>Assessment: Return file validation result
    Assessment->>Assessment: Create submission and evaluation task
    Assessment->>Audit: Record required audit information
    Assessment-->>Learner: Return submission status
    Assessment->>Notifications: Request status notification
    Notifications-->>Learner: Notify when appropriate

The flow is illustrative.

Learning Delivery owns activity completion. Assessment and Verification owns assessment submission and evaluation. Media and Files manages file validation and storage. Audit and Reporting preserves required accountability records.

The final implementation must define which operations are synchronous and which are asynchronous, including failure and retry behavior.

9.3 Content publication flow

1. An authorized contributor creates or updates a content draft.
2. Education and Content validates ownership and required metadata.
3. The content enters the configured review workflow.
4. An authorized reviewer evaluates the exact content version.
5. An authorized publisher approves publication.
6. The published version becomes immutable.
7. Education and Content commits the publication state and required event-publication record.
8. Discovery and Search updates its catalog and search projections.
9. Notifications inform subscribed users where policy and preferences permit.

Discovery must not expose content before its publication state permits access.

A failed discovery update must not reverse an already committed content publication. The projection must be retried or rebuilt through a recoverable process.

9.4 Opportunity publication flow

1. An authorized publisher creates an opportunity.
2. Economic Participation validates required fields and publisher authority.
3. Governance applies the configured moderation policy.
4. The opportunity becomes published or remains restricted.
5. Economic Participation publishes the required integration event.
6. Discovery indexes permitted public fields.
7. Users search and view the opportunity under its visibility rules.
8. Reports and moderation actions remain traceable.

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
- Correlation and observability requirements.
- Failure recovery and support ownership.

Contracts must expose only the information required by consumers.

Breaking changes require an explicit compatibility and migration strategy.

9.6 External integrations

External integrations must be isolated behind adapters or provider interfaces.

Potential integrations include:

- Identity federation through approved standards such as OpenID Connect.
- Email delivery.
- Object storage.
- External learning resources.
- Credential verification ecosystems.
- Future payment providers after separate product, architecture, and compliance decisions.

A provider outage must not corrupt authoritative domain records.

Integration failures must be visible, recoverable, and isolated from unrelated domain operations where possible.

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
- Safe file handling and controlled delivery.
- Protection against cross-organization data exposure.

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
- Delegated access and expired grants.
- Access after account suspension or deactivation.

Authorization must use trusted server-side context. Client-provided role, membership, ownership, or visibility values must not be treated as authoritative.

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
- Prevent unnecessary personal information from entering event payloads, logs, and projections.

10.4 Intellectual property and confidentiality

Portfolio, project, educational, research, and community resources may contain third-party or jointly owned material.

The system must preserve:

- Ownership and attribution metadata.
- License and reuse conditions.
- Confidentiality restrictions.
- Contributor and team permissions.
- Publication approval.
- Takedown and rights-holder complaint workflows.
- Evidence of applicable consent or authorization where required.

A user's ability to upload a file does not establish ownership or publication rights.

10.5 Threat modeling

Threat modeling must be completed for critical workflows before production release.

Priority areas include:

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
- Unauthorized file access through stale or exposed access links.
- Abuse of administrative and delegated privileges.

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
- Out-of-order integration events.
- Partial completion of multi-domain workflows.
- File scanning and quarantine failures.
- Audit delivery or persistence failures.

The system must distinguish a completed operation from a pending asynchronous operation.

A failed notification must not silently reverse a successful business operation. A failed required audit operation must follow the defined security and compliance policy rather than being silently ignored.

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
- Authorization evaluation.
- Projection update and rebuild workloads.

11.3 Scalability

The initial architecture should scale through:

- Efficient database access and indexing.
- Stateless application instances where practical.
- Background processing for long-running tasks.
- Object storage for binary content.
- Caching only where invalidation and authorization are understood.
- Read projections for expensive cross-domain queries.
- Measured database and application optimization.

A modular monolith may be deployed with multiple application instances.

Horizontal scaling does not require splitting the system into microservices.

11.4 Service extraction criteria

A domain may be considered for independent deployment only when evidence demonstrates one or more of the following:

- Independent scaling needs that cannot be met efficiently within the monolith.
- Independent availability or fault-isolation requirements.
- Distinct deployment cadence or release ownership.
- Organizational ownership that justifies an independent service boundary.
- Regulatory or security isolation requirements.
- A stable domain contract and manageable data ownership transition.

Extraction must include a migration plan for:

- Data ownership.
- Integration contracts.
- Transaction and event handling.
- Observability.
- Operations and support.
- Security and authorization.
- Failure handling and recovery.
- Deployment and compatibility.

Service extraction is an architectural change, not a default optimization.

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
- Event publication and consumption status.
- File scanning and processing status.
- Security-relevant events.
- Audit processing health.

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
- Integration failure and recovery procedures.
- Background job monitoring and recovery.

Recovery time objectives (RTO) and recovery point objectives (RPO) require explicit business and operational decisions.

12.3 Environment separation

Development, test, staging, and production environments must have explicit separation of:

- Configuration.
- Secrets.
- Data access.
- External provider accounts.
- Deployment permissions.
- Observability policies.
- Administrative access.

Production data must not be copied into lower environments without an approved, privacy-safe process.

---

13. Deployment Architecture

13.1 Logical deployment units

The initial deployment is expected to contain:

- EngHub application.
- Relational database.
- Object-storage service.
- Background worker process.
- Scheduled task execution where required.
- External provider connections.
- Monitoring and logging infrastructure.

These units do not prescribe a cloud vendor, hosting provider, container platform, or orchestration technology.

The number and topology of deployment units remain subject to the approved technology and operational decisions.

13.2 Deployment view

flowchart TB
    Users[Users and Organizations]
    App[EngHub Application]
    Worker[Background Workers]
    DB[(Relational Database)]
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
- Background job recovery.
- Event publication recovery.
- Environment separation.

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
Architecture fitness tests| Enforce module dependency and ownership constraints.

The detailed test strategy and milestone acceptance requirements are defined in the architecture validation and foundational test strategy document.

14.2 Required negative and regression scenarios

Tests must go beyond successful workflows.

They must include:

- Missing and malformed input.
- Invalid state transitions.
- Duplicate requests and submissions.
- Replayed events.
- Unauthorized and cross-organization access.
- Stale or revoked permissions.
- Missing or deleted referenced resources.
- Out-of-order asynchronous events.
- Duplicate integration event delivery.
- External provider timeouts and failures.
- Partial workflow completion.
- File type, size, and content validation failures.
- File access after parent-resource permission changes.
- Version changes after a learner or assessor has started an activity.
- Retention and deletion edge cases.
- Search-index lag and stale projections.
- Failed event publication and recovery.
- Audit record access and integrity violations.
- Cross-domain write attempts.
- Unauthorized module dependency attempts.

14.3 Architecture fitness checks

Automated checks should enforce:

- No unauthorized dependency from one domain into another domain's internals.
- No direct cross-domain database writes.
- No cross-domain imports of private persistence models.
- No client-only authorization.
- No secrets in logs or committed configuration.
- No unversioned changes to immutable published definitions.
- No public search projection of restricted resources.
- Required audit records for sensitive operations.
- Idempotent integration event consumption.
- Required module-level tests and quality gates.
- Controlled file access through the owning resource boundary.

The specific tooling and enforcement mechanism belong in engineering standards and technology decisions.

---

15. R1 Architecture Alignment

15.1 Long-term architecture versus initial-release scope

The domain map in this document describes EngHub's long-term logical architecture.

It does not mean that every domain, capability, or workflow must be implemented in the initial release.

The approved product scope and accepted requirements determine implementation commitments.

A capability is eligible for implementation only when:

1. Its requirements have been accepted.
2. It is explicitly included in an approved release scope.
3. Its dependencies and relevant decisions are resolved.
4. Its domain ownership and interfaces are documented.
5. Its implementation-readiness criteria are satisfied.

15.2 R1 capability alignment

The following table describes architectural relationships to the proposed R1 scope. It is not an independent approval of scope.

Domain| Proposed R1 relationship| Architectural qualification
Identity and Access| Foundational candidate| Subject to accepted identity requirements, provider decisions, and authorization design.
Organizations| Foundational candidate| Subject to accepted organization and membership requirements.
Taxonomy and Competencies| Foundational candidate| Initial disciplines and framework governance remain subject to SD-001.
Education and Content| Foundational candidate| Provider catalogs, content governance, and publication must follow approved R1 requirements.
Learning Delivery| Foundational candidate| Delivery modalities and offering capabilities must remain within approved scope.
Assessment and Verification| Foundational candidate| Assessor authority, evidence requirements, and verification scope require approved decisions.
Credentials| Conditional| The domain remains part of the long-term architecture. Its independent R1 commitment must be established through accepted requirements and approved scope.
Professional Development| Proposed R1 candidate| Professional profiles and portfolio capabilities must follow approved scope; mentorship and advanced networking remain separately gated.
Economic Participation| Limited R1 candidate| Opportunity publication and discovery may be included; applications, engagement, payment, and settlement remain outside the proposed R1 boundary.
Community and Knowledge| Proposed R1 candidate| Initial discussion and knowledge capabilities must follow approved scope; advanced collaboration and real-time communication remain gated.
Discovery and Search| Foundational candidate| Must support only approved resources and enforce current authorization.
Notifications| Foundational candidate| Notification delivery does not imply approval for messaging or chat.
Administration and Governance| Foundational candidate| Initial workflows must be limited to approved governance and moderation requirements.
Audit and Reporting| Foundational candidate| Required audit capabilities must be implemented for approved security-sensitive and governance workflows.
Media and Files| Foundational candidate| File handling and access must be limited to approved resource workflows and retention rules.

The terms foundational candidate and proposed R1 candidate do not constitute implementation approval.

15.3 Deferred and conditional capabilities

The following must not be assumed to be part of R1 without explicit approval:

- Full commercial transaction processing.
- Payment processing, escrow, payouts, refunds, taxes, and financial settlement.
- Contract execution and commercial dispute resolution.
- Full recruitment or human resource management.
- Advanced social networking.
- Unrestricted direct messaging.
- Native real-time chat or video communication.
- Advanced collaboration workspaces.
- Advanced matching and recommendation capabilities.
- Full activation of every discipline in the long-term product vision.
- Independent deployment of every logical domain.

15.4 Unresolved communication decision

The communication model remains unresolved under product decision SD-004.

The architecture must not assume one of the following alternatives has been selected:

- Asynchronous-first communication.
- Integrated messaging and real-time communication.
- Hybrid asynchronous and real-time communication.

Notifications remain a separate capability.

Messaging boundaries, conversation records, message retention, moderation, real-time infrastructure, and communication authorization must not be designed as approved R1 commitments until SD-004 is resolved.

---

16. Architecture Decisions and Constraints

16.1 Established architectural direction

ID| Decision| Status
ARCH-001| Use a modular monolith as the initial application architecture.| Established direction; formal ADR required.
ARCH-002| Keep explicit domain ownership and module boundaries.| Established architectural constraint.
ARCH-003| Use shared identity and authorization capabilities.| Established direction; detailed policy model pending.
ARCH-004| Use PostgreSQL as the proposed primary relational data store.| Proposed; technology decision pending.
ARCH-005| Use object storage for binary files and media.| Established direction; provider pending.
ARCH-006| Use a federated hybrid catalog with provider-owned content and unified discovery.| Established product architecture decision.
ARCH-007| Use hybrid educational content governance and delivery.| Established product architecture decision.
ARCH-008| Use hybrid assessment and evidence-based competency verification.| Established product architecture decision.
ARCH-009| Integrate professional development and community capabilities.| Established product architecture decision.
ARCH-010| Treat search indexes and read projections as derived data.| Established architectural constraint.
ARCH-011| Do not require microservices or blockchain for the initial architecture.| Established architectural constraint.
ARCH-012| Separate domain events, integration events, and audit records.| Architectural constraint introduced in this revision.
ARCH-013| Require explicit ownership of authoritative data and prohibit direct cross-domain writes.| Architectural constraint.
ARCH-014| Require reliable publication of integration events for committed state changes where publication is required.| Architectural constraint; implementation decision pending.
ARCH-015| Keep shared authorization infrastructure separate from domain-owned business policies.| Architectural constraint introduced in this revision.

16.2 Decisions requiring Architecture Decision Records

The following topics require explicit decisions before affected implementation begins:

- Detailed RBAC and ABAC policy model.
- Organization tenancy and isolation strategy.
- Domain module and package dependency enforcement.
- Database schema ownership and migration strategy.
- Transactional outbox and event delivery mechanism.
- Background job and scheduling mechanism.
- Search implementation and indexing strategy.
- File scanning, processing, quarantine, and controlled delivery.
- Identity federation and supported providers.
- Credential interoperability standards.
- API versioning and external integration policy.
- Caching strategy and invalidation rules.
- Deployment platform and environment topology.
- Backup, restore, RTO, and RPO.
- Observability stack and operational ownership.
- Audit integrity and retention implementation.
- Authorization evaluation and policy administration implementation.

An ADR must document the context, alternatives, decision, rationale, consequences, and affected requirements.

16.3 Product decisions that constrain architecture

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

17. Risks and Mitigations

Risk| Impact| Mitigation
Unclear domain ownership| Data duplication and inconsistent rules.| Establish module ownership and public contracts before implementation.
Premature microservices| Unnecessary operational and integration complexity.| Start with a modular monolith and require evidence for extraction.
Cross-domain data access| Tight coupling and inconsistent state.| Enforce module interfaces and prohibit direct cross-domain writes.
Ambiguous authorization ownership| Conflicting policies and privilege escalation.| Separate shared authorization infrastructure from domain-owned policies and assignments.
Unreliable event publication| Missing downstream updates and inconsistent projections.| Require reliable event publication, idempotent consumers, and recovery procedures.
Audit and event conflation| Loss of accountability or incorrect retention behavior.| Maintain separate domain event, integration event, and audit record responsibilities.
Weak file access boundaries| Exposure of private user and organization data.| Require authorization through the owning resource boundary before file delivery.
Unclear evidence provenance| Reduced trust in competency decisions.| Define evidence metadata, versioning, and qualified evaluation.
Search data leakage| Unauthorized disclosure through discovery.| Use permission-aware indexing and re-check access at resource retrieval.
Uncontrolled content publication| Incorrect, unlicensed, or unsafe content.| Separate ownership, review, approval, and publication authority.
Unresolved communication scope| Overbuilding or incompatible interaction models.| Resolve SD-004 before designing messaging or real-time capabilities.
Unclear retention policy| Legal, privacy, and audit failures.| Resolve jurisdiction and evidence retention before production workflows.
External provider dependency| Interrupted user journeys.| Use adapters, retries, observability, and documented fallback behavior.
Excessive initial scope| Delayed delivery and incomplete workflows.| Implement approved end-to-end journeys and defer advanced capabilities.

---

18. Architecture Governance

18.1 Change control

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
10. Update affected domain and engineering documents.

A change to one document must not silently create conflicting ownership or implementation rules in another document.

18.2 Architecture Decision Records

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

An ADR is not an implementation authorization by itself. The relevant requirements and release scope must also be approved.

18.3 Implementation gate

A domain or capability may enter implementation only when:

- Relevant product requirements are accepted.
- The capability is included in an approved release scope.
- Domain ownership and boundaries are agreed.
- Required product and architecture decisions are resolved.
- Data ownership and authorization rules are documented.
- Interfaces and state transitions are defined.
- Acceptance criteria and test strategy are available.
- Operational and security implications are understood.
- Relevant architecture and engineering quality gates are established.

A domain may be logically defined before it is approved for implementation.

This architecture document alone does not authorize implementation.

---

19. Open Architecture Questions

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
11. What audit integrity and retention mechanisms are required by the selected jurisdiction?
12. Which file delivery approach satisfies access revocation and privacy requirements?
13. What event publication and consumer recovery guarantees are required for each critical workflow?

These questions should be resolved through focused architecture decisions.

They do not all need to be settled before every domain can be designed, but unresolved questions must be tracked against the capabilities they affect.

---

20. Architecture Validation Criteria

This document is ready for architecture approval when:

- The architecture is consistent with the approved product vision, requirements, and scope.
- Domain responsibilities and ownership are clear.
- Shared authorization responsibilities and domain policy ownership are explicit.
- Provider catalog records are distinct from discovery projections.
- Cross-domain data access rules are explicit and enforceable.
- Database ownership and migration responsibilities are documented.
- Cross-domain integration and event publication guarantees are defined.
- Domain events, integration events, and audit records have separate responsibilities.
- Authentication and authorization responsibilities are defined.
- Data classification, ownership, and lifecycle constraints are documented.
- Versioning and evidence provenance requirements are addressed.
- Search and file access respect current resource authorization.
- Application services and workflow ownership are explicit.
- Security, privacy, reliability, and operational concerns are represented.
- R1 implementation boundaries are consistent with approved scope.
- Unresolved product and architecture decisions have owners and resolution plans.
- Required ADRs are identified.
- The architecture can support the approved initial release without requiring premature distribution.
- The domain model and engineering standards are consistent with this architecture.

Architecture approval does not automatically accept the product requirements, release scope, or implementation readiness of individual domains.

---

21. References

- "EngHub README" (../../README.md)
- "Product Vision" (../product/product-vision.md)
- "Product Requirements" (../product/product-requirements.md)
- "Product Scope" (../product/scope.md)
- "Domain Model" (./domain-model.md)
- "Technology Stack" (../engineering/technology-stack.md)
- "Engineering Standards" (../engineering/engineering-standards.md)
- "Architecture Validation and Foundational Tests" (../engineering/architecture-validation-and-foundational-tests.md)
- "Open Badges 3.0" (https://www.imsglobal.org/spec/ob/v3p0/)
- "W3C Verifiable Credentials Data Model 2.0" (https://www.w3.org/TR/vc-data-model-2.0/)

---

22. Document Control

Attribute| Value
Document owner| EngHub Architecture Team
Document status| Draft for review
Document version| 1.1.0
Approval authority| Project owner
Approval status| Pending
Last updated| 2026-12-26

Change history

Version| Change
1.0.0| Initial system architecture proposal covering system context, logical architecture, domain ownership, cross-cutting capabilities, data architecture, integration, security, operations, deployment, testing, and governance.
1.1.0| Clarified authorization ownership, separated provider catalog records from discovery projections, strengthened module and database isolation, established reliable event-publication constraints, clarified workflow ownership, separated domain events from audit records, strengthened file-access authorization, and introduced explicit R1 architecture alignment.

---

End of document.
