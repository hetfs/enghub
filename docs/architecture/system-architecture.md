EngHub System Architecture

Document status: Draft for review
Document version: 2.1.1
Document owner: EngHub Architecture Team
Document type: System architecture
Repository: "hetfs/enghub"
Path: "docs/architecture/system-architecture.md"
Last updated: 2026-12-26
Approval status: Pending

---

1. Introduction

1.1 Purpose

This document defines the logical system architecture for EngHub. It establishes:

- System boundaries and architectural principles.
- Domain responsibilities and authoritative ownership.
- Shared platform capabilities.
- Module dependency and integration rules.
- Data ownership and consistency boundaries.
- Workflow orchestration and transaction contracts.
- Security, privacy, authorization, and audit requirements.
- Evidence integrity and competency verification guarantees.
- Deployment, reliability, and operational expectations.
- Architecture decisions and implementation gates.

This document describes the logical architecture. It does not finalize the technology stack, approve unresolved product decisions, or authorize implementation of unapproved requirements.

1.2 Relationship to product and engineering documents

Document| Responsibility
"README.md"| Repository orientation and project overview.
"docs/product/product-vision.md"| Long-term product direction, pillars, journeys, and non-goals.
"docs/product/product-requirements.md"| Functional and non-functional requirements.
"docs/product/scope.md"| Authoritative release boundaries, exclusions, and prioritization.
"docs/architecture/system-architecture.md"| Logical architecture, domain boundaries, and architectural constraints.
"docs/architecture/domain-model.md"| Domain concepts, ownership, invariants, states, and events.
"docs/engineering/technology-stack.md"| Technology selections and technical dependencies.
"docs/engineering/engineering-standards.md"| Implementation, testing, security, and engineering quality requirements.
"docs/engineering/architecture-validation-and-foundational-tests.md"| Architecture validation, test strategy, and milestone acceptance criteria.
Architecture Decision Records| Specific decisions, alternatives, rationale, consequences, and approval status.

The architecture must remain consistent with accepted requirements and approved release scope.

A capability described in this document is not automatically an R1 commitment. A proposed ADR is not an approved implementation constraint. An architectural requirement is not considered enforced merely because it is documented.

1.3 Established architectural direction

EngHub retains these architectural directions:

- Modular monolith as the initial application architecture.
- Explicit domain ownership and controlled module boundaries.
- Shared identity and authorization infrastructure.
- PostgreSQL as the proposed primary relational data store.
- Object storage for binary files and media.
- Federated hybrid educational catalog.
- Hybrid educational content governance and learning delivery.
- Hybrid assessment and evidence-based competency verification.
- Integrated professional development and community capabilities.
- Permission-aware discovery.
- Reliable asynchronous integration.
- No microservices-first or blockchain dependency.

These directions do not approve every technology, provider, domain capability, or implementation mechanism.

1.4 Terminology

Term| Definition
Domain| A business capability area with defined responsibilities and rules.
Module| An implementation boundary that owns a cohesive part of the application.
Bounded context| A model boundary in which domain concepts have consistent meanings.
Aggregate| A consistency boundary that protects domain invariants.
Domain event| A statement that a meaningful state transition occurred within its owning domain.
Integration event| A versioned contract published for consumers outside its owning module.
Audit record| A durable accountability record of a relevant action or event.
Projection| Derived data optimized for reading, discovery, or reporting.
Authoritative record| A record maintained by the domain responsible for its lifecycle and business rules.
Evidence| A traceable artifact, observation, or record used to support an evaluation or competency claim.
Idempotency record| A durable record used to recognize and safely handle repeated operations.
Outbox record| A durable publication instruction committed with the authoritative state change.
Workflow owner| The capability responsible for coordinating a multi-step process.
PEP| Policy Enforcement Point: the trusted component that enforces an authorization decision and its obligations.
PDP| Policy Decision Point: the component that evaluates an authorization request against policy and trusted facts.
Status version| A monotonically increasing version identifying a resource's lifecycle status at a particular point.
Compensation| A subsequent domain operation that addresses an earlier committed operation that can no longer remain valid.

---

2. Architectural Drivers

2.1 Product drivers

EngHub supports five connected product pillars:

1. Education and Learning.
2. Competency Development and Verification.
3. Professional Growth and Development.
4. Earning and Economic Participation.
5. Community, Collaboration, and Knowledge.

The central product journey is:

Learn → Practice → Build → Verify → Showcase → Connect → Earn → Advance

This journey is not a mandatory linear workflow. Users may enter at different stages, repeat stages, or participate in multiple activities simultaneously.

2.2 System drivers

The architecture must:

- Support multiple engineering, technology, and applied disciplines.
- Connect structured learning with practical activities and evidence.
- Separate course completion from competency verification.
- Support organizational ownership and delegated governance.
- Protect personal, professional, educational, and assessment data.
- Provide permission-aware search and discovery.
- Support technical communities without becoming a general-purpose social network.
- Enable opportunity discovery without assuming a complete transaction marketplace.
- Preserve provenance, version history, and accountability.
- Support future integrations without premature service distribution.
- Allow new disciplines and competency frameworks without changing unrelated domain rules.
- Maintain explicit ownership of authoritative records.
- Support recoverable cross-domain workflows.
- Make consistency limitations explicit where independent domain transactions are involved.

2.3 Quality attributes

Attribute| Architectural response
Security| Authentication, explicit authorization policies, least privilege, and protected access paths.
Privacy| Purpose limitation, data minimization, explicit visibility, and controlled disclosure.
Maintainability| Cohesive modules, explicit ownership, stable contracts, and automated tests.
Reliability| Local transactional consistency and recoverable integration.
Scalability| Optimize the modular monolith before considering independent service deployment.
Interoperability| Documented interfaces and established standards where justified.
Accessibility| Accessibility is a product and design constraint.
Auditability| Durable accountability records separate from integration delivery.
Extensibility| Support new disciplines, providers, assessment methods, and integrations.
Recoverability| Defined failure handling, backup, restoration, and operational recovery expectations.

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
- Tests for its invariants.
- Explicit authorization requirements.
- Documented dependencies.

Modules must not access another module's private implementation, repositories, or authoritative tables directly.

Service extraction is a later option. It requires demonstrated operational, scaling, deployment, security, or organizational justification.

3.2 Domain ownership

Each authoritative business record has one owning domain.

The owning domain is responsible for:

- Its record lifecycle.
- Business invariants.
- Authoritative state transitions.
- Data validation.
- Public application contracts.
- Domain events and integration contracts.
- Data retention and deletion requirements, subject to platform-wide policy.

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

These concepts are not interchangeable. A role assignment does not establish professional expertise, institutional verification, or unrestricted resource access.

3.4 Evidence and provenance

Evidence must retain its source, owner, timestamp, context, version, and relevant evaluation history.

A file hash can help detect content changes. It does not prove authorship, authenticity, or competency.

An artifact is a work product or reference. Evidence is an artifact or observation evaluated in a defined context to support a claim.

Evidence reuse across unrelated claims requires an explicit and auditable justification.

3.5 Versioned definitions

Published educational content, competency frameworks, assessments, rubrics, governance policies, and credential definitions must preserve the versions used by historical learner and evaluation records.

Changes that affect historical interpretation must create new versions rather than silently modifying published definitions.

3.6 Permission-aware discovery

Search indexes and read projections are derived data. They must not become authorization authorities or expose records that a caller cannot access through the owning domain.

Search access and direct resource access must both respect current authorization.

3.7 Reliable cross-domain consistency

Cross-domain workflows use explicit application contracts and reliable integration mechanisms.

A workflow must identify:

- Workflow owner.
- Authoritative state owners.
- Required state transitions.
- Local transaction boundaries.
- Idempotency and deduplication behavior.
- Event and message dependencies.
- Retry and timeout behavior.
- Partial-failure handling.
- Compensation or manual recovery.
- User-visible pending and failure states.

A cross-domain workflow must not claim atomic completion when independent operations can fail separately.

3.8 No premature distribution

