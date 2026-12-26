EngHub Domain Model

Document status: Draft for review
Document version: 1.0.0
Document owner: EngHub Architecture Team
Document type: Domain architecture
Repository: "hetfs/enghub"
Target path: "docs/architecture/domain-model.md"
Last updated: 2026-12-26
Approval status: Pending

---

1. Introduction

1.1 Purpose

This document defines the proposed domain model for EngHub.

It translates the system architecture into a more detailed description of the business domains, their responsibilities, core concepts, data ownership, consistency boundaries, and interactions.

It establishes:

- Domain boundaries and ownership.
- Core domain concepts and relationships.
- Aggregate and entity responsibilities.
- Domain invariants and lifecycle rules.
- Cross-domain references and integration contracts.
- Domain events and workflow coordination.
- Data ownership and consistency constraints.
- Domain-specific authorization requirements.

This document describes the logical domain model. It does not prescribe a final database schema, programming language, framework, or deployment structure.

1.2 Relationship to other documents

Document| Responsibility
"docs/product/product-vision.md"| Product direction, pillars, and long-term goals.
"docs/product/product-requirements.md"| Functional and non-functional requirements.
"docs/product/scope.md"| Initial release boundaries and exclusions.
"docs/architecture/system-architecture.md"| System structure, architectural principles, and domain responsibilities.
"docs/architecture/domain-model.md"| Domain concepts, ownership, invariants, and interactions.
Architecture Decision Records| Decisions affecting implementation and architecture.

The domain model must remain consistent with approved product requirements and scope.

1.3 Modeling approach

EngHub uses domain-driven design principles to establish explicit business boundaries.

The initial implementation follows a modular monolith architecture.

The model distinguishes:

- Domain: A business capability with its own language and responsibilities.
- Bounded context: A boundary within which domain concepts have consistent meanings.
- Module: An implementation unit responsible for a bounded capability.
- Entity: An object with a distinct identity and lifecycle.
- Value object: An immutable value defined by its attributes.
- Aggregate: A consistency boundary protecting business invariants.
- Domain event: A record of a meaningful state transition.
- Integration event: A published contract for another domain or system.

These concepts guide implementation but do not require a particular framework or ORM.

---

2. Domain Landscape

2.1 Core domains

EngHub is organized into the following logical domains.

Domain| Primary responsibility
Identity and Access| Accounts, authentication, sessions, and authorization infrastructure.
Organizations| Organizational identity, membership, and administration.
Taxonomy and Competencies| Classification, competency frameworks, and learning outcomes.
Education and Content| Educational content, ownership, governance, and publication.
Learning Delivery| Enrollment, learning access, activities, and progress.
Assessment and Verification| Assessment, evidence evaluation, and competency verification.
Credentials| Credential issuance, lifecycle, and verification.
Professional Development| Professional identity, portfolios, mentorship, and career development.
Economic Participation| Opportunity publication and economic participation workflows.
Community and Knowledge| Communities, discussions, collaboration, and knowledge contributions.
Discovery and Search| Unified discovery and search projections.
Notifications| Notification preferences and delivery.
Administration and Governance| Platform policies, administrative workflows, and governance.
Audit and Reporting| Audit records and authorized reporting.
Media and Files| File metadata, storage references, and controlled access.

2.2 Domain relationships

The domains collaborate through explicit contracts.

flowchart TB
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

    Identity --> Organizations
    Organizations --> Education
    Taxonomy --> Education
    Education --> Learning
    Learning --> Assessment
    Taxonomy --> Assessment
    Assessment --> Credentials

    Assessment --> Professional
    Credentials --> Professional
    Professional --> Economic
    Organizations --> Economic

    Identity --> Community
    Organizations --> Community
    Community --> Professional

    Education --> Discovery
    Learning --> Discovery
    Professional --> Discovery
    Economic --> Discovery
    Community --> Discovery

    Identity --> Notifications
    Learning --> Notifications
    Assessment --> Notifications
    Economic --> Notifications
    Community --> Notifications

    Governance --> Education
    Governance --> Community
    Governance --> Economic

    Media --> Education
    Media --> Assessment
    Media --> Professional
    Media --> Community

    Identity --> Audit
    Organizations --> Audit
    Assessment --> Audit
    Governance --> Audit

This diagram illustrates logical relationships. It does not establish direct database dependencies or mandatory synchronous calls.

2.3 Ownership principle

Each domain owns its authoritative records and business invariants.

Other domains may:

- Reference public identifiers.
- Consume published integration events.
- Request operations through public application interfaces.
- Maintain derived projections for their own use.

Other domains must not directly modify another domain's authoritative records.

---

3. Identity and Access Domain

3.1 Purpose

The Identity and Access domain establishes account identity, authentication, session management, and shared authorization infrastructure.

