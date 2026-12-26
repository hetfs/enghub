# EngHub Domain Model

| Field | Value |
|---|---|
| Version | 1.2.0 |
| Status | Draft for review; approval pending |
| Owner | EngHub Architecture Team |
| Path | `docs/architecture/domain-model.md` (`hetfs/enghub`) |
| Last updated | 2026-12-26 |

## 1. Purpose

This document defines domain ownership, aggregates, states, invariants and events. It authorizes no product capability and prescribes no schema or technology.

Shared rules live in `system-architecture.md` (section numbers refer to v2.3.0):

| Topic | Section |
|---|---|
| Module classes and dependencies | 5 |
| Data, transactions, idempotency, reconciliation | 6 |
| Events and workflows | 7, 8 |
| Authorization and revocation | 10 |
| Governance, accounts, organizations | 11, 12 |
| Privacy | 14 |
| Release boundaries, decisions, validation | 17–19 |

## 2. Domain Relationships

Arrows show logical information or request flow. They are not code or database dependencies.

```mermaid
flowchart TB
    subgraph Platform["Platform Domains"]
        IAM["Identity and Access"]
        Media
        Audit
        Notifications
        Discovery
    end

    subgraph Business["Business Domains"]
        Organizations
        Education
        Learning
        Assessment
        Credentials
        Professional["Professional Development"]
        Economic["Economic Participation"]
        Community
    end

    subgraph Coordination["Governance and Coordination"]
        Governance
        Workflow["Workflow Coordination"]
    end

    IAM --> Organizations
    IAM --> Community
    Organizations --> Education
    Organizations --> Economic
    Organizations --> Community
    Education --> Learning
    Learning --> Assessment
    Assessment --> Credentials
    Assessment --> Professional
    Credentials --> Professional
    Professional --> Economic

    Media --> Education
    Media --> Assessment
    Media --> Professional
    Media --> Community

    Education & Learning & Assessment & Professional & Economic & Community --> Discovery
    IAM & Learning & Assessment & Economic & Community --> Notifications
    IAM & Organizations & Assessment & Governance --> Audit

    Governance --> Organizations & Education & Community & Economic
    Workflow --> Organizations & Learning & Assessment & Credentials & Governance
```

## 3. Modeling Rules

- Each authoritative record has one owning domain. Others hold stable public IDs, minimal snapshots or derived projections.
- IDs never depend on display names, storage paths or provider URLs.
- Aggregates are the boundaries that protect invariants and are changed through their roots.
- Meaningful lifecycles have explicit states and permitted transitions.
- Definitions affecting historical outcomes are versioned, and decisions preserve their context.
- Each event has one authoritative producer: the domain that lists it below.

## 4. Identity and Access

**Aggregates:** `UserAccount`, `AuthenticationIdentity`, `Session`, `RoleAssignment`, `OrganizationMembership`, `Invitation`, `AuthorizationPolicy`

**Other concepts:** `AuthenticationCredentialReference`, `Role`, `Permission`, `AuthorizationRelationship`, `SecurityEvent`

**States:** account and membership states are in architecture §12.

**Invariants**

- Credential secrets are never exposed through public interfaces.
- Suspended or deactivated accounts and revoked sessions authorize no new protected operation.
- Role assignments are scoped. A role proves no professional qualification.
- Membership references a valid account and organization and grants no blanket resource access.

**Events:** `UserAccountRegistered`, `UserAccountVerificationStarted`, `UserAccountActivated`, `UserAccountSuspended`, `UserAccountDeactivated`, `AuthenticationIdentityLinked`, `AuthenticationIdentityUnlinked`, `SessionCreated`, `SessionRevoked`, `RoleAssignmentCreated`, `RoleAssignmentChanged`, `RoleAssignmentRevoked`, `OrganizationInvitationIssued`, `OrganizationInvitationAccepted`, `OrganizationInvitationExpired`, `OrganizationMembershipActivated`, `OrganizationMembershipSuspended`, `OrganizationMembershipRevoked`, `AuthorizationRelationshipChanged`, `AuthorizationPolicyChanged`