Network boundaries, distributed transactions, independently deployed services, and additional operational complexity must not be introduced without a demonstrated need.

Multiple application instances and background workers do not make the system a microservices architecture.

3.9 Explicit technical decisions

Architectural constraints and technology selections are different.

The architecture may require reliable event publication, controlled file delivery, or module dependency enforcement without selecting a particular library, provider, or infrastructure product.

Implementation mechanisms must be selected through the appropriate technology decision or ADR.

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
- Professional and licensing authorities.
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

The architecture has five layers:

1. Experience layer: Web and other approved client experiences.
2. Application layer: Use cases, module-owned application services, workflow orchestration, validation, and transaction coordination.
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
    Entry --> Core
    Core <--> Infrastructure
    Infrastructure <--> Database
    Infrastructure <--> Objects
    Infrastructure <--> Providers
    Infrastructure <--> Workers
    Core --> Observability
    Workers --> Observability

The component view is logical. It does not mean every module is a separate process, database, or deployable service. It does not imply that every listed module must be implemented in R1.

5.3 Experience layer

The experience layer presents capabilities according to user identity, organization memberships, permissions, and resource visibility.

It must:

- Avoid embedding authoritative business rules in the client.
- Treat client-supplied identifiers and state as untrusted.
- Handle authorization failures without disclosing restricted resource details.
- Support accessible interaction patterns.
- Distinguish self-declared, assessed, verified, and externally recognized information.
- Use documented application interfaces.
- Avoid treating hidden controls as security enforcement.
- Present pending and failed asynchronous operations accurately.

The initial client technology remains a separate technology decision.

5.4 Application layer

The application layer coordinates user-facing use cases.

Application services are owned by the modules that expose the corresponding use cases. A module may provide public application operations for other modules to consume.

Responsibilities include:

- Validating request shape and application-level constraints.
- Resolving caller identity and trusted authorization context.
- Invoking domain operations through public module interfaces.
- Coordinating workflows across modules.
- Establishing local transaction boundaries.
- Applying idempotency where repeated requests could create duplicate effects.
- Translating domain outcomes into stable application responses.
- Publishing integration events through reliable infrastructure.
- Handling partial workflow completion and recoverable failures.

Cross-domain orchestration must have an identifiable workflow owner. It may be implemented in a module-owned application service or an explicitly defined application workflow component.

There must not be an unrestricted central service layer that becomes the owner of every domain's business rules.

5.5 Domain layer

The domain layer owns business invariants and state transitions.

It remains independent of delivery frameworks, persistence vendors, and external service implementations.

A domain module exposes only the operations and data contracts required by other modules. Internal entities, repositories, persistence mappings, and implementation details remain private.

5.6 Infrastructure layer

Infrastructure implements interfaces required by application and domain layers.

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

The following domains describe the long-term logical architecture. Inclusion does not authorize implementation in R1.

Domain| Primary responsibility| Authoritative ownership
Identity and Access| Account identity, authentication, sessions, and shared authorization infrastructure.| Accounts, credential references, sessions, platform role assignments, authorization infrastructure.
Organizations| Organizational identity, membership, and administration.| Organizations, memberships, invitations, organization roles, verification records.
Taxonomy and Competencies| Governed classification and competency definitions.| Disciplines, subject areas, topics, concepts, frameworks, outcomes, and versions.
Education and Content| Educational authoring, ownership, review, publication, and provider catalogs.| Courses, modules, lessons, content resources, versions, provider catalogs, authoritative catalog entries.
Learning Delivery| Enrollment, learning access, activity participation, and progress.| Enrollments, learning-path instances, activity attempts, progress and completion records.
Assessment and Verification| Assessment definitions, submissions, evidence evaluation, and competency decisions.| Assessments, rubrics, submissions, evidence records, evaluation decisions, competency claims and records.
Credentials| Issuance, lifecycle, and controlled verification of credentials.| Credential definitions, issuance records, status, revocation, and disclosure records.
Professional Development| Professional identity, portfolios, developmental relationships, and career growth.| Professional profiles, portfolio organization, experience records, mentorship relationships.
Economic Participation| Opportunity publication and future commercial engagement.| Opportunity listings, publisher terms, opportunity status, future engagement records when approved.
Community and Knowledge| Communities, discussions, Q&A, knowledge resources, and contribution governance.| Communities, memberships, discussions, answers, knowledge resources, moderation cases.
Discovery and Search| Unified discovery across authorized resources.| Search projections, indexing metadata, query orchestration, relevance configuration.
Notifications| Notification preferences and delivery lifecycle.| Notification records, delivery attempts, channel preferences, templates.
Administration and Governance| Platform-wide governance policies and administrative workflows.| Governance policies, policy versions, administrative actions, review assignments, governance cases.
Audit and Reporting| Accountability records and authorized operational reporting.| Audit records, reporting definitions, report execution and access records.
Media and Files| File lifecycle, metadata, validation, and storage integration.| File metadata, storage references, validation results, processing records, file access records.

This map establishes logical ownership. It does not require one physical package, schema, or service per domain.

6.2 Identity and Access

Purpose: Establish identity and shared authorization infrastructure.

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
- Resource-owning domains define resource-specific authorization requirements.
- Assessment and Verification owns assessor qualification and authorization records.
- Administration and Governance owns platform-wide governance policies and their lifecycle.
- Identity and Access provides shared authorization infrastructure but does not own every domain's business rules or resource permissions.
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
- Institutional verification requires separately defined authority and workflow.
- An individual may belong to multiple organizations.
- Organization roles do not automatically grant platform-wide administrative privileges.
- Membership and role changes must be reflected in authorization decisions according to the approved revocation contract.

Cross-domain deactivation is event-driven. Organizations publishes a deactivation request and consumes acknowledgments or status events. It must not directly mutate records owned by other domains.

6.4 Taxonomy and Competencies

Purpose: Provide governed classification and reusable competency definitions.

Responsibilities:

- Discipline and subject-area hierarchy.
- Topics and concepts.
- Competency frameworks and capabilities.
- Learning outcomes and prerequisite relationships.
- Taxonomy and framework versioning.
- Historical references and change traceability.
- Governed cross-disciplinary mappings.

Taxonomy hierarchy:

Discipline
└── Subject Area
    └── Topic
        └── Concept

Competency frameworks define capabilities and measurable outcomes. They are related to taxonomy entries but are not the same data structure.

Taxonomy owns canonical definitions and identifiers. Education, Learning, and Assessment reference the exact versions they use. A taxonomy classification does not independently prove competency.

6.5 Education and Content

Purpose: Support creation, governance, publication, and provider-managed catalogs.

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

Content governance is hybrid:

- Contributors may include EngHub, institutions, educators, industry partners, and approved contributors.
- Ownership, authoring, review, approval, and publication are separate responsibilities.
- EngHub establishes platform-wide standards and governance.
- Organizations manage authorized content within those standards.

Published content versions are immutable. Changes create new versions. Historical learner records reference the version actually used.

Provider catalog ownership:

Concept| Owner| Responsibility
Provider catalog| Education and Content| Provider-managed catalog definition and lifecycle.
Provider catalog entry| Education and Content| Authoritative provider resource reference, metadata, rights, and availability state.
Search projection| Discovery and Search| Derived representation for unified discovery.
Search index| Discovery and Search| Retrieval, filtering, and indexing infrastructure.

A provider catalog entry is an authoritative catalog record. A search projection is a derived discovery representation.

Provider availability and rights must be modeled separately from synchronization freshness. A temporary provider timeout may justify a stale indicator. A provider withdrawal, license revocation, deletion, or access revocation must prevent further discovery or delivery as required by the applicable rights policy. Stale metadata must never override an authoritative withdrawal or rights restriction.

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

Delivery may include self-paced courses, interactive exercises, browser-based activities, isolated practical environments, simulations, physical or field activities, instructor-led sessions, and engineering projects.

Education owns course and learning-path definitions. Learning Delivery owns enrollment and progress state. Assessment owns formal assessment and competency evaluation. Completing an activity or course does not automatically establish verified competency.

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

