# EngHub Domain Model

| Field | Value |
|---|---|
| Version | 1.5.0 |
| Status | Draft for review; approval pending |
| Owner | EngHub Architecture Team |
| Approval authority | Project owner |

## 1. Purpose and Authority

Defines domain ownership, concepts, lifecycles, invariants and candidate events for the modular monolith. It does not authorize product scope, implementation schemas, infrastructure or deployment.

This model is subordinate to approved ADRs and accepted [product scope](../product/scope.md). Structure, transactions, events and security follow [System Architecture](system-architecture.md).

**Unresolved:** ADR-P01 to ADR-P26 are referenced as approved, but their records are not in the repository.

**Terms:** aggregates, schemas, events and new state vocabularies are candidates until approved. Cross-domain references use stable public identifiers.

## 2. Ownership

Each authoritative record has one owner.

| Domain | Class | Owns |
|---|---|---|
| Identity and Access | Platform | Accounts, identities, sessions, organization memberships, invitations, roles, authorization relationships |
| Media | Platform | Assets, immutable file versions, storage references, scans, availability, file lifecycle |
| Audit | Platform | Accountability records |
| Notifications | Platform | Requests, preferences, templates, delivery attempts and outcomes |
| Discovery | Platform | Search projections and indexes |
| Organizations | Business | Organization identity, profiles, classification, status, relationships, verification state |
| Education | Business | Providers, catalogs, content, courses, paths, classification, outcomes, competency frameworks |
| Learning | Business | Offerings, enrollment, access, activity attempts, progress, teams, completion |
| Assessment | Business | Definitions, submissions, evidence references and eligibility, evaluations, competency decisions |
| Credentials | Business | Definitions, eligibility, credentials, verification, revocation |
| Professional Development | Business | Profiles, experience, education history, portfolios |
| Economic Participation | Business | Opportunities and their publication lifecycle |
| Community | Business | Communities, community memberships, discussions, contributions, moderation |
| Governance | Governance | Formal cases, decisions, authority, rationale |
| Workflow Coordination | Coordination | Workflow instances, invocations, retries, compensation tracking, escalation |

Reporting is a cross-domain read capability, not a domain.

## 3. Dependencies

### 3.1 Rules

- Business modules may use Platform public contracts, as may Governance and Workflow Coordination.
- Platform modules never depend on Business implementations.
- Circular dependencies and access to another module's persistence are prohibited.
- Infrastructure does not own business rules.

Solid arrows are permitted; dashed arrows need approval.

```mermaid
flowchart TB
    Business["Business modules"] --> Platform["Platform modules"]
    Control["Governance and Workflow Coordination"] --> Platform
    Control -.->|"target-domain contracts"| Business
    Business -.->|"published facts to Discovery (unresolved)"| Platform
```

### 3.2 Candidate Business dependencies

| Consumer | Provider | Purpose |
|---|---|---|
| Education | Organizations | Provider organization reference |
| Learning | Education | Courses, content, paths, frameworks |
| Assessment | Education | Competency definitions, outcomes |
| Assessment | Learning | Activity context |
| Credentials | Assessment | Versioned competency decisions |
| Professional Development | Assessment | Competency references |
| Professional Development | Credentials | Credential references |
| Economic Participation | Professional Development | Authorized profile references |

Each needs a business reason, public contract, authorization and disclosure rules, versioning, failure and idempotency behaviour, and recorded approval.

Professional Development must not depend on Economic Participation.

## 4. Shared Rules

- Historical records keep the definitions, policies, evidence and versions used.
- State transitions define owner, authority, preconditions, effects and history.
- Projections record source, source version and provenance, and never replace source records.
- Availability, visibility, eligibility, authorization and verification are distinct.
- A role assignment does not prove professional qualification.
- A user claim is not verified by being stored.

## 5. Domains

### 5.1 Identity and Access

**Aggregates:** UserAccount, AuthenticationIdentity, Session, RoleAssignment, OrganizationMembership, OrganizationInvitation, AuthorizationPolicy.

**Concepts:** AuthenticationCredentialReference, Role, Permission, AuthorizationRelationship, SecurityEvent.

**Organization references**

1. An authorized application workflow gets the organization ID from the Organizations contract.
2. It passes the ID to the membership contract.
3. Identity and Access validates account, role, authorization and membership rules.
4. Organizations initiates lifecycle-driven membership changes through an explicit contract.

**Rules**

- Lifecycle states follow System Architecture §12.
- Identity and Access never queries or depends on Organizations internals.
- An invitation, email address or domain alone creates no membership.
- Membership grants no blanket access and keeps authorization history.
- Suspended or deactivated accounts and revoked sessions authorize nothing new.
- Credential secrets are never exposed.