## 5. Organizations

**Aggregates:** `Organization`, `OrganizationProfile`, `OrganizationRelationship`

**Other concepts:** `OrganizationClassification`, `OrganizationStatus`, `OrganizationVerificationState`, `OrganizationHistory`

**States:** architecture §12. Institutional verification is deferred for R1.

**Invariants**

- Profile changes never create a new organization identity.
- Verification is distinct from activation and claims no external accreditation without supporting authority and evidence.
- Deactivation preserves ownership and audit history.
- Status changes trigger authorization and dependent-domain reevaluation.

**Events:** `OrganizationCreated`, `OrganizationSubmitted`, `OrganizationUnderReview`, `OrganizationVerified`, `OrganizationRejected`, `OrganizationSuspended`, `OrganizationDeactivated`, `OrganizationProfileUpdated`, `OrganizationClassificationChanged`

## 6. Education

**Aggregates:** `EducationalProvider`, `Catalog`, `Course`, `CourseVersion`, `LearningPath`, `ContentReview`, `PublicationRecord`

**Other concepts:** `CatalogEntry`, `Discipline`, `SubjectArea`, `Topic`, `LearningOutcome`, `Module`, `Lesson`, `LearningResource`, `LearningActivityDefinition`, `ContentLicense`, `ContentAttribution`

Classification is illustrative and may be many-to-many:

```text
Discipline
└── Subject Area
    └── Topic
        └── Concept
```

Course structure:

```text
Course
└── Course Version
    └── Module
        └── Lesson
            ├── Learning Resource
            ├── Learning Activity
            └── Knowledge Check
```

- Classification is separate from competency frameworks. There is no separate taxonomy module.
- Learning paths reuse courses, lessons, activities, laboratories, projects, resources and assessments (via contracts).

**Invariants**

- Published versions are immutable, and approval applies to a specific version.
- Ownership differs from publication authority; providers need authority to publish.
- Licensing and attribution are retained.
- A catalog entry is not the authoritative content.
- Publication passes required review.
- External restrictions follow architecture §3.1.

**Events:** `EducationalProviderRegistered`, `CatalogCreated`, `CatalogEntryPublished`, `CatalogEntryWithdrawn`, `CourseCreated`, `CourseSubmittedForReview`, `CourseApproved`, `CourseRejected`, `CourseVersionPublished`, `CourseVersionArchived`, `LearningPathPublished`, `LearningOutcomePublished`, `ContentLicenseChanged`, `ContentAccessRevoked`

## 7. Learning

**Aggregates:** `LearningOffering`, `Enrollment`, `LearningPathInstance`, `ActivityAttempt`, `ProgressRecord`, `CompletionRecord`, `LearningTeam`

**Other concepts:** `LearningAccess`, `LearningSchedule`, `LearningParticipation`

**Enrollment models (subject to scope):** self, assigned, approval, application, invitation, team.

**Proposed states:** Requested, PendingApproval, Active, Suspended, Completed, Cancelled, Rejected. They need not apply to every model.

**Invariants**

- Enrollment is separate from access; access may be restricted while enrolled.
- Duplicate requests create no duplicate active enrollment.
- Progress, attempts and path instances preserve the relevant versions.
- Completion follows defined criteria and does not establish competency.
- Access revocation preserves history.
- Teams enforce membership and authorization rules.

**Events:** `LearningOfferingPublished`, `LearnerEnrollmentRequested`, `LearnerEnrolled`, `EnrollmentApproved`, `EnrollmentRejected`, `EnrollmentSuspended`, `EnrollmentCancelled`, `LearningAccessGranted`, `LearningAccessRevoked`, `ActivityAttemptStarted`, `ActivityAttemptSubmitted`, `LearningProgressUpdated`, `LearningPathStarted`, `LearningPathCompleted`, `LearningCompleted`

## 8. Assessment