Assessment supports automated evaluation, human evaluation, and combined workflows.

The conceptual flow is:

1. A learner makes a competency claim.
2. The learner supplies evidence or completes a required assessment.
3. The system validates submission requirements and provenance.
4. An authorized evaluator reviews the evidence.
5. The evaluator records a decision and rationale.
6. Assessment records the competency decision and status.
7. Credential eligibility is evaluated separately when applicable.

Assessment owns competency claims, evaluation history, verification decisions, and competency records. Credentials owns credential definitions, issuance, and credential lifecycle.

Evidence eligibility is an enforced application boundary. Every operation that consumes evidence must use the Assessment-owned evidence eligibility interface defined in Section 8. It must not read Media's private persistence records or rely on a previously cached file status as a current authorization decision.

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

- Assessment owns evaluation decisions and competency records.
- Credentials owns credential definitions, issuance, and credential lifecycle.
- Credential issuance references the applicable achievement and issuer.
- Credential issuance does not change the underlying competency decision.
- EngHub-issued credentials must not be presented as professional licensure or external accreditation unless an authorized external body grants that recognition.
- Public verification discloses only permitted information.
- Private assessment evidence is not exposed by default.

Credentials consumes competency verification and invalidation events. It applies its own credential lifecycle policy when the referenced competency record is revoked, superseded, expired, or otherwise becomes ineligible.