**Events:** UserAccountRegistered, UserAccountVerificationStarted, UserAccountActivated, UserAccountSuspended, UserAccountDeactivated, AuthenticationIdentityLinked, AuthenticationIdentityUnlinked, SessionCreated, SessionRevoked, RoleAssignmentCreated, RoleAssignmentChanged, RoleAssignmentRevoked, OrganizationInvitationIssued, OrganizationInvitationAccepted, OrganizationInvitationExpired, OrganizationMembershipActivated, OrganizationMembershipSuspended, OrganizationMembershipRevoked, AuthorizationRelationshipChanged, AuthorizationPolicyChanged.

### 5.2 Organizations

**Aggregates:** Organization, OrganizationProfile, OrganizationRelationship.

**Concepts:** OrganizationClassification, OrganizationStatus, OrganizationVerificationState, OrganizationHistory.

**States (System Architecture §12):** Draft, Submitted, UnderReview, Verified, Rejected, Suspended, Deactivated.

**Rules**

- Classification is not verification; verification is not activation.
- Verification needs authority and evidence. It is deferred (FR-ORG-006).
- Profile changes do not create a new identity.
- Deactivation keeps ownership and audit history.
- Status changes may require membership and authorization reevaluation.

**Events:** OrganizationCreated, OrganizationSubmitted, OrganizationUnderReview, OrganizationVerified, OrganizationRejected, OrganizationSuspended, OrganizationDeactivated, OrganizationProfileUpdated, OrganizationClassificationChanged.

### 5.3 Education

**Aggregates:** EducationalProvider, Catalog, Course, CourseVersion, LearningPath, ContentReview, PublicationRecord.

**Concepts:** CatalogEntry, Discipline, SubjectArea, Topic, Concept, CompetencyFramework, CompetencyFrameworkVersion, CompetencyDefinition, CompetencyDefinitionVersion, LearningOutcome, Module, Lesson, LearningResource, LearningActivityDefinition, ContentLicense, ContentAttribution, PrerequisiteRelationship.

**Structure**

- Classification: Discipline → Subject Area → Topic → Concept (many-to-many where allowed).
- Content: Course → Course Version → Module → Lesson → resources, activities, knowledge checks.

**Rules**

- Published versions are immutable; approval applies to one version.
- Publication requires authority and review. Provider restrictions follow System Architecture §3.1.
- Content ownership differs from publication authority.
- Licensing and attribution are retained.
- A catalog entry is not the authoritative content.
- A competency definition awards nothing.
- There is no separate Taxonomy and Competencies module.

**Events:** EducationalProviderRegistered, CatalogCreated, CatalogEntryPublished, CatalogEntryWithdrawn, CourseCreated, CourseSubmittedForReview, CourseApproved, CourseRejected, CourseVersionPublished, CourseVersionArchived, LearningPathPublished, LearningOutcomePublished, CompetencyFrameworkPublished, CompetencyFrameworkVersionPublished, CompetencyDefinitionPublished, ContentLicenseChanged, ContentAccessRevoked.

### 5.4 Learning

**Aggregates:** LearningOffering, Enrollment, LearningPathInstance, ActivityAttempt, ProgressRecord, CompletionRecord, LearningTeam.

**Concepts:** LearningAccessGrant, LearningSchedule, LearningParticipation, LearningActivityInstance.

**Enrollment models (subject to approval):** self, assigned, approval, application, invitation, team.

**States:** Requested, PendingApproval, Active, Suspended, Completed, Cancelled, Rejected. Each model defines its transitions.

**Rules**

- Enrollment and access are separate; duplicate requests create one active enrollment.
- Records keep the content, offering and path versions used.
- Completion does not prove competency; verification goes through Assessment.
- Learning owns activity attempts, not assessment submissions.
- Access revocation keeps history; teams enforce membership and authorization.

**Events:** LearningOfferingPublished, LearnerEnrollmentRequested, LearnerEnrolled, EnrollmentApproved, EnrollmentRejected, EnrollmentSuspended, EnrollmentCancelled, LearningAccessGranted, LearningAccessRevoked, ActivityAttemptStarted, ActivityAttemptSubmitted, LearningProgressUpdated, LearningPathStarted, LearningPathCompleted, LearningCompleted.

### 5.5 Assessment

**Aggregates:** AssessmentDefinition, AssessmentVersion, AssessmentSubmission, EvidenceReference, Evaluation, CompetencyDecision, AssessmentReview.

**Concepts:** AssessmentMethod, Rubric, RubricVersion, EvidenceEligibility, CompetencyClaim, AssessorAuthorization, ReassessmentRecord (deferred, FR-ASM-012).