**Aggregates:** `AssessmentDefinition`, `AssessmentVersion`, `AssessmentSubmission`, `EvidenceReference`, `Evaluation`, `CompetencyDecision`, `AssessmentReview`

**Other concepts:** `AssessmentMethod`, `Rubric`, `RubricVersion`, `EvidenceEligibility`, `CompetencyClaim`, `AssessorAuthorization`, `ReassessmentRecord`

**States**

- Submission (proposed): Draft, Submitted, UnderReview, AdditionalInformationRequired, Evaluated, Accepted, Rejected, Withdrawn.
- Evidence: Eligible, Pending, Invalidated, Unavailable, UnderReview.
- Competency: Pending, Awarded, UnderReview, Suspended, Invalidated, Expired. There is no universal expiry.

Submission, evidence and competency states are independent.

**Competency decision records:** competency and framework version, assessment context, evidence references, evaluation result, decision ID and version, authority, policy version, timestamp, history.

**Invariants**

- Definitions and rubrics are versioned; evaluations reference exact versions.
- Assessors need authorization for the scope; a role alone proves no qualification.
- Evidence references an immutable `fileVersionId` and the observed Media status version.
- Availability is not eligibility; unknown or stale status never confirms it.
- File changes, restoration, user-visible states and the accepted race risk follow architecture §9.1.

**Events:** `AssessmentPublished`, `AssessmentSubmissionReceived`, `AssessmentSubmissionWithdrawn`, `EvidenceReferenceCreated`, `EvidenceEligibilityChanged`, `EvidenceInvalidated`, `EvidenceReviewStarted`, `AssessmentReviewStarted`, `AssessmentEvaluated`, `AssessmentDecisionRecorded`, `CompetencyAwarded`, `CompetencyReviewStarted`, `CompetencySuspended`, `CompetencyInvalidated`, `CompetencyExpired`, `CompetencyRestored`

## 9. Credentials

**Status:** issuance is conditional or deferred and not authorized for R1.

**Aggregates:** `CredentialDefinition`, `Credential`, `CredentialVerificationRequest`, `RevocationRecord`

**Other concepts:** `CredentialSubject`, `CredentialIssuer`, `CredentialEvidenceReference`, `CredentialDependency`, `CredentialStatus`, `CredentialPolicyVersion`

**States**

- Dependency: Satisfied, Pending, Unsatisfied, UnderReview, Invalidated.
- Credential (proposed): Pending, Issued, Active, UnderReview, Suspended, Revoked, Expired, Superseded.

**Invariants**

- Issuance requires an authorized issuer and records its context.
- Eligibility records exact competency decision IDs and versions; stale or unknown data never satisfies it.
- Revocation and transitions preserve history.
- Verification discloses only permitted data; private evidence is not exposed by default.
- Competency restoration triggers reevaluation, not automatic restoration.

**Events (when authorized):** `CredentialEligibilityEvaluated`, `CredentialIssued`, `CredentialPublished`, `CredentialVerificationRequested`, `CredentialVerified`, `CredentialReviewStarted`, `CredentialSuspended`, `CredentialRevoked`, `CredentialExpired`, `CredentialRestored`

