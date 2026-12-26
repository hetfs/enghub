# EngHub Domain Model

| Field | Value |
|---|---|
| Version | 1.4.0 |
| Status | Draft for review; approval pending |
| Owner | EngHub Architecture Team |
| Approval authority | Project owner |
| Approval date | Pending |
| Path | `docs/architecture/domain-model.md` (`hetfs/enghub`) |
| Last updated | 2026-12-26 |

## 1. Purpose and Authority

This document defines EngHub's domain ownership, concepts, lifecycles, invariants and event vocabulary. It authorizes no capability and approves no schema, technology or deployment topology.

| Source | Authority |
|---|---|
| `docs/product/scope.md` (1.0.0, draft, approval pending) | R1 inclusion and exclusion |
| `system-architecture.md` (2.3.0) | Structure, dependencies, integration constraints |
| Domain model | Concepts, ownership, relationships, invariants |
| ADR-P01 to P26 | Approved decisions; full records to be published |
| Engineering standards | Implementation and quality rules |
| Architecture validation | Validation methods and evidence |
| Roadmap | Delivery sequence |

Newer documents do not automatically override approved decisions. Section references below point to system architecture 2.3.0.

**Conventions**

- **Aggregates** listed here are candidates. Roots, transaction boundaries and persistence require validation.
- **Projections** are derived views of data another domain owns.
- Event names are candidate vocabulary unless an approved decision governs them.

## 2. Domain Ownership

| Domain | Class | Authoritative records | Consumers |
|---|---|---|---|
| Identity and Access | Platform | Accounts, sessions, organization memberships, invitations, roles, authorization relationships | All domains needing identity context |
| Media | Platform | Assets, file versions, storage references, scans, availability | Education, Learning, Assessment, Professional Development, Community |
| Audit | Platform | Accountability records | Authorized administrators and investigators |
| Notifications | Platform | Requests, preferences, templates, attempts, outcomes | Requesting domains |
| Discovery | Platform | Projections, indexes, indexing records | Authorized consumers |
| Organizations | Business | Organizations, profiles, classification, status | Identity and Access, Education, Economic Participation, Community, Discovery |
| Education | Business | Content, catalogs, courses, paths, classification, competency frameworks | Learning, Assessment, Discovery |
| Learning | Business | Enrollments, access, attempts, progress, completion | Assessment, Professional Development, Discovery |
| Assessment | Business | Submissions, evidence references, evaluations, competency decisions | Credentials, Professional Development, Discovery |
| Credentials | Business | Eligibility decisions, credentials, verification and revocation history | Professional Development, Discovery |
| Professional Development | Business | Profiles, portfolios, experience, development records | Discovery, Economic Participation |
| Economic Participation | Business | Opportunities and authorized participation | Discovery, Notifications |
| Community | Business | Communities, memberships, discussions, contributions, moderation | Discovery, Notifications |
| Governance | Governance | Cases, decisions, authority, rationale, history | Target domains |
| Workflow Coordination | Coordination | Execution, invocations, retries, compensation, reconciliation, escalation | Cross-domain processes |

## 3. Domain Relationships

Solid arrows point from consumer to contract provider. Dashed arrows show published facts, decisions or invocations. Arrows grant no persistence access.

```mermaid
flowchart TB
    subgraph Platform["Platform Modules"]
        IAM["Identity and Access"]
        Media
        Audit
        Notifications
        Discovery
    end

    subgraph Business["Business Modules"]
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

    Organizations & Education & Learning & Assessment --> IAM
    Professional & Economic & Community --> IAM

    Education --> Organizations
    Learning --> Education
    Assessment --> Education
    Assessment --> Learning
    Credentials --> Assessment
    Professional --> Assessment
    Professional --> Credentials
    Economic --> Professional

    Education & Learning & Assessment & Professional & Community --> Media

    Organizations & Education & Learning & Assessment -.-> Discovery
    Credentials & Professional & Economic & Community -.-> Discovery

    Governance -.-> Organizations & Education & Community & Economic
    Workflow -.-> Organizations & Learning & Assessment & Credentials & Governance
```

## 4. Shared Modeling Rules