3.2 Core concepts

Concept| Responsibility
UserAccount| Represents an account registered with EngHub.
AuthenticationIdentity| Represents a local or federated authentication identity.
Session| Represents an authenticated interaction context.
Role| Defines a named set of permissions.
Permission| Represents an allowed operation.
Policy| Defines authorization conditions.
RoleAssignment| Connects a principal to a role within a defined scope.
SecurityEvent| Records a security-relevant occurrence.

3.3 Ownership boundaries

Identity and Access owns:

- Account identity and lifecycle.
- Authentication credentials and references.
- Session lifecycle.
- Account security settings.
- Shared role and permission infrastructure.
- Authorization policy evaluation interfaces.

Organizations own organizational membership and organization-specific role assignments.

Product domains define resource-specific authorization requirements.

Professional profiles are not authentication accounts.

3.4 Invariants

- An account has a stable identifier.
- Authentication credentials must not be exposed through public application interfaces.
- A revoked session cannot authorize subsequent protected operations.
- Role assignments must have an explicit scope.
- A role does not automatically establish professional qualification or subject-matter expertise.
- Authorization must be evaluated at the protected operation, not only in the user interface.

3.5 Important events

- "UserAccountRegistered"
- "UserAccountActivated"
- "UserAccountSuspended"
- "UserAccountDeactivated"
- "SessionRevoked"
- "AuthenticationIdentityLinked"
- "RoleAssignmentChanged"

---

4. Organizations Domain

4.1 Purpose

The Organizations domain represents institutions, companies, professional associations, and other organizational participants.

4.2 Core concepts

Concept| Responsibility
Organization| Represents an organizational participant.
OrganizationProfile| Stores public and administrative organization information.
Membership| Represents an individual's relationship with an organization.
OrganizationRole| Defines an organizational responsibility.
Invitation| Represents a pending membership invitation.
VerificationRecord| Records an organization's verification process.

4.3 Ownership boundaries

Organizations owns:

- Organizational records.
- Organization profiles.
- Membership lifecycle.
- Invitations.
- Organization-level roles.
- Organization verification records.

The domain that owns a resource remains responsible for that resource's lifecycle.

4.4 Invariants

- Every organization has a stable identifier.
- Membership must reference an existing organization and account.
- Membership status must be explicit.
- Organization membership does not automatically grant access to every organizational resource.
- Verification status must distinguish unverified, pending, verified, rejected, and expired states where applicable.
- Deactivation must not silently erase historical ownership or audit information.

4.5 Important events

- "OrganizationRegistered"
- "OrganizationActivated"
- "OrganizationMembershipCreated"
- "OrganizationMembershipRevoked"
- "OrganizationRoleChanged"
- "OrganizationVerificationCompleted"

---

5. Taxonomy and Competencies Domain

5.1 Purpose

This domain provides governed classification and reusable competency definitions across engineering, technology, and applied disciplines.

5.2 Core concepts

Concept| Responsibility
Discipline| Represents a broad engineering or technology field.
SubjectArea| Represents a specialization within a discipline.
Topic| Represents a classified area of knowledge.
Concept| Represents a specific knowledge concept.
Capability| Represents a broad ability or functional capacity.
Competency| Defines a demonstrable capability.
CompetencyFramework| Groups related competency definitions.
LearningOutcome| Describes an expected learning result.
TaxonomyVersion| Identifies a governed classification version.
FrameworkVersion| Identifies a competency framework version.

5.3 Classification hierarchy

Discipline
└── Subject Area
    └── Topic
        └── Concept

Competency frameworks are related to the classification hierarchy but remain separate domain structures.

5.4 Ownership boundaries

Taxonomy and Competencies owns:

- Canonical classification identifiers.
- Discipline and subject-area definitions.
- Competency framework definitions.
- Competency and capability definitions.
- Learning outcome definitions.
- Version history and mappings.

Education and Assessment reference these definitions without independently changing them.

5.5 Invariants

- Canonical identifiers must remain stable.
- Published framework versions must be immutable.
- Historical records must reference the framework version used at the time.
- Changes to competency definitions must preserve historical interpretation.
- A taxonomy classification does not independently prove competency.
- Cross-disciplinary mappings must be explicit and governed.

5.6 Important events

- "DisciplinePublished"
- "TaxonomyVersionPublished"
- "CompetencyFrameworkPublished"
- "CompetencyDefinitionUpdated"
- "LearningOutcomePublished"

---

6. Education and Content Domain

6.1 Purpose

Education and Content owns educational definitions, content authoring, governance, publication, and provider-managed educational catalogs.

6.2 Core concepts

