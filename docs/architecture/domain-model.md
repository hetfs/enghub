EngHub Domain Model

Field| Value
Version| 1.4.1
Status| Draft for review; approval pending
Owner| EngHub Architecture Team
Approval authority| Project owner
Approval date| Pending
Path| "docs/architecture/domain-model.md" ("hetfs/enghub")
Last updated| 2026-12-26

---

1. Purpose and Authority

This document defines EngHub's domain ownership, concepts, relationships, lifecycle boundaries, invariants, and candidate event vocabulary.

It provides the domain model for the EngHub modular monolith. It does not independently authorize product capabilities, approve implementation schemas, select infrastructure technologies, or authorize deployment topology.

1.1 Document authority

Source| Authority
"docs/product/scope.md" (1.0.0)| Product capabilities, proposed R1 scope, exclusions, and deferrals
"docs/architecture/system-architecture.md" (2.3.0)| System structure, dependency direction, integration, consistency, and security constraints
Domain model| Domain ownership, concepts, relationships, lifecycle boundaries, and invariants
ADR-P01 through ADR-P26| Approved architectural decisions, subject to their individual decision records
Engineering standards| Implementation and quality requirements
Architecture validation strategy| Validation methods, gates, and evidence
Product roadmap| Delivery sequence and prioritization

The repository currently references ADR-P01 through ADR-P26 as approved, but the "docs/decisions/" directory and its decision records are absent from the current repository baseline. Their restoration is required for complete repository-level decision traceability.

This document does not recreate, reinterpret, or change the approval status of those decisions.

Newer documents do not automatically override approved architectural decisions. Conflicts must be resolved through the applicable decision and document governance process.

1.2 Modeling conventions

- Aggregate candidates: Aggregates listed here are proposed domain boundaries. Aggregate roots, transaction boundaries, and persistence structures require further validation.
- Authoritative records: Records whose lifecycle and business meaning are controlled by one owning domain.
- Projections: Derived views of data owned by another domain.
- References: Stable identifiers used to refer to records owned by another domain.
- Candidate events: Event names proposed for domain communication. They are not approved event schemas or implementation contracts unless explicitly governed by an approved decision.
- Proposed states: State vocabularies that require domain-specific transition rules and approval.
- Future concepts: Concepts recognized for architectural evolution but excluded from the proposed R1 commitment unless explicitly approved.

2. Domain Ownership

Each authoritative record has exactly one owning domain. A domain may consume another domain's public contracts without acquiring ownership of the provider's records.

2.1 Domain ownership register

Domain| Responsibility class| Authoritative records and responsibilities
Identity and Access| Platform| Accounts, authentication identities, sessions, organization memberships, invitations, role assignments, shared authorization relationships
Media| Platform| Media assets, immutable file versions, storage references, scans, availability, and file lifecycle
Audit| Platform| Accountability records and controlled append
Notifications| Platform| Notification requests, preferences, templates, delivery attempts, and delivery outcomes
Discovery| Platform| Search projections, indexes, indexing records, and derived discovery data
Organizations| Business| Organization identity, profiles, classification, status, relationships, and verification state
Education| Business| Educational providers, catalogs, content, courses, learning paths, classification, learning outcomes, and competency framework definitions
Learning| Business| Learning offerings, enrollment, access, participation, attempts, progress, teams, and completion
Assessment| Business| Assessment definitions, submissions, evidence references, evidence eligibility, evaluations, and competency decisions
Credentials| Business| Credential definitions, eligibility decisions, credential records, verification, and revocation history
Professional Development| Business| Professional profiles, experience, education history, portfolios, and authorized development records
Economic Participation| Business| Economic opportunities, publication, withdrawal, and future authorized participation workflows
Community| Business| Communities, community memberships, discussions, contributions, and moderation
Governance| Governance| Governance cases, formal decisions, authority, rationale, and decision history
Workflow Coordination| Coordination| Workflow instances, participant invocations, retries, compensation tracking, reconciliation, and escalation

2.2 Ownership boundaries

The following boundaries are mandatory:

1. Identity and Access owns organization memberships and role assignments. Organizations owns organization identity and organizational business records.
2. Organizations does not own user accounts, authentication identities, sessions, or shared authorization relationships.
3. Education owns educational classification and competency framework definitions. Assessment owns competency evaluation, decisions, and lifecycle.
4. Learning owns learner participation and completion records. Learning completion does not establish verified competency.
5. Assessment owns evidence references and evidence eligibility decisions. Media owns file identity, file versions, availability, and file lifecycle.
6. Credentials consumes versioned Assessment competency decisions. It does not independently award competencies.
7. Professional Development owns professional profiles and portfolios. It does not own accounts, competency decisions, or credential decisions.
8. Economic Participation owns opportunity records. Professional Development may reference opportunities but does not own them.
9. Community owns community membership. Organization membership does not automatically establish community membership.
10. Discovery owns derived search data, not the authoritative records represented in its indexes.
11. Notifications owns delivery. The domain that originates an event or business condition owns the decision to request a notification.
12. Governance owns formal governance decisions. The target domain validates and applies those decisions to its own records.
13. Workflow Coordination owns execution and recovery tracking. Participating domains retain ownership of their business records and corrections.
14. Audit owns accountability records but does not replace domain history or workflow history.
15. Reporting is a cross-domain read capability, not an independent business domain.

3. Domain Relationships and Dependency Boundaries

3.1 Relationship interpretation

A relationship between domains does not automatically authorize a direct implementation dependency.

Relationships are classified as follows:

Relationship| Meaning
Approved dependency direction| A permitted direction of interaction under the system architecture
Candidate business dependency| A proposed Business-to-Business relationship that requires explicit approval
Platform contract| A Business, Governance, or Coordination module consumes a Platform-owned contract
Governance contract| Governance submits a formal decision for validation and application by its target domain
Workflow participant contract| Workflow Coordination invokes a participant through its public contract
Published-fact integration| A consumer receives committed facts through a governed event contract
Projection relationship| A derived view is built from source-owned records or approved events

All interactions use public contracts. No relationship permits direct access to another module's private persistence.

3.2 Approved dependency direction

The system architecture establishes the following direction:

- Business modules may depend on Platform modules through public contracts.
- Governance and Workflow Coordination may use Platform contracts.
- Governance may submit decisions to Business domains through target-domain contracts.
- Workflow Coordination may invoke Business participants through participant contracts.
- Platform modules must not depend on Business implementations.
- Circular dependencies are prohibited.
- Infrastructure does not own business rules.

3.3 Domain relationship diagram

The diagram distinguishes the approved direction of Platform dependencies from candidate Business-to-Business relationships.

Solid arrows represent permitted dependency direction. Dashed arrows represent proposed relationships that require explicit contract and dependency approval. The diagram does not grant permission to access private persistence.