**Separate lifecycles**

| Subject | States |
|---|---|
| Submission | Draft, Submitted, UnderReview, AdditionalInformationRequired, Evaluated, Accepted, Rejected, Withdrawn |
| Evidence eligibility | Eligible, Pending, Invalidated, Unavailable, UnderReview |
| Competency | Pending, Awarded, UnderReview, Suspended, Invalidated, Expired |

**Evidence identity (System Architecture §9.1):** Media owns mediaAssetId and fileVersionId. Assessment owns evidenceReferenceId, one per assessment context.

**Decision records**

- Evidence: the three IDs, observed Media status and version, context, authority, policy version, timestamp, history.
- Competency: definition and framework version, evaluation result, evidence references, decision ID and version, authority, policy version, timestamp, history.

**Rules**

- Availability is not eligibility; unknown or stale status confirms nothing.
- Replacing a file never changes an existing evidence reference.
- Assessor authorization is scoped by discipline, assessment type and authority.
- Evidence invalidation, assessment review and competency invalidation are separate transitions.
- Restoring a file requires reevaluation.
- Competency transitions are policy-driven, with no universal expiry.

**Events:** AssessmentPublished, AssessmentSubmissionReceived, AssessmentSubmissionWithdrawn, EvidenceReferenceCreated, EvidenceEligibilityChanged, EvidenceInvalidated, EvidenceReviewStarted, AssessmentReviewStarted, AssessmentEvaluated, AssessmentDecisionRecorded, CompetencyAwarded, CompetencyReviewStarted, CompetencySuspended, CompetencyInvalidated, CompetencyExpired, CompetencyRestored.

### 5.6 Credentials

Issuance is not authorized for R1.

**Aggregates (future):** CredentialDefinition, Credential, CredentialVerificationRequest, RevocationRecord.

**Concepts:** CredentialSubject, CredentialIssuer, CredentialEvidenceReference, CredentialDependency, CredentialStatus, CredentialPolicyVersion.

**Dependency states:** Satisfied, Pending, Unsatisfied, UnderReview, Invalidated.

**Credential states (future):** Pending, Issued, Active, UnderReview, Suspended, Revoked, Expired, Superseded.

**Rules**

- Issuance needs an authorized issuer and approved policy.
- Eligibility records exact decision IDs and versions; stale or unknown data never satisfies it.
- Credentials never awards competencies.
- Competency restoration triggers reevaluation, not automatic credential restoration.
- Evidence is private by default; verification discloses only permitted data.
- Transitions keep history.

**Events (future):** CredentialEligibilityEvaluated, CredentialIssued, CredentialPublished, CredentialVerificationRequested, CredentialVerified, CredentialReviewStarted, CredentialSuspended, CredentialRevoked, CredentialExpired, CredentialRestored.