- Each authoritative record and decision has one owner.
- Cross-domain references use stable public IDs and preserve required versions. Consumers may keep minimal snapshots.
- IDs never depend on names, labels, storage paths, URLs, indexes or classifications.
- Lifecycles define owner, states, transitions, authority, conditions, history and effects on dependents.
- Historical records never silently adopt newer definitions.

Shared mechanics are defined in the system architecture:

| Topic | Section |
|---|---|
| Module dependencies and contracts | 5.2–5.3 |
| Transactions, outbox, idempotency, compensation, reconciliation | 6 |
| Events, envelope, versioning, replay | 7 |
| Workflows | 8 |
| Evidence and competency | 9 |
| Authorization and revocation | 10 |
| Governance | 11 |
| Accounts, organizations, memberships | 12 |
| Notifications and discovery | 13 |
| Privacy | 14 |

## 5. Identity and Access

Owns identity, authentication, sessions, organization memberships, invitations, roles and shared authorization. It does not own organization records, profiles, community memberships or domain eligibility.

**Aggregates:** `UserAccount`, `AuthenticationIdentity`, `Session`, `RoleAssignment`, `OrganizationMembership`, `OrganizationInvitation`, `AuthorizationPolicy`

**Concepts:** `AuthenticationCredentialReference`, `Role`, `Permission`, `AuthorizationRelationship`, `SecurityEvent`

**States:** account and membership states are in architecture §12.

**Invariants**

- Credential secrets are never exposed.
- Suspended or deactivated accounts and revoked sessions authorize no new protected operation.
- Roles are scoped and prove no professional qualification.
- An invitation alone creates no active membership.
- Membership references a valid account and organization and grants no blanket access.
- Email domain does not establish membership.

**Events:** `UserAccountRegistered`, `UserAccountVerificationStarted`, `UserAccountActivated`, `UserAccountSuspended`, `UserAccountDeactivated`, `AuthenticationIdentityLinked`, `AuthenticationIdentityUnlinked`, `SessionCreated`, `SessionRevoked`, `RoleAssignmentCreated`, `RoleAssignmentChanged`, `RoleAssignmentRevoked`, `OrganizationInvitationIssued`, `OrganizationInvitationAccepted`, `OrganizationInvitationExpired`, `OrganizationMembershipActivated`, `OrganizationMembershipSuspended`, `OrganizationMembershipRevoked`, `AuthorizationRelationshipChanged`, `AuthorizationPolicyChanged`

## 6. Organizations

Owns organization identity and business records.

**Aggregates:** `Organization`, `OrganizationProfile`, `OrganizationRelationship`

**Concepts:** `OrganizationClassification`, `OrganizationStatus`, `OrganizationVerificationState`, `OrganizationHistory`

**States:** architecture §12.

**Invariants**

- Profile changes create no new identity.
- Classification is not verification; verification is not activation.
- Verification claims need supporting authority and evidence.
- Deactivation preserves ownership and audit history.
- Status changes trigger dependent reevaluation.
- Where authorized, Governance decides verification and Organizations validates and applies it.

**Events:** `OrganizationCreated`, `OrganizationSubmitted`, `OrganizationUnderReview`, `OrganizationVerified`, `OrganizationRejected`, `OrganizationSuspended`, `OrganizationDeactivated`, `OrganizationProfileUpdated`, `OrganizationClassificationChanged`

## 7. Education

Owns educational content, classification and competency framework definitions. It makes no learner competency decisions.

**Aggregates:** `EducationalProvider`, `Catalog`, `Course`, `CourseVersion`, `LearningPath`, `ContentReview`, `PublicationRecord`

**Concepts:** `CatalogEntry`, `Discipline`, `SubjectArea`, `Topic`, `Concept`, `CompetencyFramework`, `CompetencyFrameworkVersion`, `CompetencyDefinition`, `CompetencyDefinitionVersion`, `LearningOutcome`, `Module`, `Lesson`, `LearningResource`, `LearningActivityDefinition`, `ContentLicense`, `ContentAttribution`, `PrerequisiteRelationship`

Classification may be many-to-many:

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