flowchart TB
    subgraph Platform["Platform Modules"]
        IAM["Identity and Access"]
        Media["Media"]
        Audit["Audit"]
        Notifications["Notifications"]
        Discovery["Discovery"]
    end

    subgraph Business["Business Modules"]
        Organizations["Organizations"]
        Education["Education"]
        Learning["Learning"]
        Assessment["Assessment"]
        Credentials["Credentials"]
        Professional["Professional Development"]
        Economic["Economic Participation"]
        Community["Community"]
    end

    subgraph Coordination["Governance and Coordination"]
        Governance["Governance"]
        Workflow["Workflow Coordination"]
    end

    Organizations --> IAM
    Education --> IAM
    Learning --> IAM
    Assessment --> IAM
    Credentials --> IAM
    Professional --> IAM
    Economic --> IAM
    Community --> IAM

    Education --> Organizations

    Education --> Media
    Learning --> Media
    Assessment --> Media
    Professional --> Media
    Community --> Media

    Organizations --> Audit
    Education --> Audit
    Learning --> Audit
    Assessment --> Audit
    Credentials --> Audit
    Professional --> Audit
    Economic --> Audit
    Community --> Audit

    Organizations --> Notifications
    Education --> Notifications
    Learning --> Notifications
    Assessment --> Notifications
    Credentials --> Notifications
    Professional --> Notifications
    Economic --> Notifications
    Community --> Notifications

    Learning -. "candidate contract" .-> Education
    Assessment -. "candidate contract" .-> Education
    Assessment -. "candidate contract" .-> Learning
    Credentials -. "candidate contract" .-> Assessment
    Professional -. "candidate contract" .-> Assessment
    Professional -. "candidate contract" .-> Credentials
    Economic -. "candidate reference" .-> Professional

    Governance -. "decision contract" .-> Organizations
    Governance -. "decision contract" .-> Education
    Governance -. "decision contract" .-> Community
    Governance -. "decision contract" .-> Economic

    Workflow -. "participant contract" .-> Organizations
    Workflow -. "participant contract" .-> Learning
    Workflow -. "participant contract" .-> Assessment
    Workflow -. "participant contract" .-> Credentials
    Workflow -. "participant contract" .-> Governance

    Business -. "published-fact integration; approval unresolved" .-> Discovery

Important diagram constraints

- Business-to-Business dashed relationships are candidates, not approved implementation dependencies.
- The Organizations-to-Identity and Access relationship represents Organizations invoking Identity and Access contracts. Identity and Access does not query or depend on the Organizations implementation.
- Discovery's consumption of Business-owned facts remains subject to the unresolved dependency question in system architecture §20. The diagram does not approve that integration.
- Governance and Workflow Coordination invoke target domains through public contracts. They do not modify participant persistence.
- Media, Audit, and Notifications interactions must follow the applicable ownership and transaction rules.

3.4 Business-to-Business dependency register

The following relationships are useful domain interactions, but their exact dependency edges must be approved and documented before implementation.

Consumer| Provider| Purpose| Status
Education| Organizations| Provider organization reference and organizational context| Candidate
Learning| Education| Course, content, learning path, and framework definitions| Candidate
Assessment| Education| Competency definitions, framework versions, and learning outcomes| Candidate
Assessment| Learning| Learning activity and submission context| Candidate
Credentials| Assessment| Versioned competency decisions and eligibility inputs| Candidate
Professional Development| Assessment| Authoritative competency references| Candidate
Professional Development| Credentials| Authoritative credential references| Candidate
Economic Participation| Professional Development| Public professional profile references where authorized| Candidate

Each proposed dependency requires:

- A documented business reason.
- An explicit consumer and provider.
- A public contract and ownership boundary.
- Required authorization and disclosure rules.
- Version and compatibility expectations.
- Idempotency and failure behavior where applicable.
- An explicit decision or dependency-register approval.

A relationship in this table must not be interpreted as permission to introduce a direct module dependency.

4. Shared Modeling Rules

The following rules apply to every domain.

1. Every authoritative record has one owning domain.
2. Cross-domain operations use public contracts.
3. No domain modifies another domain's private persistence.
4. Cross-domain references use stable public identifiers.
5. References preserve the exact version required to interpret a historical decision.
6. IDs do not depend on names, labels, storage paths, URLs, indexes, or classifications.
7. Historical records preserve the definitions, policies, evidence, and versions used when decisions were made.
8. State transitions identify the owner, authority, preconditions, effects, and history requirements.
9. Projections identify their source, source version, and provenance.
10. Projections never replace authoritative records.
11. Availability, visibility, eligibility, authorization, and verification are distinct concepts.
12. A role assignment does not establish professional qualification.
13. A user-submitted claim does not become verified merely because it is stored in a profile.
14. Cross-domain workflows do not imply distributed database transactions.
15. Compensation is performed by the domain that owns the affected business record.
16. Unknown outcomes require reconciliation before unsafe retries.
17. Deferred capabilities are not authorized by their presence in the domain model.

4.1 Shared architectural mechanics

The following topics are governed by the system architecture.

Topic| System architecture section
Module ownership and dependency direction| §5
Transactions, outbox, idempotency, compensation, and reconciliation| §6
Events, event envelopes, versioning, and replay| §7
Workflow coordination| §8
Evidence and competency| §9
Authorization and revocation| §10
Governance decisions| §11
Accounts, organizations, and memberships| §12
Notifications and Discovery| §13
Privacy and retention| §14

5. Identity and Access

Identity and Access owns accounts, authentication identities, sessions, organization memberships, invitations, role assignments, and shared authorization relationships.

It does not own organization records, organization profiles, community memberships, professional qualifications, or domain-specific eligibility decisions.

5.1 Aggregate candidates

- "UserAccount"
- "AuthenticationIdentity"
- "Session"
- "RoleAssignment"
- "OrganizationMembership"
- "OrganizationInvitation"
- "AuthorizationPolicy"

5.2 Domain concepts

- "AuthenticationCredentialReference"
- "Role"
- "Permission"
- "AuthorizationRelationship"
- "SecurityEvent"

5.3 Lifecycle

Account and organization membership states follow system architecture §12.

An invitation does not create an active membership. Membership activation requires the applicable acceptance, authorization, and validation rules.

5.4 Organization reference boundary

Identity and Access stores the organization identifier associated with a membership. This is an external reference, not ownership of the organization record.

The integration must preserve the Platform dependency boundary:

1. Identity and Access does not query the Organizations database or depend on its implementation.
2. An authorized application workflow obtains the canonical organization identifier from the Organizations contract.
3. The application workflow invokes the Identity and Access membership contract with that identifier.
4. Identity and Access validates account, membership, role, authorization, and membership-specific rules.
5. Organization lifecycle changes that require membership updates are initiated through an explicit Organizations-to-Identity and Access contract.
6. Identity and Access does not infer organization existence, status, or verification from an email domain.
7. Organization references remain stable and do not duplicate organization business records.

The detailed validation and consistency contract remains subject to the dependency and integration decisions identified in §24.

5.5 Invariants

- Credential secrets are never exposed.
- Suspended or deactivated accounts and revoked sessions authorize no new protected operation.
- Roles are scoped and do not prove professional qualification.
- An invitation alone creates no active membership.
- Membership references an account and a canonical organization identifier.
- Membership does not grant blanket access to organization resources.
- Email address or domain alone never establishes membership.
- Organization business status remains authoritative in Organizations.
- Identity and Access never reads or modifies Organizations private persistence.
- Membership changes preserve authorization history.