Potential interoperability standards include "Open Badges 3.0" (https://www.imsglobal.org/spec/ob/v3p0/) and the "W3C Verifiable Credentials Data Model 2.0" (https://www.w3.org/TR/vc-data-model-2.0/). Adoption requires a separate interoperability decision. Blockchain is not an architectural dependency.

6.9 Professional Development

Purpose: Help individuals establish professional identities, present work, and develop professional relationships.

Responsibilities:

- Professional profiles.
- Education and work history.
- Portfolio composition and visibility.
- Project and achievement references.
- Developmental mentorship relationships.
- Professional networking when approved.
- Career development records.

Identity and Access owns the account. Professional Development owns the professional profile. Assessment owns evaluation and competency verification records. Credentials owns issued credential records.

Portfolio entries reference source records and enforce ownership, licensing, confidentiality, and visibility constraints.

Professional profiles must distinguish self-declared information, assessed achievements, verified competencies, EngHub-issued credentials, and external qualifications.

Developmental mentorship belongs to Professional Development. Paid mentorship and advisory services belong to Economic Participation.

6.10 Economic Participation

Purpose: Connect individuals and organizations with legitimate opportunities to create economic value.

Responsibilities:

- Opportunity categories and publication.
- Publisher identity and declared terms.
- Opportunity moderation and lifecycle.
- Opportunity discovery and filtering.
- Future commercial engagement workflows when separately approved.

Opportunity categories may include employment, freelance services, paid mentorship, educational products, research participation, funding, and entrepreneurship.

Initial opportunity discovery does not imply that EngHub guarantees eligibility, hiring, payment, or commercial success.

Payment processing, escrow, payouts, refunds, taxes, financial settlement, contract execution, and commercial dispute resolution are outside the proposed R1 boundary.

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

Community membership is distinct from organization membership and professional connections. An accepted answer is not automatically an independently verified technical fact. Moderation does not replace assessment or professional qualification.

Advanced collaboration, direct messaging, and real-time communication require separate scope and communication decisions.

6.12 Discovery and Search

Purpose: Provide unified discovery across authorized EngHub resources.

Searchable resources may include educational content, provider catalogs, taxonomy and competency definitions, communities, knowledge resources, professional profiles, portfolios, opportunities, and credentials where disclosure is permitted.

Responsibilities:

- Indexing and query processing.
- Classification and filtering.
- Relevance configuration.
- Permission-aware result filtering.
- Index update and rebuild workflows.
- Search projection lifecycle and freshness tracking.

The owning domain remains the source of truth. Search documents are projections and must be rebuildable.

Authorization must be enforced at query time or through an equivalent policy-safe retrieval design. Index filtering alone is not the only security boundary.

Direct access to a search result must re-check authorization against its owning domain. Visibility changes, deletion, withdrawal, and access revocation must be reflected in discovery behavior.

6.13 Notifications

Purpose: Inform users about relevant security, learning, assessment, professional, community, and opportunity events.

Responsibilities:

- Notification preferences.
- In-app notification records.
- Email delivery where approved.
- Delivery attempts and outcomes.
- Template and channel management.
- Retry and failure handling.

Notifications consumes authorized events or application requests. It does not own the underlying business state. Delivery failure must not silently reverse a successful business operation.

6.14 Administration and Governance

Purpose: Govern platform policies, moderation, administrative review, and controlled interventions.

Responsibilities:

- Platform governance policies and versions.
- Administrative review workflows.
- Moderation and escalation.
- Governance cases and decisions.
- Authorized administrative actions.
- Policy review and change history.

Governance owns policy decisions and governance cases. The domain that owns a resource remains responsible for applying its authoritative lifecycle transition.

Governance must not become a general-purpose owner of every domain's business state.

6.15 Audit and Reporting

Purpose: Preserve accountability records and provide authorized operational reporting.

Audit owns audit record persistence, integrity controls, retention metadata, and authorized audit access.

Audit records are distinct from domain events and integration events. Audit is not a substitute for a domain's authoritative state or event publication mechanism.

For operations requiring atomic accountability, the Audit append operation participates in the owning domain's local database transaction under the contract in Section 7. This constrains future independent extraction of Audit and must be reconsidered through an explicit ADR before changing the persistence boundary.

6.16 Media and Files

Purpose: Manage file metadata, storage references, validation, scanning, quarantine, and controlled delivery.

Responsibilities:

- File registration and metadata.
- Upload lifecycle.
- Content validation and scanning.
- Storage references.
- File status and status version.
- Quarantine and withdrawal.
- Controlled file delivery.
- File access records.
- Retention and deletion coordination.

Media owns file lifecycle and file status. It does not own assessment submissions, competency claims, or credential eligibility.

A file being stored does not mean it is safe, available, authorized, or suitable as evidence.

---

7. Transaction and Consistency Architecture

7.1 Local transaction rule

A transaction belongs to one authoritative domain boundary.

A local transaction must atomically commit all required writes that form one domain state transition, including where applicable:

- Authoritative aggregate changes.
- Idempotency or event-consumer deduplication records.
- Required Audit append records.
- Required outbox records.
- Workflow state changes owned by that domain.

A transaction must not span independent domain databases or schemas through a distributed transaction.

A workflow involving multiple domains is a sequence of local transactions. It is not one atomic transaction.

7.2 Transaction contract

Every critical workflow must document:

1. Transaction identifier and owner.
2. Preconditions and authorization.
3. Authoritative records written.
4. Idempotency or deduplication key.
5. Audit records required.
6. Outbox events required.
7. External or cross-domain operations.
8. Retry behavior.
9. Compensation behavior.
10. Terminal and manual-recovery states.

The phrase "module transaction" alone is not a sufficient transaction specification.

7.3 Workflow transaction catalog

The following contracts define the minimum logical write sets. They do not prescribe database tables or a specific persistence implementation.

Workflow| Local transaction| Required atomic write set
Account registration| "IDN-REG-01"| Create account, persist registration idempotency record, append required security audit record, and write account-created outbox event.
Account suspension| "IDN-SUS-01"| Update account status and status version, persist command idempotency record, append security audit record, and write account-suspended event.
Organization membership change| "ORG-MEM-01"| Update membership or role, persist command idempotency record, append required audit record, and write membership-changed event.
Organization deactivation request| "ORG-DEA-01"| Mark organization deactivation as pending, record workflow identity and idempotency, append audit record, and publish deactivation-requested event.
Organization deactivation acknowledgement| "ORG-DEA-02"| Record the consuming domain's acknowledgement and workflow progress, deduplicate the acknowledgement event, and publish progress or completion when applicable.
Content publication| "EDU-PUB-01"| Commit the approved immutable content version and publication state, append required audit record, and write content-published outbox event.
Learning enrollment| "LRN-ENR-01"| Create enrollment, persist request idempotency record, append required audit record, and publish enrollment-created event.
Assessment submission| "ASM-SUB-01"| Create submission, bind immutable evidence references and observed Media versions, persist submission idempotency record, append required audit record, and publish submission-created event.
File registration| "MED-REG-01"| Create file metadata and upload state, persist upload idempotency record, and write file-registered event where required.
File scan completion| "MED-SCAN-01"| Update scan result, file status, and status version; persist callback/event deduplication record; append required audit record; and write file-available or file-quarantined outbox event.
Assessment evaluation| "ASM-EVAL-01"| Commit evaluation decision, competency claim/record transition, evaluator and rubric version references, idempotency record, required audit append, and decision outbox event. Evidence eligibility must be checked before this transaction; the check is not atomic with Media's state.
Competency invalidation| "ASM-INV-01"| Update affected claim and competency record status, preserve prior decision history, persist invalidation deduplication record, append audit record, and publish competency-record-revoked or superseded event.
Credential issuance| "CRD-ISS-01"| Create credential with immutable credential-definition version and source competency-record reference, enforce issuance uniqueness/idempotency, append required audit record, and write credential-issued event.
Credential revocation| "CRD-REV-01"| Update credential status and revocation reason, persist event deduplication record, append audit record, and write credential-revoked event.
Opportunity publication request| "ECO-PUB-01"| Create or update opportunity as pending moderation, persist command idempotency, append audit record, and publish moderation-requested event.
Governance decision| "GOV-DEC-01"| Commit governance case decision, reviewer identity, policy version, idempotency record, audit append, and governance-decision event.
Opportunity publication completion| "ECO-PUB-02"| Apply the governance outcome to the opportunity, persist decision-event deduplication record, append audit record, and publish opportunity-published or rejected event.
Search projection update| "SRC-PROJ-01"| Persist consumer deduplication receipt and projection change atomically. Search projections remain derived and rebuildable.
Notification delivery attempt| "NTF-DEL-01"| Persist attempt identity, delivery outcome, and next retry state atomically. The delivery provider call occurs outside the database transaction; the result is reconciled through an idempotent update.
Audit append| "AUD-APP-01"| Append an immutable audit record in the caller's local transaction when atomic accountability is required.
Account deletion request| "IDN-DEL-01"| Record deletion request, requester authorization, workflow identity, idempotency record, audit append, and deletion-requested event. Each domain performs its own deletion or retention decision locally.
DSAR export request| "IDN-DSAR-01"| Record request, scope, authorization, workflow identity, idempotency record, audit append, and export-requested event. Each domain prepares its own authorized export result.

The catalog must be extended when a new critical workflow is introduced. A workflow must not be implemented with an implicit transaction boundary.

7.4 Multi-domain workflows and compensation

Account deletion, DSAR export, organization deactivation, evidence invalidation, and similar processes are multi-domain workflows.

Each participating domain owns its local state transition and commits its own audit and outbox records as required.

The workflow coordinator tracks progress. It does not write another domain's authoritative records.

A workflow must define:

- Request and correlation identifiers.
- Participating domains.
- Expected acknowledgements.
- Retry policy and maximum retry duration.
- Timeout and escalation behavior.
- Partial completion status.
- Compensation or manual intervention.
- Terminal success, rejection, and failure states.

A workflow coordinator may be a neutral application workflow capability or a specifically assigned business-domain owner. It must not create an undocumented dependency from a Platform module into Business modules.

7.5 Idempotency

Commands and event consumers must define stable idempotency keys.

The idempotency record and corresponding local state change must commit atomically.

For event consumers, the deduplication receipt and projection or authoritative state update must commit in the same local transaction. A consumer must not acknowledge successful processing before that transaction commits.

Idempotency records must be retained for at least the maximum supported retry and replay period. Their retention policy must not be shorter than the event replay contract.

7.6 Audit transaction contract

For operations that require atomic accountability, the Audit append interface must support participation in the caller's local transaction.

The interface must be narrow and must not allow callers to:

- Update or delete existing audit records.
- Select arbitrary audit retention policies.
- Change audit ownership.
- Write records on behalf of another actor without an explicit trusted identity context.

If Audit append fails, the caller's transaction must fail for operations whose policy requires atomic audit. The caller must not report success.

Security events that must be recorded even when a business operation is denied or rolled back require a separate, independently durable security-event path. Such records must not falsely claim that the business operation committed.

Extraction constraint: Same-transaction Audit append requires a shared transactional resource. Audit cannot be moved to an independently committed service without changing this contract. Any future extraction requires an ADR defining equivalent durability, failure, and reconciliation guarantees.

7.7 Event publication and retention

The authoritative state change and its required outbox record must commit atomically.

The event delivery mechanism must provide:

- At-least-once delivery or an equivalent recoverable publication guarantee.
- Stable event identifiers.
- Aggregate identifiers and aggregate sequence/version.
- Event schema version.
- Occurrence time and publication metadata.
- Correlation and causation identifiers.
- Data classification and minimized payloads.
- Consumer idempotency.
- Retry and poison-event handling.
- Replay and projection rebuild procedures.

The maximum event replay window and outbox retention duration are blocking implementation decisions. They must be explicitly selected before implementing critical consumers. The deduplication retention period must be at least as long as the supported replay period.

Per-aggregate ordering must be defined where ordering is required. Consumers must not assume global event ordering.

A schema registry or event broker is not assumed. The mechanism remains a technology decision.

---

8. Evidence Integrity and File Lifecycle

8.1 File lifecycle

Media owns the authoritative file lifecycle.

The logical states include:

- "PendingUpload"
- "PendingScan"
- "Available"
- "Quarantined"
- "Rejected"
- "Deleted"

The final domain model must define allowed transitions and terminal-state behavior.

Every material status transition increments "statusVersion". Content replacement or a new immutable object version must also be distinguishable through "fileVersion" or an equivalent immutable object reference.

A file reference used as evidence must identify the exact file and version, not merely a mutable storage key.

8.2 Evidence eligibility interface

Assessment owns an evidence eligibility abstraction.

Every operation that consumes evidence must call this interface, including:

- Submission acceptance.
- Evaluation and verification decisions.
- Competency record activation.
- Credential eligibility checks.
- Evidence-backed portfolio publication where applicable.
- Any future export or disclosure that relies on evidence validity.

The interface must return a decision containing, at minimum:

- File identifier.
- Immutable file version.
- Observed status.
- Observed status version.
- Eligibility result.
- Decision timestamp.
- Relevant reason or restriction code.

Callers must not access Media's private tables, storage metadata, or scanning records directly.

Architecture fitness checks must identify evidence-consuming application paths and fail when a path bypasses the required interface. A list of paths in documentation is not sufficient enforcement by itself.

8.3 Submission acceptance

At submission time, Assessment requests evidence eligibility from Media through the approved interface.

If a file is not available, the submission must remain pending or be rejected according to the submission policy. It must not be treated as valid evidence.

If a file is available, Assessment stores the immutable file reference and the observed "fileVersion" and "statusVersion".

Assessment's submission transaction commits its own records, audit append, idempotency receipt, and outbox event atomically.

Media's status read and Assessment's submission transaction are separate operations. No distributed transaction is introduced.

8.4 Evaluation-time recheck

Before an evaluation decision consumes evidence, Assessment must recheck the current Media status and version.

If the file is quarantined, rejected, deleted, or otherwise ineligible, the evaluation must not proceed using that evidence.

The recheck reduces the stale-evidence window. It does not make the Media read atomic with Assessment's decision commit.

A quarantine may occur after the recheck but before the Assessment transaction commits. Under the modular-monolith domain boundaries and no-distributed-transaction rule, this race cannot be eliminated by a normal status read.

The architecture therefore adopts temporal validity with explicit compensation unless a future ADR approves a stronger serialization mechanism.

8.5 Temporal validity and residual consistency window

An evaluation decision is made against the evidence status and version observed by the eligibility check.

A later Media quarantine is a new authoritative fact. It must trigger downstream invalidation.

The architecture does not claim that a decision can never commit immediately before a quarantine becomes effective. It requires the system to detect and compensate for that condition.

The residual window must be observable and bounded operationally through event delivery and reconciliation objectives. Numerical service-level targets must be approved before production use; they must not be invented in this architecture document.

8.6 Post-decision invalidation

When Media quarantines, rejects, or deletes a file used by an active or historical competency decision:

1. Media commits the file status and status version, audit append, deduplication receipt, and "FileQuarantined" or equivalent event in its local transaction.
2. Assessment consumes the event idempotently.
3. Assessment identifies submissions, claims, and competency records that reference the affected immutable file version.
4. Assessment determines whether the affected evidence is material to the decision.
5. Assessment invalidates, reopens, revokes, or supersedes affected claims and competency records according to the verification policy.
6. Assessment preserves the original decision and complete history.
7. Assessment appends the required audit record and publishes "CompetencyRecordRevoked" or "CompetencyRecordSuperseded".
8. Credentials consumes the event and applies its own credential lifecycle policy.
9. Notifications informs affected users or reviewers where policy permits.
10. Failed consumers retry and remain visible to operational monitoring.

Assessment must not merely mark the submission invalid while leaving a dependent competency record active.

Credentials must not independently inspect Assessment or Media tables. It acts on the authoritative competency lifecycle event and its own credential policy.

8.7 Reconciliation

Event delivery alone is not a sufficient recovery mechanism.

A reconciliation process must compare relevant active evidence references with authoritative Media status and identify missed or delayed invalidations.

Reconciliation must be:

- Idempotent.
- Auditable.
- Observable.
- Safe to retry.
- Restricted to authorized system operations.
- Capable of identifying unresolved discrepancies.

The reconciliation schedule and maximum permitted delay require an operational decision.

8.8 Required evidence-integrity tests

The validation strategy must include:

- Quarantine before submission acceptance.
- Quarantine after submission acceptance but before evaluation.
- Quarantine between evaluation-time status read and Assessment commit.
- Quarantine after a verification decision but before credential issuance.
- Quarantine after credential issuance.
- Duplicate and out-of-order quarantine events.
- Delayed event delivery.
- Assessment consumer outage and replay.
- Credentials consumer outage and replay.
- Reconciliation after a missed event.
- A new evidence-consuming operation attempting to bypass the eligibility interface.
- Evidence replacement where the file identifier remains constant but the immutable version changes.

These tests must verify both the expected state and the audit/event history.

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
- Bypass the owning domain's authorization requirements.

9.2 Dependency direction

The following rules apply:

- Platform modules may expose shared infrastructure and application contracts.
- Business modules may consume Platform contracts.
- Platform modules must not depend on Business domain implementations.
- Business modules may interact with other Business modules only through public application contracts or integration events.
- Infrastructure adapters implement interfaces; they do not own business policy.
- Shared kernel content must remain small, stable, and free of business-domain behavior.

A dependency graph must distinguish code dependencies from event subscriptions.

An event subscription does not automatically create a compile-time dependency on the event producer's private implementation.

9.3 Workflow orchestration without forbidden dependencies

Cross-domain processes such as account deletion, DSAR export, and organization deactivation require coordination.

The architecture permits a neutral workflow coordinator that:

- Owns workflow execution state only.
- Sends versioned requests through published contracts or integration events.
- Collects acknowledgements and outcomes.
- Applies timeout, retry, and escalation rules.
- Does not own participating domains' business records.
- Does not access domain-private persistence.

Alternatively, a business domain may own a workflow when it is genuinely the business owner. In that case, the dependency must be explicitly documented and must not violate Platform-to-Business restrictions.

Identity may initiate an account deletion request, but it must not directly delete Business domain records. Each domain independently applies its own deletion, retention, or legal-hold decision and returns a workflow result.

9.4 Learning-to-verification flow

sequenceDiagram
    actor Learner
    participant Learning as Learning Delivery
    participant Assessment as Assessment and Verification
    participant Media as Media and Files
    participant Audit as Audit
    participant Notifications

    Learner->>Learning: Complete practical activity
    Learning->>Learning: Commit activity completion
    Learner->>Assessment: Submit assessment attempt
    Assessment->>Media: Check evidence eligibility
    Media-->>Assessment: Return status and versions
    Assessment->>Assessment: Commit submission and evidence references
    Assessment-->>Learner: Return submission status
    Assessment->>Notifications: Publish status event
    Notifications-->>Learner: Notify when appropriate

The diagram is illustrative. Each domain commits its own state. Required audit and outbox records participate in the corresponding local transaction.

9.5 Content publication flow

1. An authorized contributor creates or updates a content draft.
2. Education validates ownership and required metadata.
3. The content enters the configured review workflow.
4. An authorized reviewer evaluates the exact content version.
5. An authorized publisher approves publication.
6. The published version becomes immutable.
7. Education commits publication state, required audit record, and outbox event.
8. Discovery updates its projections.
9. Notifications informs subscribed users where policy and preferences permit.

A failed discovery update does not reverse committed publication. The projection is retried or rebuilt.

9.6 Opportunity publication flow

1. An authorized publisher creates an opportunity.
2. Economic Participation validates required fields and publisher authority.
3. Economic Participation commits a pending moderation state and publishes a moderation request.
4. Governance evaluates the case and commits its decision.
5. Economic Participation consumes the decision and commits the opportunity's resulting state.
6. Discovery indexes permitted public fields.
7. Users search and view the opportunity under its visibility rules.
8. Reports and moderation actions remain traceable.

Applications, employer selection, contracts, payments, and settlement are excluded unless separately approved.

9.7 Integration contract requirements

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

Contracts expose only information required by consumers. Breaking changes require explicit compatibility and migration strategies.

9.8 Canonical event ownership

The owning domain defines canonical event names and schemas.

The following event families are required architectural concepts. Exact schema definitions belong in the domain model and integration contract specifications.

Event| Producer| Consumer responsibility
"AccountSuspended"| Identity| Refresh authorization facts and apply account restrictions.
"AccountDeletionRequested"| Identity or workflow coordinator| Participating domains evaluate deletion and retention obligations.
"OrganizationDeactivationRequested"| Organizations or workflow coordinator| Participating domains evaluate affected resources.
"MembershipChanged"| Organizations| Authorization and relevant projections update membership facts.
"ContentPublished"| Education| Discovery updates permitted projections.
"EnrollmentCreated"| Learning| Notifications and authorized projections update.
"FileAvailable"| Media| Assessment may accept the exact file version as eligible evidence.
"FileQuarantined"| Media| Assessment evaluates dependent evidence and invalidates affected decisions.
"SubmissionCreated"| Assessment| Review and notification workflows proceed.
"CompetencyRecordVerified"| Assessment| Credentials evaluates eligibility.
"CompetencyRecordRevoked"| Assessment| Credentials applies revocation or suspension policy.
"CompetencyRecordSuperseded"| Assessment| Credentials evaluates replacement and historical status.
"GovernanceDecisionRecorded"| Governance| Owning domain applies its authoritative state transition.
"OpportunityPublished"| Economic Participation| Discovery updates public opportunity projections.
"CredentialIssued"| Credentials| Authorized projections and notifications update.
"CredentialRevoked"| Credentials| Public verification and dependent projections update.

Event names in the domain model must be reconciled with this canonical catalog before approval. Legacy or alternative names must not coexist without an explicit compatibility mapping.

9.9 External integrations

External integrations must be isolated behind adapters or provider interfaces.

Potential integrations include identity federation, email delivery, object storage, external learning resources, credential ecosystems, and future payment providers after separate product, architecture, and compliance decisions.

A provider outage must not corrupt authoritative domain records. Integration failures must be visible, recoverable, and isolated from unrelated domain operations where possible.

---

10. Security and Privacy Architecture

10.1 Security boundaries

Security controls apply across client, application, domain, infrastructure, and operational layers.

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

10.2 Authorization architecture

Authorization uses a logical PDP/PEP separation.

The PDP evaluates a request using trusted facts and approved policies. The PEP enforces the decision and every mandatory obligation.

The architecture does not prescribe a specific policy engine.

Policy responsibilities

Responsibility| Owner
Authentication identity and account status| Identity and Access
Platform roles and permissions| Identity and Access
Organization memberships and roles| Organizations
Resource ownership and visibility| Resource-owning domain
Assessor qualification and scope| Assessment and Verification
Platform governance policy| Administration and Governance
Policy evaluation infrastructure| Shared authorization capability
Enforcement at application and data boundaries| PEP in the trusted application path

Authorization request facts

A decision request must include the applicable trusted facts, such as:

- Subject identity.
- Account status and suspension state.
- Platform roles and permissions.
- Organization membership and role state.
- Resource identifier and owning domain.
- Resource classification and visibility.
- Requested action.
- Relevant ownership or delegation.
- Assessor qualification and scope where applicable.
- Policy version and decision context.

A caller-supplied role, membership, ownership, or account status is never authoritative.

PDP decision contract

A decision must identify:

- Permit or deny.
- Policy version.
- Decision timestamp.
- Relevant resource and action.
- Obligations.
- Decision correlation identifier.
- Applicable reason or restriction code where disclosure is safe.

Obligations may include:

- "audit"
- "redact"
- "filter"
- "limit"
- "mask"
- "require_step_up"

The PEP must enforce all mandatory obligations. If a required obligation cannot be enforced, the PEP must fail closed and deny the operation. It must never silently ignore an audit, redaction, or filtering obligation.

10.3 Authorization caching and revocation

Authorization caching is permitted only when the cache has an explicit freshness and invalidation contract.

The contract must distinguish:

- Account suspension.
- Session expiration and revocation.
- Platform role changes.
- Organization membership changes.
- Resource ownership changes.
- Delegated grant expiration or revocation.
- Resource visibility changes.
- Assessor authorization changes.

The previously discussed 60-second revocation target is not an approved guarantee. It remains a blocking security decision until an ADR accepts a measurable maximum staleness target, its scope, and its enforcement mechanism.

The architecture must not claim that suspension applies immediately while allowing an undefined stale cache or session window.

Before R1 authorization-sensitive implementation begins, the ADR must define:

1. Maximum staleness for account suspension.
2. Maximum staleness for session and credential revocation.
3. Maximum staleness for organization membership and role changes.
4. Maximum staleness for resource-specific grants.
5. Behavior when the PDP or trusted fact source is unavailable.
6. Cache invalidation delivery and recovery.
7. Stronger checks required for high-risk operations.
8. Monitoring and verification of the revocation objective.

High-risk operations must fail closed when the required authorization facts cannot be established within the approved freshness contract.

No numerical SLA is approved by this architecture revision.

10.4 Authorization enforcement tests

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
- PDP unavailability.
- Missing or stale trusted facts.
- Failure to enforce mandatory PDP obligations.
- Cache invalidation failure and recovery.

10.5 Search authorization

Search authorization must not leak restricted information through result records, approximate counts, facets, suggestions, or other aggregate metadata.

The search process must:

1. Restrict candidate retrieval to resources permitted by the authorization design.
2. Apply authorization before disclosing result content or metadata.
3. Avoid counts and facets derived from unauthorized candidates.
4. Omit counts or facets when safe authorization-aware calculation is unavailable.
5. Re-check authorization at direct resource retrieval.
6. Apply the authorization freshness contract to cached membership and policy facts.

Approximate counts are not exempt from information disclosure requirements. An approximate count based on inaccessible resources can still reveal sensitive existence or volume.

10.6 Privacy by design

The system must:

- Collect only data required for defined purposes.
- Make visibility and disclosure behavior explicit.
- Separate private assessment evidence from public portfolio material.
- Avoid exposing personal data in search and notifications without authorization.
- Support applicable access, export, correction, and deletion rights.
- Apply approved retention schedules.
- Record access to sensitive records where required.
- Assess cross-border processing under the selected jurisdiction.
- Prevent unnecessary personal information from entering events, logs, and projections.

10.7 Data lifecycle, DSAR, and legal holds

Technical export and deletion orchestration is separate from jurisdiction-specific legal obligations.

The data inventory in this architecture is a summary, not an exhaustive field-level personal-data inventory. A complete inventory must identify data categories, fields, purposes, owners, processors, locations, retention, access, and deletion behavior.

A DSAR workflow must define:

- Request authentication and authorization.
- Request scope and identity matching.
- Participating domain handlers.
- Export schema and version.
- Handler idempotency and status.
- Partial completion and failure behavior.
- Reconciliation and escalation.
- Secure delivery and expiry.
- Audit and access records.

Deletion must distinguish:

- Deletion of authoritative records.
- Pseudonymization where appropriate.
- Removal of derived projections.
- Deletion of object-storage content.
- Retention of legally required records.
- Legal-hold restrictions.

Legal holds require an authorized placing authority, documented reason and scope, start time, review process, release authority, and auditable release event. A technical deletion handler must not independently decide that a legal hold is valid or expired.

Audit access, pseudonymization, and jurisdiction-specific retention rules require dedicated policy and legal review.

10.8 Intellectual property and confidentiality

Portfolio, project, educational, research, and community resources may contain third-party or jointly owned material.

The system must preserve ownership and attribution metadata, license and reuse conditions, confidentiality restrictions, contributor permissions, publication approval, takedown workflows, and evidence of applicable consent or authorization.

A user's ability to upload a file does not establish ownership or publication rights.

10.9 Threat modeling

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
- Unauthorized file access through stale or exposed links.
- Abuse of administrative and delegated privileges.

---

11. Reliability, Performance, and Scalability

11.1 Reliability

Critical workflows must define expected behavior during:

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
- Audit persistence failures.
- Authorization fact-source failures.

The system must distinguish a completed operation from a pending asynchronous operation.

A failed notification must not reverse a successful business operation. A failed required audit operation must follow the defined security and compliance policy rather than being silently ignored.

11.2 Event reliability and replay

The event contract must define:

- Maximum replay window.
- Outbox retention duration.
- Consumer deduplication retention.
- Ordering requirements.
- Poison-event handling.
- Replay authorization.
- Projection rebuild behavior.
- Recovery ownership.

The replay window and retention values remain unresolved. They are blocking decisions for critical event consumer implementation.

Consumer deduplication receipts must be committed atomically with consumer state or projection updates.

11.3 Performance

Performance targets must be validated against documented workloads.

Proposed p95 targets remain proposed until workload assumptions, test environments, measurement boundaries, and acceptance criteria are approved.

Performance validation must cover authentication, catalog and search queries, course access, assessment submission and review, portfolio discovery, opportunity search, file upload and download, administrative reporting, authorization evaluation, and projection workloads.

11.4 Scalability

The initial architecture should scale through:

- Efficient database access and indexing.
- Stateless application instances where practical.
- Background processing for long-running tasks.
- Object storage for binary content.
- Caching only where invalidation and authorization are understood.
- Read projections for expensive cross-domain queries.
- Measured database and application optimization.

Horizontal scaling does not require splitting the system into microservices.

11.5 Service extraction criteria

A domain may be considered for independent deployment only when evidence demonstrates:

- Independent scaling needs that cannot be met efficiently within the monolith.
- Independent availability or fault-isolation requirements.
- Distinct deployment cadence or release ownership.
- Organizational ownership that justifies an independent boundary.
- Regulatory or security isolation requirements.
- A stable domain contract and manageable data ownership transition.

Extraction requires a migration plan for data ownership, integration contracts, transaction and event handling, observability, operations, security, failure recovery, deployment, and compatibility.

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
- Authorization decision and revocation health.
- Evidence invalidation and reconciliation status.
- Audit persistence health.

Logs and traces must not contain passwords, tokens, secrets, or unnecessary personal data.

12.2 Operational readiness

Before production deployment, the platform must have:

- Documented configuration and secrets management.
- Repeatable deployment and upgrade procedures.
- Database migration and recovery strategy.
- Backup and restore procedures.
- Monitoring and alerting.
- Incident response ownership.
- Security vulnerability response process.
- Operational support and escalation model.
- Documented recovery objectives.
- Integration failure and recovery procedures.
- Background job monitoring and recovery.
- Event replay and reconciliation procedures.

Recovery time objectives (RTO) and recovery point objectives (RPO) require explicit business and operational decisions.

12.3 Environment separation

Development, test, staging, and production environments must have explicit separation of configuration, secrets, data access, external provider accounts, deployment permissions, observability policies, and administrative access.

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

- Selected jurisdiction and data residency obligations.
- Database and object-storage backup.
- Application and worker availability.
- Event and background job recovery.
- Secret management.
- Access control and administrative boundaries.
- Monitoring and incident response.
- RTO and RPO.
- Provider availability and failure modes.

The final deployment topology remains a technology and operations decision.

---

14. Testing and Architecture Fitness

14.1 Testing layers

The architecture requires:

Test type| Purpose
Unit tests| Verify domain rules and invariants.
Module integration tests| Verify module application contracts and persistence behavior.
Contract tests| Verify API and event compatibility.
Workflow tests| Verify multi-domain orchestration and compensation.
Authorization tests| Verify PDP/PEP behavior, obligations, and access boundaries.
Security tests| Validate threat mitigations and common attack paths.
Data lifecycle tests| Verify export, deletion, retention, and legal-hold behavior.
Event tests| Verify idempotency, replay, ordering, and recovery.
Evidence integrity tests| Verify file eligibility, invalidation, and credential consequences.
Performance tests| Validate targets against documented workload models.
Accessibility tests| Validate interface and content accessibility requirements.
Recovery tests| Validate backup, restore, retry, and failure recovery.
Architecture fitness tests| Enforce module dependency and ownership constraints.

Detailed test strategy and milestone acceptance requirements belong in "docs/engineering/architecture-validation-and-foundational-tests.md".

14.2 Required negative and regression scenarios

Tests must include:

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
- Quarantine between evidence check and decision commit.
- Quarantine after competency verification and credential issuance.
- Version changes after a learner or assessor has started an activity.
- Retention and deletion edge cases.
- Search-index lag and stale projections.
- Unauthorized approximate counts and facets.
- Failed event publication and recovery.
- Audit persistence failure.
- Legal-hold placement and release.
- Cross-domain write attempts.
- Unauthorized module dependency attempts.
- PDP obligation enforcement failures.
- Authorization cache invalidation failure.

14.3 Architecture fitness requirements

Automated checks must enforce or verify:

- No unauthorized dependency from one domain into another domain's internals.
- No direct cross-domain database writes.
- No cross-domain imports of private persistence models.
- No client-only authorization.
- No secrets in logs or committed configuration.
- No unversioned changes to immutable published definitions.
- No public search projection of restricted resources.
- Required audit participation for sensitive operations.
- Idempotent integration event consumption.
- Required module-level tests and quality gates.
- Controlled file access through the owning resource boundary.
- Evidence consumption through the Assessment-owned eligibility abstraction.
- Required event and transaction contracts for critical workflows.

The specific tooling and enforcement mechanism belong in engineering standards and technology decisions.

A document statement that a control exists is not evidence that it is implemented. A finding is resolved only after the relevant test or inspection produces verifiable evidence.

---

15. R1 Architecture Alignment

15.1 Long-term architecture versus initial-release scope

The domain map describes EngHub's long-term logical architecture. It does not mean that every domain, capability, or workflow must be implemented in R1.

"docs/product/scope.md" is the authoritative release-boundary document.

A capability is eligible for implementation only when:

1. Its requirements have been accepted.
2. It is explicitly included in an approved release scope.
3. Its dependencies and relevant decisions are resolved.
4. Its domain ownership and interfaces are documented.
5. Its implementation-readiness criteria are satisfied.

15.2 R1 capability alignment

The following table describes architectural relationships to the proposed R1 scope. It is not independent approval of scope.

Domain| Proposed R1 relationship| Architectural qualification
Identity and Access| Foundational candidate| Subject to accepted identity requirements, provider decisions, and authorization design.
Organizations| Foundational candidate| Subject to accepted organization and membership requirements.
Taxonomy and Competencies| Foundational candidate| Initial disciplines and framework governance remain subject to SD-001.
Education and Content| Foundational candidate| Provider catalogs, content governance, and publication must follow approved R1 requirements.
Learning Delivery| Foundational candidate| Delivery modalities and offering capabilities must remain within approved scope.
Assessment and Verification| Foundational candidate| Assessor authority, evidence requirements, and verification scope require approved decisions.
Credentials| Deferred / conditional| Credential definition, issuance, and public verification remain outside the proposed R1 boundary unless scope is formally changed.
Professional Development| Proposed R1 candidate| Profiles and portfolios must follow approved scope; mentorship and advanced networking remain separately gated.
Economic Participation| Limited R1 candidate| Opportunity publication and discovery may be included; applications, engagement, payment, and settlement remain outside the proposed R1 boundary.
Community and Knowledge| Proposed R1 candidate| Initial discussion and knowledge capabilities must follow approved scope; advanced collaboration and real-time communication remain gated.
Discovery and Search| Foundational candidate| Must support approved resources and enforce current authorization.
Notifications| Foundational candidate| Notification delivery does not imply approval for messaging or chat.
Administration and Governance| Foundational candidate| Initial workflows must be limited to approved governance and moderation requirements.
Audit and Reporting| Foundational candidate| Required audit capabilities must be implemented for approved security-sensitive and governance workflows.
Media and Files| Foundational candidate| File handling and access must be limited to approved resource workflows and retention rules.

Institutional verification, including legal registration, domain control, institutional control, and accreditation claims, describes potential long-term domain boundaries. It does not override the deferred status of "FR-ORG-006" or authorize institutional verification in R1.

Mentorship capabilities must respect the deferred status of the applicable Professional Development requirements.

Credential issuance remains deferred unless accepted requirements and approved release scope explicitly change that boundary.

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
- Institutional verification workflows.
- Digital credential definition, issuance, and public verification.
- Full activation of every discipline in the long-term product vision.
- Independent deployment of every logical domain.

15.4 Unresolved communication decision

The communication model remains unresolved under product decision SD-004.

The architecture must not assume one of these alternatives has been selected:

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
ARCH-003| Use shared identity and authorization infrastructure.| Established direction; detailed policy model pending.
ARCH-004| Use PostgreSQL as the proposed primary relational data store.| Proposed; technology decision pending.
ARCH-005| Use object storage for binary files and media.| Established direction; provider pending.
ARCH-006| Use a federated hybrid catalog with provider-owned content and unified discovery.| Established product architecture decision.
ARCH-007| Use hybrid educational content governance and delivery.| Established product architecture decision.
ARCH-008| Use hybrid assessment and evidence-based competency verification.| Established product architecture decision.
ARCH-009| Integrate professional development and community capabilities.| Established product architecture decision.
ARCH-010| Treat search indexes and read projections as derived data.| Established architectural constraint.
ARCH-011| Do not require microservices or blockchain for the initial architecture.| Established architectural constraint.
ARCH-012| Separate domain events, integration events, and audit records.| Established architectural constraint.
ARCH-013| Require explicit ownership of authoritative data and prohibit direct cross-domain writes.| Established architectural constraint.
ARCH-014| Require reliable publication of integration events for committed state changes where publication is required.| Established architectural constraint; implementation decision pending.
ARCH-015| Keep shared authorization infrastructure separate from domain-owned business policies.| Established architectural constraint.
ARCH-016| Require explicit local transaction contracts for critical workflows.| Established architectural constraint.
ARCH-017| Require evidence eligibility checks and post-decision invalidation handling.| Established architectural constraint; consistency remains eventual.

16.2 Decisions requiring Architecture Decision Records

The following topics require explicit decisions before affected implementation begins:

- Detailed RBAC and ABAC policy model.
- PDP/PEP implementation and authorization fact sources.
- Authorization revocation and cache freshness SLA.
- Organization tenancy and isolation strategy.
- Domain module and package dependency enforcement.
- Database schema ownership and migration strategy.
- Transactional outbox and event delivery mechanism.
- Background job and scheduling mechanism.
- Event replay window and retention.
- Search implementation and indexing strategy.
- File scanning, processing, quarantine, and controlled delivery.
- Evidence invalidation and reconciliation operational objectives.
- Identity federation and supported providers.
- Credential interoperability standards.
- API versioning and external integration policy.
- Caching strategy and invalidation rules.
- Deployment platform and environment topology.
- Backup, restore, RTO, and RPO.
- Observability stack and operational ownership.
- Audit integrity, retention, and future extraction constraints.
- Data lifecycle, legal-hold, and jurisdiction-specific requirements.

An ADR must document context, alternatives, decision, rationale, consequences, affected requirements, approval authority, and implementation constraints.

16.3 Decision status consistency

An architectural direction may be established while its implementation mechanism remains unresolved.

The decision register must distinguish:

- Established: Approved architectural direction or constraint.
- Established direction; ADR pending: Direction accepted, implementation mechanism unresolved.
- Proposed: Candidate decision not yet approved.
- Rejected: Explicitly not selected.
- Superseded: Replaced by a later approved decision.

A proposed decision must not be expressed as an enforceable rule elsewhere in this document.

In particular:

- ARCH-018, database schema ownership: Schema-per-module remains proposed until its ADR is approved. Mandatory module ownership of data and migrations remains established, regardless of physical schema organization.
- ARCH-019, PDP/PEP authorization separation: The logical separation of decision and enforcement is established. The policy model, fact sources, revocation SLA, and implementation mechanism remain pending. These statuses must not be conflated.

16.4 Product decisions that constrain architecture

Decision| Architectural impact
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

An unresolved product decision must not become an undocumented technical assumption.

---

17. Risks and Mitigations

Risk| Impact| Mitigation
Unclear domain ownership| Data duplication and inconsistent rules.| Establish module ownership and public contracts before implementation.
Premature microservices| Unnecessary operational and integration complexity.| Start with a modular monolith and require evidence for extraction.
Cross-domain data access| Tight coupling and inconsistent state.| Enforce module interfaces and prohibit direct cross-domain writes.
Ambiguous authorization ownership| Conflicting policies and privilege escalation.| Separate shared authorization infrastructure from domain-owned policies and assignments.
Stale authorization facts| Continued access after revocation.| Approve measurable revocation limits and enforce cache freshness and fail-closed behavior.
Unreliable event publication| Missing downstream updates and inconsistent projections.| Require atomic outbox publication, idempotent consumers, and recovery procedures.
Audit and event conflation| Loss of accountability or incorrect retention behavior.| Maintain separate domain event, integration event, and audit responsibilities.
Evidence status race| A decision may commit just before a file quarantine.| Use temporal validity, invalidation events, reconciliation, and downstream compensation.
Incomplete evidence invalidation| Revoked evidence may leave active competency records or credentials.| Require Assessment-owned invalidation and Credentials lifecycle consumption.
Search data leakage| Unauthorized disclosure through results, counts, or facets.| Apply authorization-aware retrieval and suppress unsafe aggregates.
Uncontrolled content publication| Incorrect, unlicensed, or unsafe content.| Separate ownership, review, approval, and publication authority.
External provider rights changes| Withdrawn or unlicensed content remains discoverable.| Separate synchronization freshness from authoritative rights and availability states.
Unclear retention policy| Legal, privacy, and audit failures.| Resolve jurisdiction, retention, and legal-hold authority before production workflows.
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
- Accountable decision owner and approval authority.

A role label alone is not sufficient evidence that an accountable decision owner has been assigned. Governance records must identify the responsible owner and approval authority.

An ADR is not implementation authorization by itself. Relevant requirements and release scope must also be approved.

18.3 Implementation gate

A domain or capability may enter implementation only when:

- Relevant product requirements are accepted.
- The capability is included in approved release scope.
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
4. What event replay window and outbox retention period will be supported?
5. What is the initial API boundary between the web client and application layer?
6. Which search implementation satisfies initial workload and permission requirements?
7. What file scanning and quarantine process is required before files become available?
8. What policy model and evaluation mechanism will enforce authorization?
9. What maximum authorization revocation staleness will be accepted?
10. What are the approved data residency, backup, RTO, and RPO requirements?
11. Which external standards and integrations are required for the initial release?
12. What deployment and operational support model can be maintained reliably?
13. What audit integrity and retention mechanisms are required by the selected jurisdiction?
14. Which file delivery approach satisfies access revocation and privacy requirements?
15. What event publication and consumer recovery guarantees are required for each critical workflow?
16. What reconciliation objective applies to evidence invalidation and credential lifecycle updates?
17. Who has authority to place and release legal holds?
18. Which workflow coordinator owns cross-domain deletion, export, and organization deactivation progress?

These questions must be tracked against the capabilities they affect. An unresolved question must not be converted into an undocumented implementation assumption.

---

20. Architecture Validation Criteria

This document is ready for architecture approval only when:

- The architecture is consistent with the approved product vision, requirements, and scope.
- Domain responsibilities and authoritative ownership are clear.
- Shared authorization responsibilities and domain policy ownership are explicit.
- ARCH-018 and ARCH-019 have consistent status across the architecture and ADR register.
- Provider catalog records are distinct from discovery projections.
- Cross-domain data access rules are explicit and enforceable.
- Database ownership and migration responsibilities are documented.
- Critical workflows have explicit local transaction write sets.
- Audit append and outbox participation are defined where required.
- Cross-domain workflow orchestration and compensation are explicit.
- Event retention, replay, ordering, and deduplication contracts are defined.
- Evidence eligibility and post-decision invalidation are documented.
- Competency invalidation propagates to credential lifecycle handling.
- The residual file-status consistency window is explicitly accepted.
- Search results, counts, and facets respect authorization.
- PDP/PEP responsibilities and mandatory obligations are explicit.
- Authorization revocation behavior has an approved measurable contract.
- Data classification, ownership, and lifecycle constraints are documented.
- Legal-hold authority and DSAR orchestration are defined.
- Versioning and evidence provenance requirements are addressed.
- Search and file access respect current resource authorization.
- R1 implementation boundaries are consistent with approved scope.
- Unresolved decisions have accountable owners and resolution plans.
- The domain model and engineering standards are consistent with this architecture.
- Required validation tests exist and produce verifiable evidence.

Architecture approval does not automatically accept product requirements, release scope, or implementation readiness of individual domains.

---

21. References

- "EngHub Repository" (https://github.com/hetfs/enghub)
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
Document version| 2.1.1
Approval authority| Project owner
Approval status| Pending
Last updated| 2026-12-26

Change history

Version| Change
1.0.0| Initial system architecture proposal covering system context, logical architecture, domain ownership, cross-cutting capabilities, data architecture, integration, security, operations, deployment, testing, and governance.
1.1.0| Clarified authorization ownership, separated provider catalog records from discovery projections, strengthened module and database isolation, established reliable event-publication constraints, clarified workflow ownership, separated domain events from audit records, strengthened file-access authorization, and introduced explicit R1 architecture alignment.
2.1.1| Reconstructed the architecture against the committed v1.1.0 baseline and incorporated the reviewed v2.1.0 corrections. Added explicit local transaction write sets, idempotency and audit participation, event retention requirements, evidence eligibility enforcement, temporal validity and post-decision invalidation, downstream credential lifecycle handling, authorization revocation constraints, search aggregate protections, legal-hold and DSAR boundaries, cross-domain workflow coordination, canonical event ownership, and consistent decision-status rules.

---

End of document.