Learning paths may reuse courses, lessons, activities, laboratories, projects, resources and assessments through contracts. There is no separate Taxonomy and Competencies module.

**Invariants**

- Published versions are immutable; approval applies to a specific version.
- A competency definition describes a capability and awards nothing.
- Content ownership differs from publication authority.
- Providers need publication authority; licensing and attribution are retained.
- A catalog entry is not authoritative content.
- Publication passes required review.
- Historical records keep exact content and framework versions.
- Provider restrictions follow architecture §3.1.

**Events:** `EducationalProviderRegistered`, `CatalogCreated`, `CatalogEntryPublished`, `CatalogEntryWithdrawn`, `CourseCreated`, `CourseSubmittedForReview`, `CourseApproved`, `CourseRejected`, `CourseVersionPublished`, `CourseVersionArchived`, `LearningPathPublished`, `LearningOutcomePublished`, `CompetencyFrameworkPublished`, `CompetencyFrameworkVersionPublished`, `CompetencyDefinitionPublished`, `ContentLicenseChanged`, `ContentAccessRevoked`

## 8. Learning

Owns learner participation and delivery records.

**Aggregates:** `LearningOffering`, `Enrollment`, `LearningPathInstance`, `ActivityAttempt`, `ProgressRecord`, `CompletionRecord`, `LearningTeam`

**Concepts:** `LearningAccessGrant`, `LearningSchedule`, `LearningParticipation`, `LearningActivityInstance`

**Enrollment models (subject to scope):** self, assigned, approval, application, invitation, team.

**Proposed states:** Requested, PendingApproval, Active, Suspended, Completed, Cancelled, Rejected. They need not apply to every model.

**Invariants**

- Enrollment and access are distinct.
- Duplicate requests create no duplicate active enrollment.
- Records preserve content, offering and path versions.
- Completion follows defined criteria and proves no competency.
- Access revocation preserves history.
- Teams enforce membership and authorization.

**Events:** `LearningOfferingPublished`, `LearnerEnrollmentRequested`, `LearnerEnrolled`, `EnrollmentApproved`, `EnrollmentRejected`, `EnrollmentSuspended`, `EnrollmentCancelled`, `LearningAccessGranted`, `LearningAccessRevoked`, `ActivityAttemptStarted`, `ActivityAttemptSubmitted`, `LearningProgressUpdated`, `LearningPathStarted`, `LearningPathCompleted`, `LearningCompleted`

## 9. Assessment

Owns assessment execution, evidence eligibility, evaluation and competency decisions.

**Aggregates:** `AssessmentDefinition`, `AssessmentVersion`, `AssessmentSubmission`, `EvidenceReference`, `Evaluation`, `CompetencyDecision`, `AssessmentReview`

**Concepts:** `AssessmentMethod`, `Rubric`, `RubricVersion`, `EvidenceEligibility`, `CompetencyClaim`, `AssessorAuthorization`, `ReassessmentRecord`

**States** (independent of one another)

- Submission (proposed): Draft, Submitted, UnderReview, AdditionalInformationRequired, Evaluated, Accepted, Rejected, Withdrawn.
- Evidence: Eligible, Pending, Invalidated, Unavailable, UnderReview.
- Competency: Pending, Awarded, UnderReview, Suspended, Invalidated, Expired. Transitions are policy-driven; no universal expiry.

Evidence identity and file-change handling follow architecture §9.1.

**Decision records**

- Evidence: `mediaAssetId`, `fileVersionId`, evidence reference, observed Media status and version, assessment and evaluation context.
- Competency: definition and framework version, evaluation result, decision ID and version, authority, policy version, timestamp, history.

**Invariants**

- Availability is not eligibility; unknown or stale status confirms nothing.
- Assessor authorization is scoped by discipline, assessment type and authority. A role alone proves no qualification.
- Evidence invalidation, assessment review and competency invalidation are separate transitions.

**Events:** `AssessmentPublished`, `AssessmentSubmissionReceived`, `AssessmentSubmissionWithdrawn`, `EvidenceReferenceCreated`, `EvidenceEligibilityChanged`, `EvidenceInvalidated`, `EvidenceReviewStarted`, `AssessmentReviewStarted`, `AssessmentEvaluated`, `AssessmentDecisionRecorded`