5.6 Candidate events

"UserAccountRegistered", "UserAccountVerificationStarted", "UserAccountActivated", "UserAccountSuspended", "UserAccountDeactivated", "AuthenticationIdentityLinked", "AuthenticationIdentityUnlinked", "SessionCreated", "SessionRevoked", "RoleAssignmentCreated", "RoleAssignmentChanged", "RoleAssignmentRevoked", "OrganizationInvitationIssued", "OrganizationInvitationAccepted", "OrganizationInvitationExpired", "OrganizationMembershipActivated", "OrganizationMembershipSuspended", "OrganizationMembershipRevoked", "AuthorizationRelationshipChanged", "AuthorizationPolicyChanged".

6. Organizations

Organizations owns organization identity and organizational business records.

6.1 Aggregate candidates

- "Organization"
- "OrganizationProfile"
- "OrganizationRelationship"

6.2 Domain concepts

- "OrganizationClassification"
- "OrganizationStatus"
- "OrganizationVerificationState"
- "OrganizationHistory"

6.3 Lifecycle

Organization states follow system architecture §12:

"Draft", "Submitted", "UnderReview", "Verified", "Rejected", "Suspended", and "Deactivated".

The existence of a verification state does not authorize institutional verification in R1.

6.4 Invariants

- Profile changes create no new organization identity.
- Classification is not verification.
- Verification is not activation.
- Verification claims require supporting authority and evidence.
- Deactivation preserves ownership and audit history.
- Organization status changes may require dependent membership and authorization reevaluation.
- Organizations initiates membership-related changes through Identity and Access contracts.
- Organizations does not own accounts, sessions, organization memberships, or role assignments.
- Where an approved governance process applies, Governance decides and Organizations validates and applies the decision to its own records.
- Institutional verification remains deferred under "FR-ORG-006".

6.5 Candidate events

"OrganizationCreated", "OrganizationSubmitted", "OrganizationUnderReview", "OrganizationVerified", "OrganizationRejected", "OrganizationSuspended", "OrganizationDeactivated", "OrganizationProfileUpdated", "OrganizationClassificationChanged".

7. Education

Education owns educational content, educational classification, learning outcomes, and competency framework definitions.

It does not make learner competency decisions.

7.1 Aggregate candidates

- "EducationalProvider"
- "Catalog"
- "Course"
- "CourseVersion"
- "LearningPath"
- "ContentReview"
- "PublicationRecord"

7.2 Domain concepts

- "CatalogEntry"
- "Discipline"
- "SubjectArea"
- "Topic"
- "Concept"
- "CompetencyFramework"
- "CompetencyFrameworkVersion"
- "CompetencyDefinition"
- "CompetencyDefinitionVersion"
- "LearningOutcome"
- "Module"
- "Lesson"
- "LearningResource"
- "LearningActivityDefinition"
- "ContentLicense"
- "ContentAttribution"
- "PrerequisiteRelationship"

7.3 Educational classification

The proposed classification hierarchy is:

Discipline
└── Subject Area
    └── Topic
        └── Concept

Classification may be many-to-many where the domain rules permit it.

Classification definitions are not learner achievement records.

7.4 Course structure

Course
└── Course Version
    └── Module
        └── Lesson
            ├── Learning Resource
            ├── Learning Activity
            └── Knowledge Check

Learning paths may reuse courses, lessons, activities, laboratories, projects, resources, and assessments through approved contracts.

There is no separate Taxonomy and Competencies module.

7.5 Invariants

- Published versions are immutable.
- Approval applies to a specific content version.
- A competency definition describes a capability and awards nothing.
- Content ownership differs from publication authority.
- Providers require publication authority.
- Licensing and attribution are retained.
- A catalog entry is not authoritative educational content.
- Publication passes the required review process.
- Historical records preserve exact content and framework versions.
- Learning and Assessment do not modify Education's framework definitions.
- Provider restrictions follow system architecture §3.1.
- The initial discipline subset requires explicit product approval.
- Advanced cross-framework interoperability may be deferred.

7.6 Candidate events

"EducationalProviderRegistered", "CatalogCreated", "CatalogEntryPublished", "CatalogEntryWithdrawn", "CourseCreated", "CourseSubmittedForReview", "CourseApproved", "CourseRejected", "CourseVersionPublished", "CourseVersionArchived", "LearningPathPublished", "LearningOutcomePublished", "CompetencyFrameworkPublished", "CompetencyFrameworkVersionPublished", "CompetencyDefinitionPublished", "ContentLicenseChanged", "ContentAccessRevoked".

8. Learning

Learning owns learner participation and delivery records.

8.1 Aggregate candidates

- "LearningOffering"
- "Enrollment"
- "LearningPathInstance"
- "ActivityAttempt"
- "ProgressRecord"
- "CompletionRecord"
- "LearningTeam"

8.2 Domain concepts

- "LearningAccessGrant"
- "LearningSchedule"
- "LearningParticipation"
- "LearningActivityInstance"

8.3 Enrollment models

Potential enrollment models include:

- Self-enrollment.
- Assigned enrollment.
- Approval-based enrollment.
- Application-based enrollment.
- Invitation-based enrollment.
- Team enrollment.

Their availability is subject to product scope and explicit workflow approval.

8.4 Proposed enrollment states

"Requested", "PendingApproval", "Active", "Suspended", "Completed", "Cancelled", and "Rejected".

These states do not necessarily apply to every enrollment model. Each supported model requires explicit transition rules.

8.5 Invariants

- Enrollment and access are separate concepts.
- Duplicate requests create no duplicate active enrollment.
- Learning records preserve the content, offering, and path versions used.
- Completion follows defined learning criteria.
- Completion does not prove verified competency.
- Access revocation preserves historical participation.
- Teams enforce membership and authorization.
- Learning does not own educational content or competency definitions.
- Learning does not award competencies.
- Learning does not bypass Assessment when competency verification is required.

8.6 Candidate events

"LearningOfferingPublished", "LearnerEnrollmentRequested", "LearnerEnrolled", "EnrollmentApproved", "EnrollmentRejected", "EnrollmentSuspended", "EnrollmentCancelled", "LearningAccessGranted", "LearningAccessRevoked", "ActivityAttemptStarted", "ActivityAttemptSubmitted", "LearningProgressUpdated", "LearningPathStarted", "LearningPathCompleted", "LearningCompleted".

9. Assessment

Assessment owns assessment execution, evidence references, evidence eligibility, evaluation, and competency decisions.

9.1 Aggregate candidates

- "AssessmentDefinition"
- "AssessmentVersion"
- "AssessmentSubmission"
- "EvidenceReference"
- "Evaluation"
- "CompetencyDecision"
- "AssessmentReview"

9.2 Domain concepts

- "AssessmentMethod"
- "Rubric"
- "RubricVersion"
- "EvidenceEligibility"
- "CompetencyClaim"
- "AssessorAuthorization"
- "ReassessmentRecord"