Concept| Responsibility
EducationalProvider| Represents an approved content provider.
Catalog| Represents a provider-managed educational catalog.
CatalogEntry| Represents a discoverable educational resource.
Course| Defines a structured educational experience.
CourseVersion| Identifies a published course version.
Module| Groups related course content.
Lesson| Defines an instructional unit.
LearningResource| Represents an educational resource.
LearningActivity| Defines a practical or instructional activity.
LearningPath| Defines an ordered or conditional learning sequence.
ContentReview| Records a content review.
PublicationRecord| Records publication approval and status.

6.3 Educational structure

Course
└── Course Version
    └── Module
        └── Lesson
            ├── Learning Resource
            ├── Learning Activity
            └── Knowledge Check

A learning path may reference multiple reusable educational resources, including courses, activities, laboratories, projects, and assessments.

6.4 Ownership boundaries

Education and Content owns:

- Educational content definitions.
- Content authoring and revision.
- Provider-managed catalogs.
- Content ownership and licensing metadata.
- Review and approval workflows.
- Publication records.
- Published content versions.

Learning Delivery owns learner enrollment and progress.

Assessment owns assessment evaluation and competency decisions.

6.5 Invariants

- Published content versions are immutable.
- Approval applies to a specific content version.
- Content ownership and publication authority are distinct.
- A provider must have the required authority to publish its resources.
- Content must retain relevant licensing and attribution information.
- Historical learner records must reference the exact content version used.
- A catalog entry is not the authoritative content record.

6.6 Important events

- "CourseCreated"
- "CourseSubmittedForReview"
- "CourseApproved"
- "CourseRejected"
- "CourseVersionPublished"
- "CourseArchived"
- "CatalogEntryPublished"
- "CatalogEntryWithdrawn"

---

7. Learning Delivery Domain

7.1 Purpose

Learning Delivery manages participation in educational experiences.

It separates educational definitions from the learner's actual participation and progress.

7.2 Core concepts

Concept| Responsibility
Enrollment| Represents a learner's participation in an offering.
LearningOffering| Represents an available delivery instance.
LearningAccess| Represents the learner's entitlement to access learning resources.
LearningPathInstance| Represents a learner's execution of a learning path.
ActivityAttempt| Records participation in an activity.
ProgressRecord| Records learner progress.
CompletionRecord| Records completion against defined criteria.
LearningTeam| Represents a team participating in a learning experience.

7.3 Enrollment models

Enrollment may support:

- Self-enrollment.
- Assigned enrollment.
- Approval-based enrollment.
- Application-based enrollment.
- Invitation-based enrollment.
- Team enrollment.

Enrollment and access entitlement are separate concepts.

7.4 Invariants

- Enrollment references a valid learning offering and learner.
- Enrollment status must be explicit.
- Progress must reference the relevant content and offering versions.
- Duplicate enrollment requests must not create duplicate active records.
- Completion must be determined by defined completion criteria.
- Course completion does not establish independently verified competency.
- Access revocation must not silently erase historical learning records.

7.5 Important events

- "LearnerEnrolled"
- "EnrollmentApproved"
- "EnrollmentRejected"
- "LearningAccessGranted"
- "LearningAccessRevoked"
- "ActivityAttemptSubmitted"
- "LearningProgressUpdated"
- "LearningCompleted"

---

8. Assessment and Verification Domain

8.1 Purpose

Assessment and Verification evaluates submitted work and evidence, then records decisions about demonstrated competencies.

It is independent of the learning delivery lifecycle.

8.2 Core concepts

Concept| Responsibility
AssessmentDefinition| Defines an assessment.
AssessmentVersion| Identifies a version of an assessment.
AssessmentMethod| Defines the evaluation method.
Rubric| Defines evaluation criteria.
RubricVersion| Identifies the rubric version used.
Submission| Represents submitted assessment work.
EvidenceRecord| Represents evidence supporting an evaluation.
CompetencyClaim| Represents a claim that a competency has been demonstrated.
Evaluation| Records an assessment or evidence evaluation.
AssessorAuthorization| Defines an assessor's approved scope.
VerificationDecision| Records a competency verification decision.
ReassessmentRecord| Records a subsequent evaluation.

8.3 Verification lifecycle

Competency Claim
      |
      v
Evidence Collection
      |
      v
Evidence Submission
      |
      v
Requirements Review
      |
      v
Qualified Evaluation
      |
      v
Verification Decision
      |
      v
Competency Record
      |
      v
Credential Eligibility

8.4 Verification states

The proposed lifecycle includes:

- Pending.
- Under Review.
- Additional Evidence Required.
- Verified.
- Not Verified.
- Expired.
- Revoked.
- Superseded.

Every transition must have an authorized actor and a documented reason where required.

8.5 Evidence model

Evidence must preserve:

- Evidence identifier.
- Owner or submitting party.
- Evidence type.
- Source and provenance.
- Submission timestamp.
- Relevant artifact references.
- Content version or integrity metadata.
- Associated competency claim.
- Evaluation context.
- Review and decision history.