**Governed competency events:** `CompetencyAwarded`, `CompetencyReviewStarted`, `CompetencySuspended`, `CompetencyInvalidated`, `CompetencyExpired`, `CompetencyRestored`

## 10. Credentials

Owns credential eligibility, records and lifecycle, using Assessment's competency decisions. Issuance is not authorized for R1.

**Aggregates:** `CredentialDefinition`, `Credential`, `CredentialVerificationRequest`, `RevocationRecord`

**Concepts:** `CredentialSubject`, `CredentialIssuer`, `CredentialEvidenceReference`, `CredentialDependency`, `CredentialStatus`, `CredentialPolicyVersion`

**States**

- Dependency: Satisfied, Pending, Unsatisfied, UnderReview, Invalidated.
- Credential (proposed): Pending, Issued, Active, UnderReview, Suspended, Revoked, Expired, Superseded.

**Invariants**

- Issuance requires an authorized issuer.
- Eligibility records exact decision IDs and versions; stale or unknown data never satisfies it.
- Transitions preserve history.
- Verification discloses only permitted data; evidence stays private by default.
- Competency restoration triggers reevaluation, not credential restoration.

**Events (when authorized):** `CredentialEligibilityEvaluated`, `CredentialIssued`, `CredentialPublished`, `CredentialVerificationRequested`, `CredentialVerified`, `CredentialReviewStarted`, `CredentialSuspended`, `CredentialRevoked`, `CredentialExpired`, `CredentialRestored`