"ReassessmentRecord" is a future concept. Formal appeals and reassessment workflows are deferred under "FR-ASM-012" and are not authorized for R1.

9.3 Independent lifecycle dimensions

The following states describe separate lifecycle dimensions. They must not be collapsed into one status.

Assessment submission states (proposed):

"Draft", "Submitted", "UnderReview", "AdditionalInformationRequired", "Evaluated", "Accepted", "Rejected", and "Withdrawn".

Evidence eligibility states:

"Eligible", "Pending", "Invalidated", "Unavailable", and "UnderReview".

Competency states:

"Pending", "Awarded", "UnderReview", "Suspended", "Invalidated", and "Expired".

Competency transitions are policy-driven. There is no universal expiry rule.

Evidence identity and file-change handling follow system architecture §9.1.

9.4 Evidence identity

Assessment maintains an evidence reference to a specific immutable Media file version.

Identifier| Meaning| Owner
"mediaAssetId"| Logical uploaded file| Media
"fileVersionId"| Immutable content version| Media
"evidenceReferenceId"| File version associated with an assessment context| Assessment

Each assessment context creates its own evidence reference. Replacing an uploaded file never silently changes an existing evidence reference.

9.5 Decision records

Evidence decision records preserve:

- "mediaAssetId".
- "fileVersionId".
- "evidenceReferenceId".
- Observed Media status and status version.
- Assessment and evaluation context.
- Decision authority and policy version.
- Decision timestamp and history.

Competency decision records preserve:

- Competency definition and framework version.
- Evaluation result.
- Evidence references.
- Decision ID and version.
- Decision authority.
- Policy version.
- Decision timestamp and history.

9.6 Invariants

- Media owns file status; Assessment owns evidence eligibility.
- Availability does not establish eligibility.
- Unknown or stale file status confirms nothing.
- Evidence decisions preserve the exact file version and observed status.
- Assessor authorization is scoped by discipline, assessment type, and authority.
- A role assignment alone proves no assessor qualification.
- Evidence invalidation, assessment review, and competency invalidation are separate transitions.
- Assessment owns competency decisions and their lifecycle.
- A competency definition does not establish that a learner has achieved the competency.
- Restoring a file requires reevaluation; it does not automatically restore an evidence or competency decision.
- Formal appeals and reassessment remain deferred unless separately approved.

9.7 Candidate events

"AssessmentPublished", "AssessmentSubmissionReceived", "AssessmentSubmissionWithdrawn", "EvidenceReferenceCreated", "EvidenceEligibilityChanged", "EvidenceInvalidated", "EvidenceReviewStarted", "AssessmentReviewStarted", "AssessmentEvaluated", "AssessmentDecisionRecorded".

Governed competency events:

"CompetencyAwarded", "CompetencyReviewStarted", "CompetencySuspended", "CompetencyInvalidated", "CompetencyExpired", "CompetencyRestored".

10. Credentials

Credentials owns credential definitions, eligibility decisions, credential records, verification, and revocation history.

It consumes versioned competency decisions owned by Assessment.

Credential issuance is not authorized for R1.

10.1 Aggregate candidates

- "CredentialDefinition"
- "Credential"
- "CredentialVerificationRequest"
- "RevocationRecord"

These are future-oriented candidates until credential capabilities are explicitly approved.

10.2 Domain concepts

- "CredentialSubject"
- "CredentialIssuer"
- "CredentialEvidenceReference"
- "CredentialDependency"
- "CredentialStatus"
- "CredentialPolicyVersion"

10.3 Dependency states

"Satisfied", "Pending", "Unsatisfied", "UnderReview", and "Invalidated".

10.4 Proposed credential states

"Pending", "Issued", "Active", "UnderReview", "Suspended", "Revoked", "Expired", and "Superseded".

These states describe a future credential lifecycle and do not authorize R1 issuance.

10.5 Invariants

- Issuance requires an authorized issuer and approved credential policy.
- Eligibility records exact competency decision IDs and versions.
- Stale or unknown data never satisfies credential eligibility.
- Credential transitions preserve history.
- Verification discloses only permitted data.
- Evidence remains private by default.
- Competency restoration triggers credential reevaluation, not automatic credential restoration.
- Credentials never independently awards competencies.
- Credential issuance remains deferred or conditional under the approved product scope.

10.6 Candidate events

When credential functionality is authorized:

"CredentialEligibilityEvaluated", "CredentialIssued", "CredentialPublished", "CredentialVerificationRequested", "CredentialVerified", "CredentialReviewStarted", "CredentialSuspended", "CredentialRevoked", "CredentialExpired", "CredentialRestored".

10.7 Standards under consideration

The following standards are references for future evaluation, not selected implementation requirements:

- "Open Badges 3.0" (https://www.imsglobal.org/spec/ob/v3p0/)
- "W3C Verifiable Credentials Data Model 2.0" (https://www.w3.org/TR/vc-data-model-2.0/)

11. Professional Development

Professional Development owns professional profiles, experience, education history, portfolios, and authorized development records.

It does not own opportunity records, accounts, competency decisions, or credential decisions.

11.1 Proposed R1 concepts

- "ProfessionalProfile"
- "Portfolio"
- "PortfolioItem"
- "ProfessionalExperience"
- "EducationHistory"
- "ProfessionalSummary"
- "ProfessionalSkillReference"
- "ProfessionalInterest"

These concepts must be implemented only to the extent authorized by the accepted R1 requirements.

11.2 Future concepts

- "DevelopmentGoal"
- "ProfessionalDevelopmentPlan"
- "DevelopmentActivity"
- "CareerProgressRecord"
- "ProfessionalOpportunityReference"

11.3 Invariants

- A professional profile is not an authentication account.
- A professional profile grants no access.
- Competency and credential references retain authoritative IDs and versions.
- Self-declared claims are never presented as independently verified.
- Portfolio items preserve ownership and provenance.
- Portfolio resources use Media identifiers and authorized access.
- Publication respects licensing, confidentiality, and visibility.
- Professional Development does not own or modify Assessment competency decisions.
- Professional Development does not own or modify Credentials records.
- Opportunity references do not transfer opportunity ownership.
- Profiles do not imply networking or mentorship capabilities.
- Mentorship and professional networking remain deferred under "FR-PRO-007" and "FR-PRO-008".

11.4 Candidate events

"ProfessionalProfileCreated", "ProfessionalProfileUpdated", "PortfolioCreated", "PortfolioItemAdded", "PortfolioItemRemoved".

12. Economic Participation

Economic Participation owns economic opportunity records, opportunity publication, withdrawal, and future authorized participation workflows.

R1 covers opportunity publication and discovery only.

12.1 Proposed R1 concepts

- "EconomicOpportunity"
- "OpportunityPublisherReference"
- "OpportunityCategory"
- "OpportunityEligibilityInformation"
- "OpportunityPublicationRecord"

12.2 Future concepts

- "ParticipationApplication"
- "ParticipationRecord"
- "ContributionRecord"
- "EligibilityEvaluation"
- "ParticipationAgreement"
- "EconomicActivity"
- "SettlementReference"

These concepts do not authorize applications, employer selection, payment processing, settlement, or marketplace functionality.

12.3 Ownership boundary

- Economic Participation owns opportunity identity, content, publication, withdrawal, closure, and archival.
- Professional Development owns professional profiles and portfolios.
- Professional Development may expose authorized professional references to Economic Participation through approved contracts.
- Economic Participation may reference a professional profile without owning or modifying it.
- Discovery maintains derived opportunity search projections but does not own opportunity records.

12.4 Invariants

- Publishers are responsible for listing accuracy and legitimacy.
- Publisher-declared requirements are distinct from independently verified criteria.
- Discovery does not guarantee employment or commercial success.
- Voluntary community contributions are distinct from paid services.
- Opportunity publication, withdrawal, closure, and archival preserve history.
- Future participation uses authoritative identity and eligibility information.
- Future participation prevents duplicate operations through idempotency controls.
- No payment, escrow, payout, tax, or settlement capability is implied.
- Opportunity applications, employer selection, and advanced matching remain deferred under "FR-OPP-007", "FR-OPP-008", and "FR-OPP-012".

12.5 Candidate events

"EconomicOpportunityCreated", "EconomicOpportunityPublished", "EconomicOpportunityWithdrawn", "EconomicOpportunityClosed", "EconomicOpportunityArchived".

13. Community

Community owns communities, community memberships, discussions, contributions, and moderation.

13.1 Aggregate candidates

- "Community"
- "CommunityMembership"
- "Discussion"
- "DiscussionPost"
- "KnowledgeContribution"
- "ModerationCase"

13.2 Domain concepts

- "CommunityProfile"
- "Comment"
- "ModerationDecision"
- "CommunityGuidelineVersion"

13.3 Future concepts

- "CollaborationSpace"
- "CollaborationActivity"

Collaborative workspaces and advanced project collaboration remain deferred under "FR-COM-004" and "FR-COM-005".

13.4 Community membership

A community membership records:

- Subject.
- Community.
- Membership type.
- Membership status.
- Community roles.
- Granting authority.
- Effective period.
- Record version.

Community membership is independent of organization membership.

An organization membership grants no community membership unless an explicit community policy and authorized workflow establish that relationship.

Community membership lifecycle transitions require further definition.

13.5 Invariants

- Discussions belong to an authorized community.
- Community validates its own memberships.
- Community membership grants no blanket access to other resources.
- Contributions preserve author, source, and attribution.
- Edits and removals preserve required history.
- Moderation is authorized and audited where required.
- Community participation proves no verified competency.
- Community membership does not imply organization membership.
- Organization membership does not automatically imply community membership.
- Community does not own collaboration capabilities excluded from R1.
- Reporting and moderation are foundational community capabilities.

13.6 Candidate events

"CommunityCreated", "CommunityUpdated", "CommunityMembershipCreated", "CommunityMembershipActivated", "CommunityMembershipSuspended", "CommunityMembershipRevoked", "DiscussionCreated", "DiscussionPostCreated", "DiscussionPostUpdated", "DiscussionPostRemoved", "KnowledgeContributionPublished", "ModerationCaseOpened", "ModerationDecisionRecorded".

14. Media

Media owns file identity, immutable versions, storage references, scanning, availability, and file lifecycle.

14.1 Aggregate candidates

- "MediaAsset"
- "MediaFileVersion"
- "FileScan"

14.2 Domain concepts

- "StorageReference"
- "FileAvailability"
- "FileLifecycleStatus"
- "FileAccessPolicyReference"
- "FileProvenance"

14.3 Invariants

- Each logical file has a stable Media identity.
- File versions are immutable.
- New content creates a new file version.
- File availability is explicit.
- Quarantined, rejected, and deleted files are not normally retrievable.
- Restoration preserves the previous file lifecycle history.
- File access is authorized.
- Media does not decide evidence eligibility.
- Assessment owns evidence references and evidence eligibility decisions.
- Consumers reference exact file versions whenever content integrity matters.
- Storage paths are not file identities.
- File restoration does not restore dependent Assessment or Credentials decisions.
- File lifecycle operations follow system architecture §9.1.

14.4 Candidate lifecycle events

The governed Media lifecycle vocabulary is defined in system architecture §9.1:

"MediaAssetCreated", "MediaFileVersionUploaded", "MediaFileVersionScanStarted", "MediaFileVersionScanPassed", "MediaFileVersionScanFailed", "MediaFileVersionQuarantined", "MediaFileVersionRejected", "MediaFileVersionAvailabilityRevoked", "MediaFileVersionDeleted", "MediaFileVersionRestored".

15. Audit

Audit owns accountability records and controlled append.

15.1 Domain concepts

- "AuditRecord"
- "AuditActor"
- "AuditAction"
- "AuditTarget"
- "AuditContext"
- "AuditCorrelation"
- "AuditPolicyReference"

15.2 Invariants

- Required audit failure blocks the protected operation.
- Required audit records participate in the protected local transaction.
- Records are not silently rewritten.
- Access is restricted.
- Sensitive data is minimized.
- Audit records preserve actor, action, target, context, and correlation where required.
- Audit history does not replace domain history.
- Audit history does not replace workflow history.
- Audit records are not business events.
- Retention and deletion follow approved legal and operational policy.

16. Notifications

Notifications owns notification requests, preferences, templates, delivery attempts, and delivery outcomes.

Business domains own notification intent.

16.1 Aggregate candidates

- "NotificationRequest"
- "NotificationTemplate"
- "NotificationPreference"
- "DeliveryAttempt"

16.2 Domain concepts

- "NotificationRecipientReference"
- "NotificationChannel"
- "NotificationTemplateVersion"
- "ProviderReference"
- "DeliveryOutcome"
- "NotificationPolicy"
- "DeliveryReceipt"

16.3 Ownership boundary

Business domains determine:

- Whether a notification is required.
- Why the notification is required.
- Its intended recipient.
- Its business priority and urgency.
- The business context and permitted information.

Notifications determines how the request is processed and delivered through authorized channels.

16.4 Invariants

- Notification requests are durable.
- Duplicate requests are deduplicated.
- Delivery attempts are observable.
- Retries are bounded.
- Unknown provider outcomes are reconciled before unsafe retries.
- Notification delivery failure does not roll back the originating business operation.
- Templates are versioned.
- Preferences are respected subject to mandatory security notifications.
- Sensitive authentication information is never included.
- Provider-reported delivery does not establish that a recipient read the notification.
- Notification delivery follows system architecture §13.
- Provider selection remains unresolved.

16.5 Candidate events

"NotificationRequested", "NotificationAccepted", "NotificationDeliveryStarted", "NotificationDeliveryAttempted", "NotificationDelivered", "NotificationDeliveryFailed", "NotificationDeliveryRetryScheduled", "NotificationDeliveryEscalated", "NotificationCancelled", "NotificationPreferenceChanged".

17. Discovery

Discovery owns derived search data and indexes. It does not own the source records represented in its projections.

17.1 Domain concepts

- "SearchDocument"
- "SearchProjection"
- "SearchIndex"
- "DiscoveryQuery"
- "DiscoveryFilter"
- "IndexingRecord"
- "ProjectionVersion"

17.2 Ownership and integration boundary

- Source domains own authoritative records and lifecycle decisions.
- Discovery owns derived search projections and index maintenance.
- A projection preserves source identity, source version, and provenance.
- Discovery does not modify source records.
- Business-event consumption remains subject to the unresolved dependency question in system architecture §20.
- This document does not approve a new Business-to-Platform dependency or an event transport mechanism.

17.3 Invariants

- Projections preserve source ID, source version, and provenance.
- Projections are rebuildable or reconcilable.
- Search results, snippets, and facets disclose no restricted information.
- Projections never establish authorization.
- Direct access is revalidated against authoritative authorization and resource state.
- Revocation and withdrawal are reflected according to policy.
- Stale projections cannot override authoritative records.
- Advanced recommendations remain deferred under "FR-SRC-005".

17.4 Candidate events

"SearchProjectionUpdated", "SearchIndexRefreshStarted", "SearchIndexRefreshCompleted", "SearchIndexRefreshFailed", "SearchProjectionRebuilt".

18. Governance

Governance owns formal cases and decisions. Target domains validate and apply those decisions to their own records.

18.1 Aggregate candidates

- "GovernanceCase"
- "GovernanceDecision"
- "DecisionApplication"
- "GovernanceReview"

18.2 Domain concepts

- "GovernanceSubmission"
- "GovernanceEvidenceReference"
- "DecisionAuthority"
- "DecisionPolicyVersion"
- "DecisionRationale"

18.3 Proposed case states

"Submitted", "UnderReview", "AdditionalInformationRequired", "DecisionPending", "Decided", "Closed", and "Escalated".

These are proposed Governance case states. They are distinct from the shared decision-application and participant-operation statuses in system architecture §§6 and 11.

18.4 Decision ownership

Governance owns:

- Case identity and history.
- Decision authority and rationale.
- Decision policy version.
- Formal decision records.
- Submission and application tracking.

The target domain owns:

- Validation against its authoritative record.
- Authorization and state-transition checks.
- Application of an accepted decision.
- Its resulting business state and history.
- Rejection of an invalid or inapplicable decision.

18.5 Invariants

- Governance does not directly modify target-domain persistence.
- Target domains validate decision authority and applicability.
- Decision application is idempotent.
- Revisions preserve history.
- Business rejection is distinct from technical failure.
- A recorded Governance decision does not prove that the target domain applied it.
- The decision envelope and application lifecycle follow system architecture §11.

18.6 Candidate events

"GovernanceCaseSubmitted", "GovernanceCaseUnderReview", "GovernanceEvidenceRequested", "GovernanceDecisionRecorded", "GovernanceDecisionSubmitted", "GovernanceDecisionAccepted", "GovernanceDecisionApplied", "GovernanceDecisionRejected", "GovernanceDecisionEscalated", "GovernanceCaseClosed".

19. Workflow Coordination

Workflow Coordination owns cross-domain execution and recovery tracking. It does not own or directly mutate participant business records.

19.1 Aggregate candidates

- "WorkflowInstance"
- "ParticipantInvocation"
- "CompensationRecord"
- "EscalationRecord"

19.2 Domain concepts

- "WorkflowDefinitionVersion"
- "WorkflowStep"
- "ParticipantOperationReference"
- "WorkflowTransition"
- "RetryRecord"
- "TimeoutRecord"
- "WorkflowCorrelation"
- "ReconciliationRecord"

19.3 Lifecycle distinction

Workflow-instance states describe orchestration progress.

Proposed internal workflow-instance states:

"Requested", "Accepted", "Running", "Pending", "Completed", "Rejected", "Failed", "Unknown", "Escalated", and "Cancelled".

Participant-operation statuses follow the shared contract vocabulary in system architecture §6.4:

"Requested", "Accepted", "Pending", "Completed", "Rejected", "Failed", "Unknown", and "Escalated".

The two vocabularies must not be treated as interchangeable.

"Running" and "Cancelled" are internal workflow-instance states. They do not add new shared participant-operation outcomes.

19.4 Invariants

- Workflow Coordination owns workflow instance identity and execution history.
- Participants own their business records and state transitions.
- Participants validate their own commands.
- Workflow Coordination never modifies participant private persistence.
- Each workflow defines its sequence, success criteria, timeout, retry, and failure behavior.
- Each participant invocation uses a stable operation identity.
- Retries preserve the participant operation identity.
- Unknown outcomes are reconciled before unsafe retries.
- Compensation is requested from and executed by the participant that owns the affected record.
- Compensation is not a global rollback.
- Running workflows retain their definition version.
- Workflow migration requires an explicit policy.
- Reconciliation preserves the original operation and decision history.
- Workflow Coordination follows system architecture §8.

19.5 Candidate events

"WorkflowRequested", "WorkflowAccepted", "WorkflowStarted", "WorkflowStepStarted", "WorkflowParticipantInvoked", "WorkflowParticipantCompleted", "WorkflowParticipantFailed", "WorkflowParticipantOutcomeUnknown", "WorkflowRetryScheduled", "WorkflowCompensationRequested", "WorkflowCompensationCompleted", "WorkflowEscalated", "WorkflowCompleted", "WorkflowFailed".

20. Reporting and Privacy

20.1 Reporting

Reporting is a cross-domain read capability, not an independent domain.

Potential concepts include:

- "ReportDefinition"
- "ReportRequest"
- "ReportProjection"
- "ReportExecution"
- "ReportResultReference"
- "DataSourceReference"

Reporting must:

- Identify its source domains.
- Identify source versions or freshness where relevant.
- Enforce authorization.
- Minimize sensitive information.
- Preserve provenance.
- Avoid treating reports as authoritative business decisions.
- Avoid treating reports as authorization decisions.
- Respect privacy, retention, and disclosure policies.

20.2 Privacy

Privacy operations are performed by the domains that own the affected data.

Workflow Coordination may track cross-domain privacy requests but does not acquire ownership of the underlying records.

Potential concepts include:

- "PrivacyRequest"
- "PrivacyRequestSubject"
- "PrivacyOperation"
- "DomainProcessingTask"
- "LegalHoldReference"
- "PrivacyOutcome"

Privacy operations include:

- Access.
- Correction.
- Restriction.
- Retention.
- Deletion.
- Anonymization.
- Export.

Privacy request states follow system architecture §14.

Partial completion, unresolved work, legal holds, and failures must remain visible in the overall request history.

21. R1 Scope Alignment

This section maps the proposed domain model to the current product scope. It does not authorize implementation or expand the release commitment.

Domain| Proposed R1 capability| Restrictions
Identity and Access| Accounts, authentication, sessions, organization memberships, invitations, and basic roles| Federation is conditional; identity-document verification is excluded
Organizations| Registration, classification, profiles, and administration| "FR-ORG-006" institutional verification is deferred
Education| Classification foundations, content, courses, learning paths, and publication| Initial disciplines require approval; advanced cross-framework interoperability may be deferred
Learning| Enrollment, practical activities, submissions, progress, and completion| No universal simulation engine is required
Assessment| Assessment definitions, submissions, evidence, evaluation, and foundational verification| "FR-ASM-012" appeals and reassessment are deferred
Credentials| Conceptual eligibility and dependency model| Credential issuance is not authorized for R1
Professional Development| Profiles, experience, education history, and portfolios| "FR-PRO-007" mentorship and "FR-PRO-008" networking are deferred
Economic Participation| Opportunity publication, browsing, and discovery| "FR-OPP-007", "FR-OPP-008", and "FR-OPP-012" are deferred; no payments, accounts, escrow, settlement, or marketplace
Community| Communities, discussions, Q&A, knowledge exchange, reporting, moderation, and activity links| "FR-COM-004" through "FR-COM-007" are deferred; voluntary and paid work remain distinct
Media| Controlled file lifecycle| Storage provider and implementation remain undecided
Discovery| Permission-aware search| "FR-SRC-005" advanced recommendations are deferred
Notifications| In-app and email notifications| Provider selection remains undecided
Audit and reporting| Accountability records and basic operational reporting| Retention follows approved policy
Governance| Administration, content governance, moderation authority, and formal decisions| "FR-ADM-005" advanced appeals are deferred
Workflow Coordination| Cross-domain workflows required by approved capabilities| Each workflow must be justified and approved

Work outside the accepted product scope requires:

1. A documented business reason.
2. Requirement traceability.
3. A named domain owner.
4. Dependency and contract assessment.
5. Security and privacy assessment.
6. Governance and operational assessment.
7. Explicit product approval.

An architectural decision does not independently authorize product scope.

22. Domain Invariants

The following identifiers are reserved for domain-model invariants. They are distinct from unresolved decision identifiers such as "DM-004" and "DM-010".

ID| Invariant
DM-INV-001| Each authoritative record has one owning domain.
DM-INV-002| Cross-domain operations use public contracts.
DM-INV-003| No domain modifies another domain's private persistence.
DM-INV-004| Platform modules do not depend on Business implementations.
DM-INV-005| Projections never replace authoritative records.
DM-INV-006| References preserve stable identity and required versions.
DM-INV-007| Historical decisions preserve the definitions, policies, and evidence used.
DM-INV-008| Assessment owns competency decisions and their lifecycle.
DM-INV-009| Media owns file lifecycle and immutable versions.
DM-INV-010| Evidence references identify exact file versions.
DM-INV-011| Community owns community membership.
DM-INV-012| Identity and Access owns organization memberships and role assignments.
DM-INV-013| Credentials consumes versioned competency decisions.
DM-INV-014| Discovery projections do not establish authorization.
DM-INV-015| Target domains validate and apply Governance decisions through public contracts.
DM-INV-016| Workflow Coordination never mutates participant records.
DM-INV-017| Compensation is performed by the domain that owns the affected record.
DM-INV-018| Required audit records join the protected local transaction.
DM-INV-019| Required outbox records join the local transaction.
DM-INV-020| Consumers handle duplicate delivery idempotently.
DM-INV-021| Event schema version and aggregate version are distinct.
DM-INV-022| Unknown outcomes are reconciled before unsafe retries.
DM-INV-023| Notification failure does not roll back an already committed business change.
DM-INV-024| Owning domains perform privacy operations on their authoritative records.
DM-INV-025| Deferred or conditional capabilities are not approved R1 functionality.
DM-INV-026| Restoring a file does not automatically restore an assessment or credential decision.
DM-INV-027| Identity and Access stores organization identifiers as references and does not query or depend on Organizations private implementation.
DM-INV-028| Business-to-Business dependencies require explicit approval and documented public contracts.
DM-INV-029| Discovery consumption of Business-owned facts is not authorized until its dependency and event integration boundary is resolved.
DM-INV-030| Economic Participation owns economic opportunity records; Professional Development owns professional profiles and portfolios.

These invariants define architectural expectations. They do not prove that an implementation complies with them.

23. Transactions, Events, and Consistency

23.1 Transaction boundaries

The system architecture prohibits distributed database transactions.

The following local transaction boundaries apply:

Transaction| Atomic records
Producer transaction| Business change, required audit record, required outbox record, command idempotency record
Consumer transaction| Consumer state change, consumer receipt, required audit record, newly generated outbox events

A local transaction must not imply a distributed transaction with another domain or external provider.

23.2 Transactional outbox

The transactional outbox pattern is an approved architectural pattern under ADR-P06.

The approval applies to the pattern and its consistency guarantee. It does not select an event broker, transport, publisher technology, queue, worker implementation, or deployment topology.

The following distinctions are mandatory:

- The producer's business change and required outbox record commit atomically.
- A separate publisher delivers committed events.
- Delivery is at least once.
- Consumers handle duplicate delivery idempotently.
- Event delivery technology remains unresolved under "DM-010".
- No broker or transport may be assumed approved by this domain model.

The validation strategy must treat the transactional outbox pattern as approved while continuing to validate the implementation mechanism when that mechanism is selected.

23.3 Event envelope

Candidate event contracts should support the system architecture's event envelope:

- Event ID.
- Event type.
- "eventVersion".
- Aggregate ID.
- "aggregateVersion".
- Producer.
- Timestamp.
- Correlation ID.
- Causation ID.
- Payload.

"eventVersion" identifies the event schema version.

"aggregateVersion" identifies the aggregate state version.

These values are not interchangeable.

23.4 Delivery and recovery

- Delivery is at least once.
- No global ordering or immediate delivery is assumed.
- No downstream completion is implied by successful publication.
- Consumers tolerate duplicate and out-of-order delivery.
- Unsupported or malformed events are not silently discarded.
- Retries are bounded and use backoff.
- Failed delivery remains observable.
- Replay is authorized, audited, bounded, and provenance-preserving.
- Replay does not create a new business decision or bypass domain rules.
- Projection rebuild, event reprocessing, and business correction are distinct recovery operations.

23.5 Idempotency

Command and consumer idempotency follow the approved architectural decisions and system architecture §6.

Situation| Required behavior
Same command key and payload| Return the original result
Same command key with different payload| Reject as a conflict
Concurrent duplicate commands| Execute the protected operation once
Duplicate event with an existing receipt| Do not repeat the business effect
Workflow retry| Reuse the participant operation identity
External side effect| Use provider idempotency keys where available
Unknown outcome| Reconcile before unsafe retry

Exactly-once external side effects are not guaranteed.

23.6 Cross-domain consistency

Cross-domain workflows use local transactions, public contracts, idempotency, durable state, and reconciliation.

- Participants own their records.
- Workflow Coordination owns execution tracking.
- Compensation is participant-owned.
- Unknown outcomes remain explicit.
- Reconciliation corrects records through their owners.
- No cross-domain operation assumes atomic rollback.
- Historical decisions retain their original evidence and policy versions.

24. Unresolved Domain and Architecture Decisions

The following decision identifiers are referenced by the repository's architecture validation strategy and must remain distinct from the domain invariant identifiers.

They must not be silently removed or treated as resolved by the presence of a proposed concept.

ID| Subject| Current constraint
"DM-004"| Communication model| Do not assume a messaging or real-time architecture
"DM-005"| Evidence retention| Do not finalize evidence retention, deletion, or legal-hold policy
"DM-008"| Dependency enforcement| Do not claim an approved enforcement tool
"DM-009"| Aggregate and schema ownership| Treat listed aggregates and schemas as candidates
"DM-010"| Event delivery mechanism| Do not assume a broker or transport; the approved outbox pattern does not select either
"SD-006"| Initial jurisdiction| Legal interpretation and jurisdiction-specific obligations remain open
"SD-010"| Evidence retention| Retention decision remains open and is referenced by the validation strategy

24.1 Additional open questions

The following areas require further domain or architecture decisions:

1. Approved R1 disciplines and their initial competency frameworks.
2. Assessor qualification requirements and authorization boundaries.
3. Enrollment transitions, prerequisites, and completion criteria.
4. Educational framework governance and version retirement.
5. Community membership lifecycle and moderation authority.
6. Communication capabilities and the boundary between notifications, discussions, and messaging.
7. Future economic participation workflows and their eligibility rules.
8. Reporting requirements, data sources, and disclosure policies.
9. The complete permission matrix and policy evaluation rules.
10. Event schemas, compatibility rules, and workflow policies.
11. Privacy request intake ownership and cross-domain coordination.
12. Retention classes, deletion, anonymization, and legal holds.
13. Automated dependency enforcement and architecture tests.
14. The exact mechanism for Identity and Access to validate organization references without depending on Organizations.
15. The approved Business-to-Business dependency register.
16. Whether Discovery's consumption of Business-owned events complies with ADR-P02.
17. The selected event transport and delivery implementation.
18. The relationship between the proposed aggregate candidates and final schema ownership.

25. Validation Requirements

Domain-model validation follows system architecture §19 and the architecture validation strategy.

25.1 Domain ownership validation

Verify that:

- Every authoritative record has one owner.
- No domain writes another domain's private persistence.
- Domain responsibilities agree with the ownership register.
- Professional Development does not own economic opportunity records.
- Identity and Access owns organization memberships.
- Community owns community memberships.
- Assessment owns evidence eligibility and competency decisions.
- Media owns file identity and lifecycle.
- Credentials consumes versioned Assessment decisions.

25.2 Dependency validation

Verify that:

- Platform modules do not depend on Business implementations.
- Business-to-Business dependencies are explicitly approved.
- Every cross-domain interaction has a public contract.
- No circular dependencies exist.
- Governance uses target-domain decision contracts.
- Workflow Coordination uses participant contracts.
- Discovery event integration follows an approved dependency boundary.
- Organization membership integration does not introduce an Identity and Access dependency on Organizations implementation details.

25.3 Consistency validation

Verify that:

- Required audit and outbox records participate in their protected local transaction.
- Command idempotency prevents duplicate execution.
- Consumer receipts prevent duplicate business effects.
- Event schema and aggregate versions remain distinct.
- Unknown outcomes are reconciled before unsafe retries.
- Compensation is participant-owned.
- File restoration does not automatically restore evidence, competency, or credential decisions.

25.4 Product scope validation

Verify that:

- R1 capabilities trace to accepted product requirements.
- Deferred requirements remain excluded.
- Credential issuance is not accidentally authorized.
- Formal assessment appeals and reassessment remain deferred.
- Opportunity applications and employer selection remain deferred.
- Mentorship and professional networking remain deferred.
- Collaborative workspaces, research communities, and events remain deferred.
- Advanced recommendations remain deferred.
- No payment, escrow, payout, or settlement capability is implied.

25.5 Validation evidence

Each finding must identify:

- Domain or module.
- Invariant, requirement, or decision.
- Source document and section.
- Validation method.
- Evidence.
- Impact.
- Disposition.
- Any approved waiver.

A documented invariant is not evidence of implementation compliance. Human review remains required.

26. Decision and Documentation Authority

This document is subordinate to approved architectural decisions and accepted product scope.

Changes to domain ownership, dependency direction, consistency guarantees, evidence lifecycle, authorization, privacy, or cross-domain contracts require the applicable architectural review.

Changes to release capabilities require product approval.

The following documents must remain aligned:

- "docs/architecture/domain-model.md"
- "docs/architecture/system-architecture.md"
- "docs/product/scope.md"
- "docs/product/product-requirements.md"
- "docs/engineering/architecture-validation-and-foundational-tests.md"
- "docs/decisions/README.md"
- Individual approved ADR records

The approved ADR records must be restored to the repository so that their decisions, rationale, consequences, and approval status are independently inspectable.

This document does not restore those records or change their approval status.

27. References

Repository documents

- "EngHub repository" (https://github.com/hetfs/enghub)
- "Product scope" (https://github.com/hetfs/enghub/blob/main/docs/product/scope.md)
- "System architecture" (https://github.com/hetfs/enghub/blob/main/docs/architecture/system-architecture.md)
- "Architecture validation and foundational tests" (https://github.com/hetfs/enghub/blob/main/docs/engineering/architecture-validation-and-foundational-tests.md)
- "docs/product/product-requirements.md"
- "docs/engineering/engineering-standards.md"
- "docs/engineering/technology-stack.md"
- "docs/engineering/repository-structure-and-tooling.md"
- "docs/decisions/README.md"
- Individual ADR records under "docs/decisions/"

External standards

- "Open Badges 3.0" (https://www.imsglobal.org/spec/ob/v3p0/)
- "W3C Verifiable Credentials Data Model 2.0" (https://www.w3.org/TR/vc-data-model-2.0/)

These standards are references for future evaluation. Their inclusion does not constitute a technology or interoperability decision.

28. Document Control

Field| Value
Document| EngHub Domain Model
Version| 1.4.1
Previous version| 1.4.0
Status| Draft for review; approval pending
Owner| EngHub Architecture Team
Approval authority| Project owner
Last updated| 2026-12-26

Change summary

Version 1.4.1 introduces the following corrections:

1. Clarifies the difference between approved dependency direction and candidate Business-to-Business relationships.
2. Corrects the relationship diagram so that solid arrows represent permitted dependency direction and dashed arrows represent proposed or unresolved relationships.
3. Clarifies that Identity and Access stores organization identifiers as references and must not depend on Organizations implementation details.
4. Establishes Economic Participation as the authoritative owner of economic opportunity records.
5. Separates Professional Development profile and portfolio ownership from opportunity ownership.
6. Clarifies that Discovery's consumption of Business-owned facts remains unresolved and is not approved by this document.
7. Aligns the transactional outbox description with the approved pattern while retaining the event transport mechanism as unresolved.
8. Separates workflow-instance lifecycle states from participant-operation statuses.
9. Marks reassessment and credential concepts as future or deferred where they exceed R1 scope.
10. Adds domain invariants "DM-INV-027" through "DM-INV-030".
11. Retains the unresolved "DM-*" and "SD-*" decision identifiers.
12. Clarifies the missing ADR repository records without changing the approval status of the decisions.

Approval status: Pending project owner review.

Implementation status: This document defines a proposed domain baseline. It does not establish that any implementation, automated architecture test, or release capability has passed validation.