**Possible standards (undecided):** [Open Badges 3.0](https://www.imsglobal.org/spec/ob/v3p0/), [W3C Verifiable Credentials 2.0](https://www.w3.org/TR/vc-data-model-2.0/)

## 10. Professional Development

**Aggregates:** `ProfessionalProfile`, `DevelopmentGoal` (development plan), `Portfolio`, `PortfolioItem`, `CareerProgressRecord`

**Other concepts:** `ProfessionalExperience`, `ProfessionalInterest`, `ProfessionalSkillReference`, `DevelopmentActivity`, `ProfessionalOpportunityReference`

**Invariants**

- A profile references an account but grants no authentication or authorization.
- Competency and credential references keep their authoritative IDs.
- Portfolio items preserve ownership and provenance and use Media IDs.
- Self-declared claims are never shown as verified competencies.
- Visibility follows authorization and privacy policy.
- Mentorship is deferred.

**Events:** `ProfessionalProfileCreated`, `ProfessionalProfileUpdated`, `DevelopmentGoalCreated`, `DevelopmentGoalUpdated`, `DevelopmentActivityRecorded`, `PortfolioCreated`, `PortfolioItemAdded`, `PortfolioItemRemoved`, `CareerProgressRecorded`

## 11. Economic Participation

**Scope:** no marketplace, payment, financial, escrow or transaction processing is approved.

**Aggregates:** `EconomicOpportunity`, `ParticipationApplication`, `ParticipationRecord`, `ContributionRecord`, `EligibilityEvaluation`

**Other concepts:** `ParticipationAgreement`, `EconomicActivity`, `SettlementReference`

**Invariants**

- Participation has an explicit status and valid subject and opportunity.
- Eligibility uses authoritative records and is reevaluated on change.
- Decision and agreement history is preserved.
- A settlement reference is not the settlement record; participation implies no payment.
- Duplicate commands create no duplicate participation.

**Events (authorized capabilities only):** `EconomicOpportunityCreated`, `EconomicOpportunityPublished`, `EconomicOpportunityWithdrawn`, `ParticipationApplicationSubmitted`, `ParticipationApplicationAccepted`, `ParticipationApplicationRejected`, `ParticipationStarted`, `ParticipationSuspended`, `ParticipationCompleted`, `ContributionRecorded`

## 12. Community

**Aggregates:** `Community`, `Discussion`, `DiscussionPost`, `KnowledgeContribution`, `CollaborationSpace`, `ModerationCase`

**Other concepts:** `CommunityProfile`, `CommunityMembershipReference`, `Comment`, `CollaborationActivity`, `ModerationDecision`, `CommunityGuidelineVersion`

**Invariants**

- Discussions belong to an authorized community.
- Contributions preserve author, source and attribution.
- Edits and removals preserve required history.
- Membership grants no blanket access.
- Moderation is authorized and audited where required.

**Events:** `CommunityCreated`, `CommunityUpdated`, `DiscussionCreated`, `DiscussionPostCreated`, `DiscussionPostUpdated`, `DiscussionPostRemoved`, `KnowledgeContributionPublished`, `CollaborationSpaceCreated`, `CollaborationActivityRecorded`, `ModerationCaseOpened`, `ModerationDecisionRecorded`

## 13. Media

**Aggregates:** `MediaAsset`, `FileVersion`, `FileScan`

**Other concepts:** `StorageReference`, `FileAvailability`, `FileLifecycleStatus`, `FileAccessPolicyReference`, `FileProvenance`

**Invariants**

- File versions are immutable; new content creates a new version.
- Availability is explicit; quarantined or rejected files are unavailable.
- Deleted files are not returned through normal retrieval.
- Restoration preserves lifecycle history.
- Access is authorized. Media does not decide evidence eligibility.

**Events:** listed in architecture §9.1.

## 14. Audit

**Records:** append-oriented `AuditRecord` with `AuditActor`, `AuditAction`, `AuditTarget`, `AuditContext`, `AuditCorrelation`, `AuditPolicyReference`

**Invariants**

- Required records commit with the business change (architecture §6.2).
- Records are never silently rewritten.
- Access is restricted and sensitive data minimized.
- Audit does not replace domain or workflow history, and records are not ordinary business events.

## 15. Notifications

**Aggregates:** `NotificationRequest`, `NotificationTemplate`, `NotificationPreference`, `DeliveryAttempt`

**Other concepts:** `NotificationRecipientReference`, `NotificationChannel`, `NotificationTemplateVersion`, `ProviderReference`, `DeliveryOutcome`, `NotificationPolicy`

**Invariants:** architecture §13. Duplicate requests create one logical notification.

**Events:** `NotificationRequested`, `NotificationAccepted`, `NotificationDeliveryStarted`, `NotificationDeliveryAttempted`, `NotificationDelivered`, `NotificationDeliveryFailed`, `NotificationDeliveryRetryScheduled`, `NotificationDeliveryEscalated`, `NotificationCancelled`, `NotificationPreferenceChanged`

## 16. Discovery

**Derived concepts:** `SearchDocument`, `SearchProjection`, `SearchIndex`, `DiscoveryQuery`, `DiscoveryFilter`, `IndexingRecord`, `ProjectionVersion`

**Invariants:** architecture §13. Every projection keeps its source ID, version and provenance.

**Events:** `SearchProjectionUpdated`, `SearchIndexRefreshStarted`, `SearchIndexRefreshCompleted`, `SearchIndexRefreshFailed`, `SearchProjectionRebuilt`

## 17. Governance

**Aggregates:** `GovernanceCase`, `GovernanceDecision`, `DecisionApplication`, `GovernanceReview`

**Other concepts:** `GovernanceSubmission`, `GovernanceEvidenceReference`, `DecisionAuthority`, `DecisionPolicyVersion`, `DecisionRationale`

**Proposed case states:** Submitted, UnderReview, AdditionalInformationRequired, DecisionPending, Decided, Closed, Escalated.

**Invariants:** the decision envelope, application states and target validation are in architecture §11. Every decision identifies its authority, policy version and target.

**Events:** `GovernanceCaseSubmitted`, `GovernanceCaseUnderReview`, `GovernanceEvidenceRequested`, `GovernanceDecisionRecorded`, `GovernanceDecisionSubmitted`, `GovernanceDecisionAccepted`, `GovernanceDecisionApplied`, `GovernanceDecisionRejected`, `GovernanceDecisionEscalated`, `GovernanceCaseClosed`

## 18. Workflow Coordination

**Aggregates:** `WorkflowInstance`, `ParticipantInvocation`, `CompensationRecord`, `EscalationRecord`

**Other concepts:** `WorkflowDefinitionReference`, `WorkflowStep`, `ParticipantOperationReference`, `WorkflowTransition`, `RetryRecord`, `TimeoutRecord`, `WorkflowCorrelation`

**General states:** Requested, Accepted, Running, Pending, Completed, Rejected, Failed, Unknown, Escalated, Cancelled.

**Invariants:** architecture §8.

**Events:** `WorkflowRequested`, `WorkflowAccepted`, `WorkflowStarted`, `WorkflowStepStarted`, `WorkflowParticipantInvoked`, `WorkflowParticipantCompleted`, `WorkflowParticipantFailed`, `WorkflowParticipantOutcomeUnknown`, `WorkflowRetryScheduled`, `WorkflowCompensationRequested`, `WorkflowCompensationCompleted`, `WorkflowEscalated`, `WorkflowCompleted`, `WorkflowFailed`

## 19. Reporting

Reporting is not a domain and is subject to scope.

**Concepts:** `ReportDefinition`, `ReportRequest`, `ReportProjection`, `ReportExecution`, `ReportResultReference`, `DataSourceReference`

Reports identify sources and freshness, require authorization, minimize sensitive data and are reconcilable. They never replace authoritative records or serve as authorization decisions.

## 20. Privacy

**Concepts:** `PrivacyRequest`, `PrivacyRequestSubject`, `PrivacyOperation`, `DomainProcessingTask`, `LegalHoldReference`, `PrivacyOutcome`

Each domain processes the records it owns. Rules and states are in architecture §14.

## 21. Unresolved

- Aggregate boundaries and lifecycle transitions
- Enrollment, progress and completion rules
- Assessment methods, rubrics, evidence policy and competency frameworks
- Credential, professional, economic, community and reporting requirements
- Classification identifiers and mappings
- Permission matrix, event schemas, workflow policies and validation checks
- Privacy jurisdictions, retention and request intake owner
- Whether Platform domains consuming Business data complies with ADR-P02
- Ownership and aggregate for community membership
- Whether `Pending` replaces the earlier `PendingFile` label