**Possible standards (not selected):** [Open Badges 3.0](https://www.imsglobal.org/spec/ob/v3p0/), [W3C Verifiable Credentials 2.0](https://www.w3.org/TR/vc-data-model-2.0/)

## 11. Professional Development

Owns profiles, experience, portfolios and authorized development records.

**Proposed R1 concepts:** `ProfessionalProfile`, `Portfolio`, `PortfolioItem`, `ProfessionalExperience`, `EducationHistory`, `ProfessionalSummary`, `ProfessionalSkillReference`, `ProfessionalInterest`

**Future concepts:** `DevelopmentGoal`, `ProfessionalDevelopmentPlan`, `DevelopmentActivity`, `CareerProgressRecord`, `ProfessionalOpportunityReference`

**Invariants**

- A profile is not an account and grants no access.
- Competency and credential references keep authoritative IDs.
- Self-declared claims are never shown as verified.
- Portfolio items preserve ownership and provenance and use Media IDs.
- Publication respects licensing, confidentiality and visibility.
- Profiles do not imply networking or mentorship.

**Events:** `ProfessionalProfileCreated`, `ProfessionalProfileUpdated`, `PortfolioCreated`, `PortfolioItemAdded`, `PortfolioItemRemoved`

## 12. Economic Participation

Owns opportunity records and authorized participation workflows. R1 covers publication and discovery only.

**Proposed R1 concepts:** `EconomicOpportunity`, `OpportunityPublisherReference`, `OpportunityCategory`, `OpportunityEligibilityInformation`, `OpportunityPublicationRecord`

**Future concepts:** `ParticipationApplication`, `ParticipationRecord`, `ContributionRecord`, `EligibilityEvaluation`, `ParticipationAgreement`, `EconomicActivity`, `SettlementReference`

**Invariants**

- Publishers are responsible for listing accuracy and legitimacy.
- Publisher requirements are distinct from verified criteria.
- Discovery guarantees no employment or commercial success.
- Voluntary contribution is distinct from paid service.
- Publication and withdrawal preserve history.
- Future participation uses authoritative identity and eligibility and prevents duplicates.

**Events:** `EconomicOpportunityCreated`, `EconomicOpportunityPublished`, `EconomicOpportunityWithdrawn`, `EconomicOpportunityClosed`, `EconomicOpportunityArchived`

## 13. Community

Owns communities, community memberships, discussions, contributions and moderation.

**Aggregates:** `Community`, `CommunityMembership`, `Discussion`, `DiscussionPost`, `KnowledgeContribution`, `ModerationCase`

**Concepts:** `CommunityProfile`, `Comment`, `ModerationDecision`, `CommunityGuidelineVersion`

**Future concepts:** `CollaborationSpace`, `CollaborationActivity`

**Membership:** records subject, community, type, status, roles, effective period and version. It is separate from organization membership, which grants community membership only through explicit community policy. Lifecycle states are unresolved.

**Invariants**

- Discussions belong to an authorized community.
- Community validates its memberships; membership grants no blanket access.
- Contributions preserve author, source and attribution.
- Edits and removals preserve history.
- Moderation is authorized and audited where required.
- Participation proves no competency.

**Events:** `CommunityCreated`, `CommunityUpdated`, `CommunityMembershipCreated`, `CommunityMembershipActivated`, `CommunityMembershipSuspended`, `CommunityMembershipRevoked`, `DiscussionCreated`, `DiscussionPostCreated`, `DiscussionPostUpdated`, `DiscussionPostRemoved`, `KnowledgeContributionPublished`, `ModerationCaseOpened`, `ModerationDecisionRecorded`

## 14. Media

Owns file identity, versions, storage, scanning, availability and file lifecycle.

**Aggregates:** `MediaAsset`, `MediaFileVersion`, `FileScan`

**Concepts:** `StorageReference`, `FileAvailability`, `FileLifecycleStatus`, `FileAccessPolicyReference`, `FileProvenance`

**Invariants**

- Versions are immutable; new content creates a new version.
- Availability is explicit; quarantined, rejected and deleted files are not retrievable normally.
- Restoration preserves history.
- Access is authorized.
- Media does not decide evidence eligibility.
- Consumers reference exact versions where content matters.

**Events:** governed Media lifecycle events are listed in architecture §9.1.

## 15. Audit

Owns accountability records and controlled append.

**Concepts:** `AuditRecord`, `AuditActor`, `AuditAction`, `AuditTarget`, `AuditContext`, `AuditCorrelation`, `AuditPolicyReference`

**Invariants**

- A required audit failure blocks the protected operation.
- Records are never silently rewritten.
- Access is restricted and sensitive data minimized.
- Audit replaces neither domain nor workflow history; records are not business events.

## 16. Notifications

Business domains own notification intent; Notifications owns delivery.

**Aggregates:** `NotificationRequest`, `NotificationTemplate`, `NotificationPreference`, `DeliveryAttempt`

**Concepts:** `NotificationRecipientReference`, `NotificationChannel`, `NotificationTemplateVersion`, `ProviderReference`, `DeliveryOutcome`, `NotificationPolicy`, `DeliveryReceipt`

**Invariants:** architecture §13. Duplicate requests create one notification; retries are bounded.

**Events:** `NotificationRequested`, `NotificationAccepted`, `NotificationDeliveryStarted`, `NotificationDeliveryAttempted`, `NotificationDelivered`, `NotificationDeliveryFailed`, `NotificationDeliveryRetryScheduled`, `NotificationDeliveryEscalated`, `NotificationCancelled`, `NotificationPreferenceChanged`

## 17. Discovery

Owns derived search data, not source records.

**Concepts:** `SearchDocument`, `SearchProjection`, `SearchIndex`, `DiscoveryQuery`, `DiscoveryFilter`, `IndexingRecord`, `ProjectionVersion`

**Invariants**

- Projections keep source ID, version and provenance and are rebuildable or reconcilable.
- Results, snippets and facets disclose nothing restricted.
- Projections never authorize access; direct access is revalidated.
- Revocation and withdrawal are reflected according to policy.

**Events:** `SearchProjectionUpdated`, `SearchIndexRefreshStarted`, `SearchIndexRefreshCompleted`, `SearchIndexRefreshFailed`, `SearchProjectionRebuilt`

## 18. Governance

Owns cases and formal decisions. Target domains validate and apply them.

**Aggregates:** `GovernanceCase`, `GovernanceDecision`, `DecisionApplication`, `GovernanceReview`

**Concepts:** `GovernanceSubmission`, `GovernanceEvidenceReference`, `DecisionAuthority`, `DecisionPolicyVersion`, `DecisionRationale`

**Proposed case states:** Submitted, UnderReview, AdditionalInformationRequired, DecisionPending, Decided, Closed, Escalated.

**Invariants:** decision envelope and application states are in architecture §11. Application is idempotent, and revisions preserve history.

**Events:** `GovernanceCaseSubmitted`, `GovernanceCaseUnderReview`, `GovernanceEvidenceRequested`, `GovernanceDecisionRecorded`, `GovernanceDecisionSubmitted`, `GovernanceDecisionAccepted`, `GovernanceDecisionApplied`, `GovernanceDecisionRejected`, `GovernanceDecisionEscalated`, `GovernanceCaseClosed`

## 19. Workflow Coordination

Owns cross-domain execution and recovery, not participant records.

**Aggregates:** `WorkflowInstance`, `ParticipantInvocation`, `CompensationRecord`, `EscalationRecord`

**Concepts:** `WorkflowDefinitionVersion`, `WorkflowStep`, `ParticipantOperationReference`, `WorkflowTransition`, `RetryRecord`, `TimeoutRecord`, `WorkflowCorrelation`, `ReconciliationRecord`

**States:** Requested, Accepted, Running, Pending, Completed, Rejected, Failed, Unknown, Escalated, Cancelled. Participant contracts may be more specific.

**Invariants:** architecture §8.

**Events:** `WorkflowRequested`, `WorkflowAccepted`, `WorkflowStarted`, `WorkflowStepStarted`, `WorkflowParticipantInvoked`, `WorkflowParticipantCompleted`, `WorkflowParticipantFailed`, `WorkflowParticipantOutcomeUnknown`, `WorkflowRetryScheduled`, `WorkflowCompensationRequested`, `WorkflowCompensationCompleted`, `WorkflowEscalated`, `WorkflowCompleted`, `WorkflowFailed`

## 20. Reporting and Privacy

**Reporting** is a cross-domain read capability, not a domain.

- Concepts: `ReportDefinition`, `ReportRequest`, `ReportProjection`, `ReportExecution`, `ReportResultReference`, `DataSourceReference`
- Reports identify sources and freshness, require authorization, minimize sensitive data and never act as business or authorization decisions.

**Privacy** operations are performed by the owning domain (§2).

- Concepts: `PrivacyRequest`, `PrivacyRequestSubject`, `PrivacyOperation`, `DomainProcessingTask`, `LegalHoldReference`, `PrivacyOutcome`
- Rules follow architecture §14. Outcomes preserve partial and unresolved work.

## 21. R1 Scope Alignment

This is a proposed baseline, not release authorization.

| Domain | Proposed R1 | Restrictions |
|---|---|---|
| Identity and Access | Accounts, authentication, sessions, memberships, invitations, basic roles | Federation conditional; identity-document verification excluded |
| Organizations | Registration, classification, profiles, administration | `FR-ORG-006` institutional verification deferred |
| Education | Classification, framework foundations, content, courses, paths, publication | Disciplines need approval; cross-framework interoperability may be deferred |
| Learning | Enrollment, practical activities, submissions, progress, completion | No universal simulation engine required |
| Assessment | Assessments, evidence, evaluation, foundational verification | `FR-ASM-012` appeals and reassessment deferred |
| Credentials | Conceptual eligibility and dependency model | No issuance |
| Professional Development | Profiles, experience, education history, portfolios | `FR-PRO-007` mentorship, `FR-PRO-008` networking deferred |
| Economic Participation | Opportunity publication and discovery | `FR-OPP-007`, `008`, `012` deferred; no payments, accounts, escrow, settlement or marketplace |
| Community | Communities, discussion, Q&A, knowledge, reporting, moderation, activity links | `FR-COM-004` to `007` deferred; voluntary and paid work kept distinct |
| Media | Controlled file lifecycle | Provider and storage undecided |
| Discovery | Permission-aware search | `FR-SRC-005` recommendations deferred |
| Notifications | In-app and email | Provider undecided |
| Audit and reporting | Accountability records, basic operational reporting | Retention follows approved policy |
| Governance | Administration, content governance, moderation authority | `FR-ADM-005` advanced appeals deferred |
| Workflow Coordination | Only where approved capabilities require it | Must be justified |

Work outside accepted scope needs a business reason, requirement traceability, an owner, dependency, security, privacy and governance assessment, and explicit product approval. ADRs do not authorize scope.

## 22. Domain Invariants

| ID | Invariant |
|---|---|
| DM-INV-001 | Each authoritative record has one owning domain. |
| DM-INV-002 | Cross-domain operations use public contracts. |
| DM-INV-003 | No domain modifies another's private persistence. |
| DM-INV-004 | Platform modules do not depend on Business implementations. |
| DM-INV-005 | Projections never replace authoritative records. |
| DM-INV-006 | References preserve stable identity and required version. |
| DM-INV-007 | Historical decisions preserve definitions and evidence used. |
| DM-INV-008 | Assessment owns competency decisions and lifecycle. |
| DM-INV-009 | Media owns file lifecycle and immutable versions. |
| DM-INV-010 | Evidence references identify exact file versions. |
| DM-INV-011 | Community owns community membership. |
| DM-INV-012 | Identity and Access owns organization memberships and role assignments. |
| DM-INV-013 | Credentials consumes versioned competency decisions. |
| DM-INV-014 | Discovery projections do not establish authorization. |
| DM-INV-015 | Target domains apply governance decisions through contracts. |
| DM-INV-016 | Workflow Coordination never mutates participant records. |
| DM-INV-017 | Compensation is participant-owned. |
| DM-INV-018 | Required audit records join the protected local transaction. |
| DM-INV-019 | Required outbox records join the local transaction. |
| DM-INV-020 | Consumers handle duplicates idempotently. |
| DM-INV-021 | Event schema version and aggregate version are distinct. |
| DM-INV-022 | Unknown outcomes are reconciled before unsafe retries. |
| DM-INV-023 | Notification failure rolls back no committed change. |
| DM-INV-024 | Owning domains perform privacy operations. |
| DM-INV-025 | Deferred or conditional capabilities are not approved R1 functionality. |
| DM-INV-026 | Restoring a file restores no assessment or credential decision. |

## 23. Validation

Gates, outcomes and waivers follow architecture §19 and the validation strategy.

- Validate against §2 and §22.
- Findings state domain, invariant or requirement, source section, evidence, impact and disposition.
- A documented invariant is not proof of implementation.
- Domain owners remain responsible for domain correctness; human review remains required.

## 24. Unresolved

The DM identifiers are referenced by the validation strategy and must be retained. They are distinct from `DM-INV` IDs.

| ID | Subject | Restriction |
|---|---|---|
| `DM-004` | Communication model | Assume no messaging or real-time architecture |
| `DM-005` | Evidence retention | Do not finalize deletion or retention |
| `DM-008` | Dependency enforcement | Claim no approved tool |
| `DM-009` | Aggregate and schema ownership | Treat aggregates as candidates |
| `DM-010` | Event delivery mechanism | Assume no broker or transport; the outbox pattern does not decide it |
| `SD-006` | Initial jurisdiction | Legal interpretation remains open |
| `SD-010` | Evidence retention | Referenced by the validation strategy |

**Other questions**

- R1 disciplines and assessor qualifications
- Enrollment transitions and completion criteria
- Framework governance and community membership lifecycle
- Communication and moderation authority
- Future economic workflows and reporting requirements
- Permission matrix, event schemas and workflow policies
- Privacy intake owner, retention classes, deletion, anonymization and legal holds
- Automated architecture tests
- Whether Platform use of Business data, such as `organizationId`, complies with DM-INV-004

## 25. References

- [Repository](https://github.com/hetfs/enghub)
- [Product scope](https://github.com/hetfs/enghub/blob/main/docs/product/scope.md)
- [System architecture](https://github.com/hetfs/enghub/blob/main/docs/architecture/system-architecture.md)
- [Architecture validation](https://github.com/hetfs/enghub/blob/main/docs/engineering/architecture-validation-and-foundational-tests.md)
- `docs/product/product-requirements.md`
- `docs/engineering/engineering-standards.md`
- `docs/engineering/technology-stack.md`
- `docs/engineering/repository-structure-and-tooling.md`
- `docs/decisions/`