A file hash can detect changes to content. It does not establish authorship, authenticity, or competency.

8.6 Invariants

- Assessment definitions and rubrics must be versioned.
- Historical evaluations must reference the exact versions used.
- An assessor must hold authorization for the relevant assessment scope.
- A role assignment alone does not establish assessor qualification.
- Evidence and submitted artifacts are distinct concepts.
- A verification decision must retain its supporting evaluation history.
- Revocation and supersession must preserve historical records.
- A course completion record must not automatically become a verified competency record.

8.7 Important events

- "AssessmentPublished"
- "AssessmentSubmissionReceived"
- "EvidenceSubmitted"
- "EvidenceReviewed"
- "AdditionalEvidenceRequested"
- "CompetencyVerified"
- "CompetencyNotVerified"
- "VerificationRevoked"
- "VerificationExpired"

---

9. Credentials Domain

9.1 Purpose

Credentials manages the issuance, lifecycle, and controlled verification of achievements and competency-related credentials.

9.2 Core concepts

Concept| Responsibility
CredentialDefinition| Defines a credential type.
Credential| Represents an issued credential.
CredentialSubject| Identifies the credential holder.
CredentialIssuer| Identifies the issuing authority.
CredentialEvidence| References supporting evidence where appropriate.
CredentialStatus| Represents the credential's lifecycle state.
VerificationEndpoint| Supports controlled public verification.
RevocationRecord| Records credential revocation.

9.3 Credential categories

Potential categories include:

- Course completion.
- Assessment achievement.
- Competency verification.
- Skills certificate.
- Project achievement.
- Program completion.
- External qualification record.

9.4 Invariants

- Issuance requires an authorized issuer.
- A credential must reference its issuance context.
- Credential status must be explicit.
- Revocation must preserve the original issuance record.
- Public verification must disclose only permitted information.
- Credential issuance must not imply recognition by an external licensing authority.
- Credential records must not expose private assessment evidence by default.

9.5 Interoperability

Potential standards include:

- "Open Badges 3.0" (https://www.imsglobal.org/spec/ob/v3p0/).
- "W3C Verifiable Credentials Data Model 2.0" (https://www.w3.org/TR/vc-data-model-2.0/).

The adoption and implementation of these standards require separate technical decisions.

9.6 Important events

- "CredentialIssued"
- "CredentialPublished"
- "CredentialVerified"
- "CredentialRevoked"
- "CredentialExpired"

---

10. Professional Development Domain

10.1 Purpose

Professional Development manages professional identity, portfolios, mentorship, career development, and professional relationships.

10.2 Core concepts

Concept| Responsibility
ProfessionalProfile| Represents an individual's professional identity.
ProfessionalExperience| Records professional or practical experience.
Portfolio| Organizes a person's work and achievements.
PortfolioEntry| References a work item or achievement.
ProfessionalRelationship| Represents an explicitly defined professional relationship.
MentorshipRelationship| Represents a developmental mentoring relationship.
CareerDevelopmentPlan| Records professional development goals.
ProfessionalRecognition| References recognized achievements or credentials.

10.3 Ownership boundaries

Professional Development owns professional profiles, portfolio organization, and developmental relationships.

Assessment owns verified competency decisions.

Credentials owns issued credentials.

Economic Participation owns commercial opportunity and engagement workflows.

10.4 Invariants

- A professional profile references an account but is not an authentication account.
- Profile visibility must be explicit.
- Portfolio entries must preserve ownership, attribution, and licensing restrictions.
- Team contributions must not be represented as individual ownership without permission.
- Mentorship requires consent and defined participation boundaries.
- Developmental mentorship must be distinguished from paid commercial services.
- External qualifications must not be represented as EngHub-verified competencies without appropriate verification.

10.5 Important events

- "ProfessionalProfileCreated"
- "ProfessionalProfileUpdated"
- "PortfolioEntryPublished"
- "MentorshipRequested"
- "MentorshipAccepted"
- "MentorshipEnded"
- "CareerDevelopmentPlanUpdated"

---

11. Economic Participation Domain

11.1 Purpose

Economic Participation manages the discovery and publication of opportunities through which individuals and organizations can create or exchange economic value.

11.2 Core concepts

Concept| Responsibility
Opportunity| Represents an economic opportunity.
OpportunityCategory| Classifies an opportunity.
OpportunityPublisher| Identifies the publishing party.
OpportunityRequirement| Records publisher-declared requirements.
OpportunityTerms| Records stated conditions and terms.
OpportunityStatus| Represents publication and availability status.
OpportunityApplication| Represents an application where supported.
Engagement| Represents an agreed commercial or professional engagement where supported.

11.3 Opportunity categories

- Employment.
- Internship and apprenticeship.
- Freelance and professional services.
- Knowledge products and educational services.
- Paid mentorship and advisory services.
- Research funding and sponsored challenges.
- Entrepreneurship and product commercialization.

11.4 Ownership boundaries

Economic Participation owns opportunity records and commercial engagement workflows.

Professional Development owns professional identity and career development.

Organizations own organizational identity and membership.

11.5 Invariants

- Every opportunity has an identifiable publisher.
- Opportunity status must be explicit.
- Publisher-declared requirements must not be represented as independently verified eligibility.
- Opportunity terms must be visible before a user makes a consequential decision.
- Expired or withdrawn opportunities must not appear as active.
- Fraud reports and moderation actions must retain appropriate audit history.
- Commercial engagement must not be inferred from opportunity publication.

11.6 Initial-release boundary

The initial release should prioritize:

- Opportunity publication.
- Discovery and filtering.
- Publisher information.
- Transparent terms.
- Moderation and reporting.
- Availability and expiry management.

Applications, advanced matching, agreements, payment processing, escrow, payouts, and commercial dispute resolution remain subject to approved scope and separate architecture decisions.

11.7 Important events

- "OpportunityCreated"
- "OpportunitySubmittedForReview"
- "OpportunityPublished"
- "OpportunityUpdated"
- "OpportunityExpired"
- "OpportunityWithdrawn"
- "OpportunityReported"

---

12. Community and Knowledge Domain

12.1 Purpose

Community and Knowledge supports technical exchange, collaborative learning, problem-solving, and knowledge development.

It is an integrated EngHub capability rather than a standalone social network.

12.2 Core concepts

Concept| Responsibility
Community| Represents a governed community.
CommunityMembership| Represents participation in a community.
Discussion| Represents a topic of discussion.
Question| Represents a technical or educational question.
Answer| Represents a response to a question.
Comment| Represents a contextual contribution.
KnowledgeResource| Represents a reusable knowledge contribution.
Contribution| Records a user's contribution.
ModerationCase| Records a governance or moderation case.
CommunityEvent| Represents an organized event.

12.3 Relationship types

The domain must distinguish:

- Following.
- Connecting.
- Community membership.
- Mentorship.
- Collaboration.
- Organizational affiliation.

These relationships have different permissions and lifecycles.

12.4 Knowledge lifecycle

Contribution
    |
    v
Classification
    |
    v
Review
    |
    v
Publication
    |
    v
Discovery and Reuse
    |
    v
Maintenance

12.5 Invariants

- Contributions must retain authorship and attribution.
- Community visibility must be explicit.
- Moderation actions must be authorized and auditable.
- An accepted answer is not automatically a technically verified answer.
- Collaboration participation does not independently establish competency.
- Research contributions must preserve appropriate authorship, citation, provenance, and licensing information.
- Community membership does not imply unrestricted access to every resource.
- Intellectual property and confidentiality restrictions must be respected.

12.6 Important events

- "CommunityCreated"
- "CommunityMembershipChanged"
- "DiscussionPublished"
- "QuestionPublished"
- "AnswerSubmitted"
- "AnswerAccepted"
- "KnowledgeResourcePublished"
- "ModerationCaseOpened"
- "ModerationActionApplied"

---

13. Discovery and Search Domain

13.1 Purpose

Discovery and Search provides unified discovery across authorized EngHub resources.

13.2 Core concepts

Concept| Responsibility
SearchDocument| Represents a derived searchable resource.
SearchProjection| Represents a read-optimized view.
SearchIndexMetadata| Tracks indexing state and version.
SearchQuery| Represents a discovery request.
RelevanceConfiguration| Defines ranking and retrieval behavior.

13.3 Ownership boundaries

Discovery owns search projections, indexing metadata, and query orchestration.

The original resource remains authoritative in its owning domain.

13.4 Invariants

- Search indexes are derived data.
- Search must not become an authorization authority.
- Restricted resources must not be disclosed through search results.
- Resource access must be revalidated against the owning domain.
- Indexing must tolerate duplicate and out-of-order events.
- Deleted or withdrawn resources must be removed or made inaccessible.
- Search projections must be rebuildable from authoritative records and events.

13.5 Important events

- "SearchProjectionCreated"
- "SearchProjectionUpdated"
- "SearchProjectionRemoved"
- "SearchIndexRebuilt"

---

14. Notifications Domain

14.1 Purpose

Notifications manages user notification preferences, notification records, and delivery attempts.

14.2 Core concepts

Concept| Responsibility
Notification| Represents a user-facing notification.
NotificationPreference| Defines delivery preferences.
NotificationTemplate| Defines a notification format.
DeliveryAttempt| Records a delivery attempt.
NotificationChannel| Represents a delivery channel.

14.3 Invariants

- Notification delivery must respect user preferences and applicable policies.
- Delivery attempts must be traceable.
- Duplicate event processing must not create uncontrolled duplicate notifications.
- Sensitive content must not be disclosed through an inappropriate channel.
- Delivery failure must not silently erase the notification record.
- Notification content must not replace authoritative domain information.

14.4 Important events

- "NotificationCreated"
- "NotificationDeliveryRequested"
- "NotificationDelivered"
- "NotificationDeliveryFailed"
- "NotificationPreferenceChanged"

---

15. Administration and Governance Domain

15.1 Purpose

Administration and Governance manages platform-wide governance policies and administrative workflows.

15.2 Core concepts

Concept| Responsibility
GovernancePolicy| Defines a governed platform policy.
PolicyVersion| Identifies a specific policy version.
AdministrativeAction| Records an administrative operation.
ReviewAssignment| Assigns an authorized reviewer.
GovernanceCase| Represents a governance matter.
AppealRecord| Represents a formal appeal where supported.

15.3 Invariants

- Administrative actions require explicit authorization.
- Policy versions must preserve historical context.
- Review assignments must identify the applicable scope.
- Administrative actions must be auditable.
- Platform administration must not automatically grant domain expertise.
- Governance decisions must preserve relevant evidence and reasons.
- Appeals must follow the approved governance policy.

15.4 Important events

- "GovernancePolicyPublished"
- "ReviewAssigned"
- "GovernanceCaseOpened"
- "AdministrativeActionRecorded"
- "GovernanceDecisionIssued"

---

16. Audit and Reporting Domain

16.1 Purpose

Audit and Reporting provides traceable records of security-sensitive, governance-relevant, and operational events.

16.2 Core concepts

Concept| Responsibility
AuditEvent| Records a significant system or business action.
AuditActor| Identifies the actor responsible for an action.
AuditTarget| Identifies the affected resource.
AuditContext| Records relevant contextual information.
ReportDefinition| Defines an authorized report.
ReportExecution| Records report generation and access.

16.3 Invariants

- Audit records must identify the event, actor, target, and time where applicable.
- Audit history must not be silently overwritten.
- Sensitive information must not be unnecessarily copied into audit records.
- Access to audit records must be restricted.
- Reporting must respect data classification and authorization.
- Retention must follow approved policies and applicable obligations.

16.4 Important events

- "AuditEventRecorded"
- "ReportGenerated"
- "ReportAccessed"
- "AuditRetentionActionCompleted"

---

17. Media and Files Domain

17.1 Purpose

Media and Files manages file metadata, storage references, validation, and controlled file access.

17.2 Core concepts

Concept| Responsibility
FileRecord| Represents a file managed by EngHub.
FileMetadata| Stores descriptive and technical file information.
StorageReference| Identifies the underlying storage object.
FileValidation| Records file validation results.
FileAccessGrant| Represents authorized file access.
FileProcessingJob| Records asynchronous processing.

17.3 Invariants

- File metadata and storage references must have stable identifiers.
- File access must be authorized through the owning application boundary.
- Uploaded files must be validated before publication or controlled delivery.
- Untrusted files must not be treated as safe by default.
- File deletion must respect retention and legal-hold requirements.
- A storage reference must not expose private storage credentials.
- File integrity metadata does not establish authorship or ownership.

17.4 Important events

- "FileUploadRequested"
- "FileUploaded"
- "FileValidationCompleted"
- "FileQuarantined"
- "FilePublished"
- "FileAccessRevoked"
- "FileDeletionCompleted"

---

18. Cross-Domain Modeling Rules

18.1 Identifier ownership

Each domain generates and owns identifiers for its authoritative records.

Cross-domain references should use stable public identifiers.

A domain must not depend on another domain's private database identifiers or internal persistence representation.

18.2 Domain references

Examples:

Record| References
OrganizationMembership| UserAccount, Organization
Course| EducationalProvider, TaxonomyVersion
CourseVersion| Course, CompetencyFrameworkVersion
Enrollment| UserAccount, LearningOffering
AssessmentSubmission| AssessmentVersion, UserAccount
EvidenceRecord| UserAccount, CompetencyClaim
VerificationDecision| CompetencyClaim, AssessorAuthorization
Credential| CredentialSubject, CredentialIssuer
ProfessionalProfile| UserAccount
Opportunity| OpportunityPublisher
CommunityMembership| UserAccount, Community
SearchDocument| Authoritative resource identifier

These references do not transfer ownership.

18.3 Authorization context

Authorization decisions may require:

- Caller identity.
- Organization membership.
- Resource ownership.
- Resource visibility.
- Assigned roles.
- Resource attributes.
- Requested action.
- Relevant discipline or assessment scope.
- Current resource status.

Authorization must be evaluated using trusted server-side information.

18.4 Version references

Historical records must retain references to the exact versions used.

This applies to:

- Published courses.
- Learning paths.
- Competency frameworks.
- Assessments.
- Rubrics.
- Governance policies.
- Credentials and their definitions.

Published definitions must not be silently modified in place.

---

19. Domain Events and Integration

19.1 Event ownership

The domain that owns a state transition is responsible for publishing its corresponding domain or integration event.

Consumers must not assume that event delivery occurs exactly once.

19.2 Event design

An integration event should contain:

- Event identifier.
- Event type.
- Event schema version.
- Occurrence timestamp.
- Source domain.
- Aggregate or resource identifier.
- Correlation identifier.
- Relevant business data.
- Trace or causation metadata where appropriate.

Events must not expose unnecessary personal or confidential information.

19.3 Delivery requirements

Integration infrastructure must support:

- Durable event publication.
- Retry and recovery.
- Idempotent consumers.
- Duplicate detection.
- Dead-letter handling.
- Event schema evolution.
- Observability and correlation.

A transactional outbox is a proposed approach for reliable publication. Its implementation requires a separate architecture decision.

19.4 Event consumption

Consumers must:

1. Validate the event schema.
2. Verify the event's identity and source.
3. Check whether the event has already been processed.
4. Apply the required operation.
5. Record processing outcome.
6. Handle retryable and non-retryable failures appropriately.

---

20. Key Domain Workflows

20.1 Learning and competency verification

sequenceDiagram
    participant Learner
    participant Learning as Learning Delivery
    participant Education as Education and Content
    participant Assessment as Assessment and Verification
    participant Credentials

    Learner->>Learning: Enroll
    Learning->>Education: Resolve published content version
    Education-->>Learning: Content version reference
    Learner->>Learning: Complete learning activities
    Learning-->>Learner: Record progress

    Learner->>Assessment: Submit assessment and evidence
    Assessment->>Assessment: Validate evidence
    Assessment->>Assessment: Evaluate submission
    Assessment-->>Learner: Verification outcome

    opt Credential eligibility satisfied
        Assessment->>Credentials: Request credential issuance
        Credentials-->>Learner: Credential issued
    end

Course completion and competency verification remain separate outcomes.

20.2 Educational content publication

sequenceDiagram
    participant Provider
    participant Education as Education and Content
    participant Governance as Administration and Governance
    participant Discovery as Discovery and Search

    Provider->>Education: Create or update content
    Education->>Education: Validate ownership and metadata
    Education->>Governance: Request review
    Governance->>Governance: Evaluate governance requirements

    alt Approved
        Governance-->>Education: Approval for exact version
        Education->>Education: Publish immutable version
        Education->>Discovery: Publish catalog integration event
        Discovery->>Discovery: Update search projection
    else Rejected
        Governance-->>Education: Rejection with reasons
    end

20.3 Opportunity publication

sequenceDiagram
    participant Publisher
    participant Economic as Economic Participation
    participant Governance as Administration and Governance
    participant Discovery as Discovery and Search
    participant User

    Publisher->>Economic: Submit opportunity
    Economic->>Economic: Validate publisher and terms
    Economic->>Governance: Request moderation where required

    alt Approved
        Governance-->>Economic: Publication approval
        Economic->>Economic: Publish opportunity
        Economic->>Discovery: Publish integration event
        User->>Discovery: Search opportunities
        Discovery-->>User: Authorized results
    else Rejected
        Governance-->>Economic: Rejection with reasons
    end

These workflows are logical examples. Detailed application contracts and exception handling require separate design work.

---

21. Data and Consistency Boundaries

21.1 Aggregate boundaries

Aggregates should protect business invariants rather than mirror database tables or user-interface screens.

The proposed initial aggregate candidates include:

Domain| Aggregate candidate| Primary consistency responsibility
Identity| UserAccount| Account lifecycle and identity state.
Organizations| Organization| Organizational lifecycle.
Organizations| Membership| Membership state and transitions.
Taxonomy| CompetencyFramework| Framework version and publication rules.
Education| Course| Course definition and lifecycle.
Education| CourseVersion| Published content immutability.
Learning| Enrollment| Learner participation lifecycle.
Assessment| AssessmentDefinition| Assessment version and publication.
Assessment| VerificationDecision| Decision history and state transitions.
Credentials| Credential| Credential lifecycle and revocation.
Professional| ProfessionalProfile| Profile ownership and visibility.
Economic| Opportunity| Publication and availability lifecycle.
Community| Community| Community governance and lifecycle.
Notifications| Notification| Notification and delivery lifecycle.
Media| FileRecord| File validation and availability state.

These are modeling candidates, not final implementation commitments. Aggregate boundaries must be validated against transactional requirements and expected concurrency.

21.2 Transaction boundaries

A transaction should normally remain within one domain's aggregate or explicitly defined consistency boundary.

Cross-domain workflows should use application orchestration and reliable integration events rather than shared database transactions.

21.3 Eventual consistency

The following capabilities may use derived or eventually consistent data:

- Unified search.
- Reporting projections.
- Notification delivery.
- Catalog discovery projections.
- Analytics.
- External integration synchronization.

The owning domain remains authoritative.

21.4 Data lifecycle

Each domain must define:

- Creation and ownership.
- Modification and versioning.
- Visibility and access.
- Retention.
- Archival.
- Deletion.
- Legal holds where applicable.
- Audit requirements.

Evidence, credentials, educational records, and financial or commercial records may require different retention policies.

---

22. Security, Privacy, and Governance Constraints

22.1 Domain-level authorization

Every domain must enforce its own resource-level authorization requirements.

Shared authorization infrastructure provides policy evaluation capabilities but does not remove domain responsibility for defining access rules.

22.2 Sensitive data

Domains must classify information according to its sensitivity.

Examples include:

- Authentication and security information.
- Personal profile information.
- Private learning records.
- Assessment submissions.
- Competency evidence.
- Organizational records.
- Confidential research and project materials.
- Commercial opportunity information.
- Moderation and governance cases.

22.3 Data disclosure

Public visibility must be an explicit domain decision.

Private evidence, internal review records, confidential organizational data, and restricted community contributions must not become public through derived projections.

22.4 Intellectual property

Domains that handle educational content, portfolios, projects, research, or community contributions must preserve applicable ownership, attribution, license, and confidentiality constraints.

---

23. Open Domain Decisions

The following decisions remain unresolved.

ID| Decision| Affected domains
DM-001| Exact initial discipline and competency framework selection.| Taxonomy, Education, Assessment.
DM-002| Organization tenancy and resource isolation strategy.| Identity, Organizations, all resource-owning domains.
DM-003| Assessor qualification, authorization, and governance model.| Assessment, Governance.
DM-004| Communication model: asynchronous, integrated messaging, or hybrid.| Community, Notifications, Professional Development.
DM-005| Detailed evidence provenance and retention policy.| Assessment, Credentials, Media, Audit.
DM-006| Initial opportunity engagement lifecycle.| Economic Participation.
DM-007| Moderation authority and escalation model.| Community, Economic Participation, Governance.
DM-008| Domain module and package dependency enforcement.| All domains.
DM-009| Aggregate boundaries and database schema ownership.| All domains.
DM-010| Transactional outbox and background processing implementation.| All event-producing domains.
DM-011| Initial credential interoperability requirements.| Credentials, Assessment.
DM-012| File validation, scanning, and quarantine workflow.| Media, Education, Assessment, Community.

Unresolved decisions must remain explicit. They must not be silently converted into implementation assumptions.

---

24. Domain Modeling Validation

The domain model is ready for approval when:

- Every domain has a clear responsibility.
- Authoritative data ownership is explicit.
- Cross-domain references use stable public identifiers.
- Domain invariants are documented.
- Aggregate boundaries are sufficiently clear for implementation design.
- Historical version references are preserved.
- Authorization responsibilities are defined.
- Cross-domain interactions use explicit contracts.
- Event publication and consumption rules are understood.
- Sensitive data and intellectual property boundaries are addressed.
- Open decisions have owners and resolution plans.
- The model is consistent with approved product scope.

---

25. Implementation Readiness Gate

A domain may proceed to detailed module design when:

1. Its product requirements are accepted.
2. Its initial-release scope is approved.
3. Its ownership boundary is agreed.
4. Its core entities and value objects are identified.
5. Its invariants and lifecycle transitions are documented.
6. Its aggregate and transaction boundaries are reviewed.
7. Its authorization and data classification requirements are defined.
8. Its public interfaces and integration contracts are documented.
9. Its negative and regression test scenarios are identified.
10. Its unresolved decisions are tracked.

A completed domain model does not independently authorize implementation.

---

26. References

- "EngHub repository" (https://github.com/hetfs/enghub)
- "../../README.md"
- "../product/product-vision.md"
- "../product/product-requirements.md"
- "../product/scope.md"
- "./system-architecture.md"
- "Open Badges 3.0" (https://www.imsglobal.org/spec/ob/v3p0/)
- "W3C Verifiable Credentials Data Model 2.0" (https://www.w3.org/TR/vc-data-model-2.0/)

---

27. Document Control

Attribute| Value
Document owner| EngHub Architecture Team
Document status| Draft for review
Document version| 1.0.0
Approval authority| Project owner
Approval status| Pending
Last updated| 2026-12-26

Change history

Version| Change
1.0.0| Initial domain model covering domain ownership, core concepts, invariants, events, workflows, consistency boundaries, and open decisions.

End of document.