**Under evaluation:** [Open Badges 3.0](https://www.imsglobal.org/spec/ob/v3p0/), [W3C Verifiable Credentials 2.0](https://www.w3.org/TR/vc-data-model-2.0/).

### 5.7 Professional Development

**R1 concepts:** ProfessionalProfile, Portfolio, PortfolioItem, ProfessionalExperience, EducationHistory, ProfessionalSummary, ProfessionalSkillReference, ProfessionalInterest.

**Future:** DevelopmentGoal, ProfessionalDevelopmentPlan, DevelopmentActivity, CareerProgressRecord, ProfessionalOpportunityReference.

**Rules**

- A profile is not an account and grants no access.
- Self-declared claims are never shown as verified.
- Competency and credential references keep authoritative IDs and versions.
- Portfolio items keep ownership and provenance, and use authorized Media access.
- Publication respects licensing, confidentiality and visibility.
- Mentorship and networking are deferred (FR-PRO-007, FR-PRO-008).

**Events:** ProfessionalProfileCreated, ProfessionalProfileUpdated, PortfolioCreated, PortfolioItemAdded, PortfolioItemRemoved.

### 5.8 Economic Participation

R1 covers opportunity publication and discovery only.

**R1 concepts:** EconomicOpportunity, OpportunityPublisherReference, OpportunityCategory, OpportunityEligibilityInformation, OpportunityPublicationRecord.

**Future:** ParticipationApplication, ParticipationRecord, ContributionRecord, EligibilityEvaluation, ParticipationAgreement, EconomicActivity, SettlementReference.

**Rules**

- Publishers are responsible for accuracy and legitimacy.
- Publisher-declared requirements are not verified criteria.
- Discovery guarantees no employment or commercial success.
- Voluntary contributions are distinct from paid services.
- Publication, withdrawal, closure and archival keep history.
- Future participation uses authoritative identity and eligibility data, with idempotency.
- No payment, escrow, payout, tax or settlement capability.
- Applications, employer selection and advanced matching are deferred (FR-OPP-007, FR-OPP-008, FR-OPP-012).

**Events:** EconomicOpportunityCreated, EconomicOpportunityPublished, EconomicOpportunityWithdrawn, EconomicOpportunityClosed, EconomicOpportunityArchived.

### 5.9 Community

**Aggregates:** Community, CommunityMembership, Discussion, DiscussionPost, KnowledgeContribution, ModerationCase.

**Concepts:** CommunityProfile, Comment, ModerationDecision, CommunityGuidelineVersion.

**Future:** CollaborationSpace, CollaborationActivity (FR-COM-004, FR-COM-005).

**Membership record:** subject, community, type, status, roles, granting authority, effective period, version. Lifecycle is unresolved.

**Rules**

- Organization and community membership are independent unless an explicit policy links them.
- Membership grants no blanket access; participation proves no competency.
- Contributions keep author, source and attribution; edits and removals keep required history.
- Reporting and moderation are foundational, authorized and audited.
- Community owns moderation; only escalated formal cases go to Governance.

**Events:** CommunityCreated, CommunityUpdated, CommunityMembershipCreated, CommunityMembershipActivated, CommunityMembershipSuspended, CommunityMembershipRevoked, DiscussionCreated, DiscussionPostCreated, DiscussionPostUpdated, DiscussionPostRemoved, KnowledgeContributionPublished, ModerationCaseOpened, ModerationDecisionRecorded.

### 5.10 Media

**Aggregates:** MediaAsset, MediaFileVersion, FileScan.

**Concepts:** StorageReference, FileAvailability, FileLifecycleStatus, FileAccessPolicyReference, FileProvenance.

**Rules**

- Versions are immutable; new content creates a new version.
- Storage paths are not file identities.
- Access is authorized; quarantined, rejected and deleted files are not normally retrievable.
- Restoration keeps history and restores no dependent decision.
- Consumers reference exact versions where integrity matters.

**Events (System Architecture §9.1):** MediaAssetCreated, MediaFileVersionUploaded, MediaFileVersionScanStarted, MediaFileVersionScanPassed, MediaFileVersionScanFailed, MediaFileVersionQuarantined, MediaFileVersionRejected, MediaFileVersionAvailabilityRevoked, MediaFileVersionDeleted, MediaFileVersionRestored.

### 5.11 Audit

**Concepts:** AuditRecord, AuditActor, AuditAction, AuditTarget, AuditContext, AuditCorrelation, AuditPolicyReference.

**Rules**

- Required audit records join the protected transaction; failure blocks the operation.
- Records are access-restricted, data-minimized and never silently rewritten.
- Audit records are not business events and do not replace domain or workflow history.
- Retention follows approved policy.

### 5.12 Notifications

**Aggregates:** NotificationRequest, NotificationTemplate, NotificationPreference, DeliveryAttempt.

**Concepts:** NotificationRecipientReference, NotificationChannel, NotificationTemplateVersion, ProviderReference, DeliveryOutcome, NotificationPolicy, DeliveryReceipt.

**Rules**

- The originating domain decides whether, why, to whom, how urgently and with what content; Notifications delivers.
- Requests are durable and deduplicated; retries are bounded.
- Unknown provider outcomes are reconciled before unsafe retries.
- Delivery failure does not roll back the business change.
- Preferences apply except to mandatory security notices.
- No sensitive authentication data. Delivery is not proof of reading.
- Provider is unresolved.

**Events:** NotificationRequested, NotificationAccepted, NotificationDeliveryStarted, NotificationDeliveryAttempted, NotificationDelivered, NotificationDeliveryFailed, NotificationDeliveryRetryScheduled, NotificationDeliveryEscalated, NotificationCancelled, NotificationPreferenceChanged.

### 5.13 Discovery

**Concepts:** SearchDocument, SearchProjection, SearchIndex, DiscoveryQuery, DiscoveryFilter, IndexingRecord, ProjectionVersion.

**Rules**

- Projections are rebuildable and never establish authorization.
- Results, snippets and facets disclose nothing restricted.
- Direct access is revalidated against the source; revocations are reflected by policy.
- Consuming Business events is unresolved (System Architecture §20).
- Advanced recommendations are deferred (FR-SRC-005).

**Events:** SearchProjectionUpdated, SearchIndexRefreshStarted, SearchIndexRefreshCompleted, SearchIndexRefreshFailed, SearchProjectionRebuilt.

### 5.14 Governance

**Aggregates:** GovernanceCase, GovernanceDecision, DecisionApplication, GovernanceReview.

*
