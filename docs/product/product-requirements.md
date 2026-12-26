EngHub Product Requirements

Document status: Draft for review
Document version: 1.1.0
Document owner: EngHub Product Team
Document type: Product requirements
Repository: "hetfs/enghub"
Path: "docs/product/product-requirements.md"
Last updated: 2026-12-26

---

1. Introduction and Purpose

This document defines the functional and non-functional requirements for EngHub, the multidisciplinary engineering, technology, and applied-skills development ecosystem described in ""product-vision.md"" (product-vision.md).

Its purpose is to:

- Translate the product vision into concrete, testable requirements.
- Establish a shared understanding of the capabilities EngHub must provide.
- Provide traceability from requirements to product pillars and the learner journey.
- Establish requirement priority, delivery phase, and approval status.
- Provide a foundation for architecture, design, implementation, and test planning.

This document defines what EngHub must do, not how it will be implemented. Technology choices, data models, API contracts, and interface designs belong in architecture, domain, and design documents.

A requirement in this document is not automatically approved for implementation. Its approval status and release scope must be established independently.

---

2. Relationship to Other Documents

Document| Responsibility
"docs/product/product-vision.md"| Canonical product vision, pillars, journeys, non-goals, and success indicators.
"docs/product/user-personas.md"| User groups, needs, motivations, and constraints.
"docs/product/user-journeys.md"| Detailed end-to-end user journeys.
"docs/product/scope.md"| Authoritative release boundaries, inclusions, exclusions, and scope decisions.
"docs/product/success-metrics.md"| KPI definitions, targets, and measurement methods.
"docs/product/economic-participation.md"| Detailed marketplace, commercial engagement, and transaction requirements.
"docs/architecture/system-architecture.md"| System boundaries, modules, integrations, and architectural constraints.
"docs/architecture/domain-model.md"| Domain concepts, entities, relationships, and ownership.
"docs/decisions/"| Recorded architectural and product decisions.
"docs/roadmap/"| Delivery milestones and sequencing.
"docs/engineering/"| Engineering standards and implementation practices.

2.1 Document authority

The documents have distinct responsibilities:

1. The product vision defines strategic direction and product boundaries.
2. This document defines required product capabilities.
3. "scope.md" determines which accepted capabilities belong to a particular release.
4. The roadmap determines delivery sequencing.
5. Architecture and domain documents define implementation structures and technical constraints.
6. Test plans define the detailed verification procedures.

"scope.md" may defer an accepted requirement, but it must not silently redefine or contradict its meaning. A change to a requirement's meaning must be made here and reviewed against the product vision.

---

3. Requirement Conventions

3.1 Requirement identifiers

Identifiers use the following formats:

- "FR-<AREA>-<NNN>" for functional requirements.
- "NFR-<AREA>-<NNN>" for non-functional requirements.

Code| Area
"IDN"| Identity and account management
"ORG"| Organizations
"TAX"| Taxonomy and competencies
"EDU"| Education and learning
"LRN"| Learning experience
"ASM"| Assessment and evidence
"CRD"| Credentials
"PRO"| Professional development
"OPP"| Economic opportunities
"COM"| Community and collaboration
"SRC"| Discovery and search
"NTF"| Notifications
"ADM"| Administration and governance
"AUD"| Audit and reporting
"MED"| Media and storage
"SEC"| Security
"PRV"| Privacy
"PRF"| Performance
"AVL"| Availability
"SCL"| Scalability
"ACC"| Accessibility
"INT"| Interoperability
"OBS"| Observability
"CMP"| Compliance
"MNT"| Maintainability

Identifiers are permanent. Existing identifiers must be preserved when a requirement is revised. Retired identifiers must not be reused for unrelated requirements.

3.2 Priority

Priority uses MoSCoW to describe the importance of a requirement to the product, independently of its delivery phase.

Priority| Meaning
Must| Essential capability or constraint. The product cannot responsibly deliver the affected capability without it.
Should| Important capability that provides substantial product value but is not a prerequisite for every release.
Could| Useful capability that may be implemented when justified by capacity and value.
Won't| Explicitly excluded from the current product commitment. It may be reconsidered through a documented decision.

A "Must" requirement is not automatically part of the initial release. Release inclusion is determined by the phase, approval status, dependencies, and "scope.md".

A requirement marked "Won't" must not be treated as an implementation commitment.

3.3 Delivery phase

Phase| Meaning
Initial| Targeted for the first public release.
Near-term| Targeted for an early expansion after the initial release.
Later| Recognized future capability without a committed delivery milestone.
Deferred| Explicitly postponed pending a decision, dependency, validation, or separate specification.
Out of scope| Not part of the current product direction.

A phase is a planning classification, not an implementation authorization.

3.4 Requirement status

Status| Meaning
Proposed| Identified as a candidate requirement. Not approved for implementation.
In Review| Under active review for completeness, feasibility, consistency, and acceptance.
Accepted| Approved as a valid product requirement.
Deferred| Not approved for the current delivery commitment. A future review is required.
Rejected| Reviewed and explicitly determined not to be a product requirement.

Only "Accepted" requirements may be considered for implementation. An accepted requirement must also be included in an approved release scope before it becomes a release commitment.

All requirements in this revision are initially marked "Proposed". Their presence in this document does not imply approval.

3.5 Acceptance criteria

Every accepted requirement must be verifiable.

Acceptance criteria must:

- Describe observable system behavior or a measurable quality attribute.
- Identify relevant actors and authorization conditions.
- Define expected outcomes for valid and invalid inputs.
- Include relevant negative and boundary cases.
- Identify dependencies where verification requires another capability.
- Avoid relying on undocumented assumptions.

Detailed test cases, fixtures, and automation belong in test plans. Requirement-level acceptance criteria belong here or in a directly referenced specification.

3.6 Atomicity

Each requirement should describe one independently verifiable capability or constraint.

Compound requirements should be split when their parts can be independently accepted, rejected, prioritized, or delivered.

3.7 Cross-cutting requirements

Security, privacy, authorization, auditability, and accessibility apply across all relevant product areas. They must not be treated as optional because a feature belongs to a different functional area.

3.8 Requirement changes

Changes to an accepted requirement must be reviewed for effects on:

- Product vision alignment.
- Release scope.
- Dependencies.
- User journeys.
- Domain ownership.
- Acceptance criteria.
- Security, privacy, and compliance.
- Existing tests and historical records.

---

4. Actors and Roles

4.1 Individual actors

Actor| Description
Visitor| Unauthenticated user exploring publicly available content.
Account holder| Authenticated user with an account on EngHub.
Learner| Account holder participating in educational activities.
Educator| Account holder authorized to create or deliver educational content.
Assessor| Account holder authorized to evaluate assessments and evidence.
Professional| Account holder maintaining a professional identity, portfolio, or competency record.
Mentor| Professional participating in a mentorship relationship.
Researcher| Account holder participating in research activities.
Entrepreneur| Account holder developing or offering products, services, or innovations.
Administrator| Account holder with assigned platform or organizational administrative authority.

An individual may hold multiple roles simultaneously. Registration must not permanently restrict an account to one professional or educational role.

4.2 Organizational actors

Actor| Description
Educational institution| University, college, or training provider.
Employer| Organization offering employment opportunities.
Client| Organization or individual seeking professional services.
Research institution| Organization sponsoring or conducting research.
Industry partner| Organization supporting challenges, funding, or collaboration.
Professional association| Organization providing professional recognition or community services.
Government or NGO| Public institution or non-governmental organization participating in development programs.

4.3 Authorization principle

An actor label does not itself grant access. Authorization must be based on explicit permissions, resource ownership, organizational membership, assigned responsibilities, and applicable policies.

---

5. Functional Requirements

5.1 Identity and Account Management ("IDN")

Purpose: Provide secure identity and account lifecycle capabilities for individuals using EngHub.

ID| Requirement| Priority| Phase| Status
FR-IDN-001| Visitors can register an account using a verified email address and password.| Must| Initial| Proposed
FR-IDN-002| Visitors can register or sign in using at least one federated identity provider through a supported standard protocol.| Should| Initial| Proposed
FR-IDN-003| Account holders can authenticate using their registered credentials.| Must| Initial| Proposed
FR-IDN-004| Account holders can enable multi-factor authentication.| Must| Initial| Proposed
FR-IDN-005| Account holders can recover account access through a documented recovery process.| Must| Initial| Proposed
FR-IDN-006| Account holders can update their identity information, including name, contact details, locale, and time zone.| Must| Initial| Proposed
FR-IDN-007| Account holders can view and manage active sessions.| Should| Initial| Proposed
FR-IDN-008| Account holders can change their password and receive notifications about security-relevant account events.| Must| Initial| Proposed
FR-IDN-009| Account holders can control the visibility of supported identity attributes.| Must| Initial| Proposed
FR-IDN-010| Account holders can request account deletion in accordance with the applicable privacy and retention policies.| Must| Initial| Proposed
FR-IDN-011| Administrators can suspend or deactivate accounts through a documented and auditable process.| Must| Initial| Proposed
FR-IDN-012| The system prevents duplicate account registration for the same verified email address.| Must| Initial| Proposed

Acceptance considerations:

- Registration must reject invalid email addresses, weak or invalid credentials, and duplicate verified addresses.
- Account recovery must not disclose whether an arbitrary email address has an account.
- Session management must allow users to identify and revoke active sessions.
- Account deletion must distinguish personal data eligible for deletion from records subject to lawful retention.
- MFA enrollment, challenge, recovery, and removal must be tested.
- Administrative suspension must not silently erase historical records.

5.2 Organizations ("ORG")

Purpose: Support institutional identity, membership, and organizational governance.

ID| Requirement| Priority| Phase| Status
FR-ORG-001| Authorized account holders can register an organization profile with a name, description, type, and contact information.| Must| Initial| Proposed
FR-ORG-002| Organizations can be associated with one or more organizational categories.| Must| Initial| Proposed
FR-ORG-003| Organization administrators can invite account holders to become members.| Must| Initial| Proposed
FR-ORG-004| Organization administrators can assign roles and permissions to members.| Must| Initial| Proposed
FR-ORG-005| Organizations can define their public profile and visibility settings.| Should| Initial| Proposed
FR-ORG-006| Organizations can request institutional verification through a documented verification workflow.| Should| Near-term| Proposed
FR-ORG-007| Organization membership and role changes are recorded in the audit log.| Must| Initial| Proposed
FR-ORG-008| An account holder can belong to multiple organizations simultaneously.| Must| Initial| Proposed
FR-ORG-009| Organization administrators can delegate administrative responsibilities to other members.| Should| Initial| Proposed
FR-ORG-010| Organizations can be deactivated or archived without deleting historical records required for audit or compliance.| Must| Initial| Proposed

Acceptance considerations:

- Organization registration must not automatically confer verified status.
- Invitations must support expiration, revocation, and duplicate-invitation handling.
- Membership permissions must be scoped to the relevant organization.
- Members who leave an organization must lose access granted solely through that membership.
- Organization verification must identify the verification authority, evidence requirements, decision process, and status lifecycle before implementation.
- Organization verification is not part of the initial release unless separately approved through "scope.md".

5.3 Taxonomy and Competencies ("TAX")

Purpose: Provide a shared classification system for disciplines, subject areas, topics, concepts, competencies, and learning outcomes.

ID| Requirement| Priority| Phase| Status
FR-TAX-001| The system supports disciplines as top-level classifications.| Must| Initial| Proposed
FR-TAX-002| Disciplines contain subject areas, topics, and concepts in a governed hierarchy.| Must| Initial| Proposed
FR-TAX-003| The system supports competency frameworks that define capabilities and measurable learning outcomes.| Must| Initial| Proposed
FR-TAX-004| Competency frameworks are versioned, and historical versions remain readable for traceability.| Must| Initial| Proposed
FR-TAX-005| Each discipline can define its own taxonomy, competency framework, and learning outcome structure.| Must| Initial| Proposed
FR-TAX-006| The system supports prerequisite relationships between competencies and learning outcomes.| Should| Initial| Proposed
FR-TAX-007| Taxonomy changes are recorded with an author, timestamp, and reason.| Must| Initial| Proposed
FR-TAX-008| Authorized administrators can create, edit, and retire taxonomy entries through a governed workflow.| Must| Initial| Proposed
FR-TAX-009| Taxonomy entries can be referenced by education, assessment, and credential records.| Must| Initial| Proposed
FR-TAX-010| Disciplines can be deactivated without deleting associated historical records.| Should| Initial| Proposed

Acceptance considerations:

- Historical framework versions must remain resolvable by records that reference them.
- Retired taxonomy entries must not be available for new assignments unless policy explicitly permits them.
- Invalid, cyclic, or self-referencing prerequisite relationships must be rejected.
- Taxonomy changes must preserve the integrity of existing learning and assessment records.
- Discipline-specific structures must not require every discipline to use identical competency definitions.

5.4 Education and Learning ("EDU")

Purpose: Provide the structural foundation for courses, learning paths, educational resources, and enrollment.

ID| Requirement| Priority| Phase| Status
FR-EDU-001| Educators can create courses with a title, description, discipline, and target competency alignment.| Must| Initial| Proposed
FR-EDU-002| Courses are organized into modules and lessons.| Must| Initial| Proposed
FR-EDU-003| Educators can attach educational resources, including text, documents, media, and links, to lessons.| Must| Initial| Proposed
FR-EDU-004| Educators can define learning paths composed of ordered courses, modules, or activities.| Must| Initial| Proposed
FR-EDU-005| Learning paths can be aligned with competency frameworks and learning outcomes.| Must| Initial| Proposed
FR-EDU-006| Courses and learning paths are versioned. Published versions are immutable, and changes produce new versions.| Must| Initial| Proposed
FR-EDU-007| Educational content passes through a governance and review workflow before publication.| Must| Initial| Proposed
FR-EDU-008| The system provides a catalog of published courses, learning paths, and resources that visitors can browse and search.| Must| Initial| Proposed
FR-EDU-009| The catalog supports filtering by discipline, subject area, level, and competency alignment.| Must| Initial| Proposed
FR-EDU-010| Learners can enroll in courses and learning paths according to their enrollment rules.| Must| Initial| Proposed
FR-EDU-011| Enrollment records track learner progress through modules and lessons.| Must| Initial| Proposed
FR-EDU-012| Learners can access enrolled content and resume from their last recorded progress point.| Must| Initial| Proposed
FR-EDU-013| Educators can view enrollment and progress for courses they own or are authorized to administer.| Should| Initial| Proposed
FR-EDU-014| Educators can define prerequisites for courses and learning paths.| Should| Initial| Proposed
FR-EDU-015| Educational providers can manage organizational ownership of their courses and catalogs.| Must| Initial| Proposed
FR-EDU-016| Learners can leave a course or learning path while retaining the applicable enrollment history.| Should| Initial| Proposed

Acceptance considerations:

- Unpublished content must not appear in public catalog results.
- A published version must remain unchanged after a new version is created.
- Enrollment must enforce the applicable enrollment mode and prerequisites.
- Duplicate enrollment requests must not create duplicate active enrollment records.
- Learners must not access restricted content through direct URLs or manipulated identifiers.
- Progress must remain associated with the content version used by the learner.
- Catalog discovery must respect provider ownership, publication status, and visibility rules.

5.5 Learning Experience ("LRN")

Purpose: Connect theoretical knowledge with practical application through activities, laboratories, simulations, projects, and instructor-led delivery.

ID| Requirement| Priority| Phase| Status
FR-LRN-001| The system supports interactive lessons with exercises and activities.| Must| Initial| Proposed
FR-LRN-002| The system supports practical laboratories and simulations.| Should| Initial| Proposed
FR-LRN-003| The system supports engineering and technology projects as structured learning activities.| Must| Initial| Proposed
FR-LRN-004| Learning activities can be associated with the competencies they develop and the evidence they produce.| Must| Initial| Proposed
FR-LRN-005| Learners can submit practical activity outputs, including files, text, and links.| Must| Initial| Proposed
FR-LRN-006| The system supports instructor-led learning experiences with scheduled sessions or delivered content.| Should| Initial| Proposed
FR-LRN-007| The system records learner activity progress and completion.| Must| Initial| Proposed
FR-LRN-008| Practical activity definitions can specify discipline-specific requirements, tools, files, and environments.| Must| Initial| Proposed
FR-LRN-009| Learners can receive feedback on submitted activities from educators or automated evaluation.| Should| Initial| Proposed
FR-LRN-010| Practical activity definitions are versioned alongside the parent course or learning path.| Must| Initial| Proposed

Acceptance considerations:

- A software exercise, electronics laboratory, civil engineering project, and agricultural field activity must be representable without forcing identical delivery models.
- Activity submissions must be validated against their declared requirements.
- Invalid or incomplete submissions must produce actionable feedback.
- A learner's historical activity record must retain the version of the activity used.
- Activity completion must not automatically imply competency verification.

5.6 Assessment and Evidence ("ASM")

Purpose: Enable structured evaluation of knowledge and demonstrated capability through assessments, evidence collection, and verification.

ID| Requirement| Priority| Phase| Status
FR-ASM-001| Educators can define assessments with a description, competency alignment, and evaluation method.| Must| Initial| Proposed
FR-ASM-002| Assessments can be automated, human-evaluated, or use both methods.| Must| Initial| Proposed
FR-ASM-003| Assessments use versioned rubrics with defined criteria and scoring scales.| Must| Initial| Proposed
FR-ASM-004| Learners can submit assessment attempts with the required artifacts.| Must| Initial| Proposed
FR-ASM-005| The system supports project-based assessment with structured deliverables.| Should| Initial| Proposed
FR-ASM-006| Evidence submitted as part of an assessment is stored with provenance, including author, timestamp, source, and context.| Must| Initial| Proposed
FR-ASM-007| Authorized assessors can review submissions and record evaluation decisions.| Must| Initial| Proposed
FR-ASM-008| Assessors must be authorized for the relevant discipline and assessment type before evaluating.| Must| Initial| Proposed
FR-ASM-009| Learners can raise competency claims based on completed assessments and evidence.| Must| Initial| Proposed
FR-ASM-010| Competency claims pass through a verification workflow with defined reviewers and outcomes.| Must| Initial| Proposed
FR-ASM-011| The system distinguishes self-declared, evaluated, and independently verified competency records.| Must| Initial| Proposed
FR-ASM-012| The system supports appeals and reassessment of evaluation decisions.| Should| Near-term| Proposed
FR-ASM-013| Assessment results include a visible competency level or status consistent with the applicable rubric.| Must| Initial| Proposed
FR-ASM-014| Reuse of the same evidence for unrelated competency claims requires an explicit, auditable justification.| Should| Initial| Proposed

Acceptance considerations:

- Assessment definitions and rubrics must be versioned.
- An assessment attempt must reference the exact assessment and rubric versions used.
- Evidence must distinguish the submitted artifact from the claim it supports.
- Evidence provenance must not be silently overwritten.
- Assessors must not evaluate submissions outside their assigned authority.
- A competency decision must identify its evaluation basis and responsible reviewer or evaluation process.
- A learner must be able to distinguish self-declared capability from evaluated and independently verified capability.
- Assessment results must not imply professional licensure or statutory authorization.
- Reassessment must preserve previous decisions and their history.

5.7 Credentials ("CRD")

Purpose: Make verified achievements and competencies demonstrable through digital credentials.

ID| Requirement| Priority| Phase| Status
FR-CRD-001| Authorized educators and organizations can define credentials aligned with competencies and assessment outcomes.| Should| Near-term| Proposed
FR-CRD-002| The system issues digital credentials to learners who meet defined eligibility criteria.| Should| Near-term| Proposed
FR-CRD-003| Credentials include the holder, issuing body, achievement, issue date, and unique identifier.| Should| Near-term| Proposed
FR-CRD-004| Credentials can be verified by third parties through a controlled verification mechanism.| Should| Near-term| Proposed
FR-CRD-005| Credentials support expiration, renewal, and revocation with audit records.| Should| Near-term| Proposed
FR-CRD-006| The system can record external credentials earned outside EngHub while distinguishing their verification status.| Should| Near-term| Proposed
FR-CRD-007| Credential verification discloses only information permitted by the credential holder, issuer, and applicable policy.| Must| Near-term| Proposed

Acceptance considerations:

- Credential issuance must be traceable to the eligibility decision and issuing authority.
- Credential identifiers must be unique and resistant to enumeration.
- Revoked, expired, or superseded credentials must not be represented as currently valid.
- Public verification must not expose private assessment records, personal contact information, or financial information.
- A credential recorded from an external source must not be presented as independently verified unless the verification process supports that claim.
- Credential privacy requirements apply whenever credential records or verification endpoints are introduced, regardless of delivery phase.

5.8 Professional Development ("PRO")

Purpose: Help individuals establish professional identities, build portfolios, and access professional relationships.

ID| Requirement| Priority| Phase| Status
FR-PRO-001| Account holders can create a professional profile with a headline, summary, discipline, and professional interests.| Must| Initial| Proposed
FR-PRO-002| Professional profiles distinguish self-declared information, evaluated achievements, verified competencies, and externally recognized qualifications.| Must| Initial| Proposed
FR-PRO-003| Account holders can build portfolios composed of projects, evidence, and achievements.| Must| Initial| Proposed
FR-PRO-004| Portfolio items can link to evidence, credentials, and completed activities.| Must| Initial| Proposed
FR-PRO-005| Account holders control the visibility of each profile and portfolio section.| Must| Initial| Proposed
FR-PRO-006| Account holders can record work experience and education history.| Must| Initial| Proposed
FR-PRO-007| The system supports developmental mentorship relationships between mentors and mentees.| Should| Near-term| Proposed
FR-PRO-008| Professional networking features allow account holders to connect, follow, or become discoverable according to visibility settings.| Should| Near-term| Proposed
FR-PRO-009| Professional profiles are discoverable through search subject to visibility and authorization settings.| Must| Initial| Proposed
FR-PRO-010| Account holders can designate portfolio items as private, unlisted, or public.| Must| Initial| Proposed

Acceptance considerations:

- A professional profile must remain distinct from an authentication account.
- Users must be able to distinguish self-declared claims from evaluated or verified achievements.
- Portfolio visibility must be enforced consistently across direct access, search, APIs, and shared links.
- Unlisted content must not appear in public discovery.
- Portfolio publication must respect ownership, licensing, confidentiality, and collaboration permissions.
- Developmental mentorship must be distinguished from paid mentorship or professional advisory services. Paid services belong to the economic-participation requirements and require separate commercial terms.

5.9 Economic Opportunities ("OPP")

Purpose: Enable learners and professionals to discover opportunities for employment, professional services, research participation, and other forms of economic participation.

This section defines the foundational opportunity-discovery capabilities. Commercial engagement, transaction processing, payment infrastructure, and dispute management require a dedicated specification.

ID| Requirement| Priority| Phase| Status
FR-OPP-001| Authorized organizations and individuals can publish opportunity postings in defined categories, including employment, freelance services, paid mentorship, and research participation.| Must| Initial| Proposed
FR-OPP-002| Opportunity postings include the role or service, requirements, competency alignment, compensation information where applicable, and duration.| Must| Initial| Proposed
FR-OPP-003| Visitors and account holders can discover published opportunities through browsing and search.| Must| Initial| Proposed
FR-OPP-004| Opportunity discovery supports filtering by category, discipline, competency requirements, location, and remote status.| Must| Initial| Proposed
FR-OPP-005| Opportunity postings distinguish publisher-declared requirements from eligibility criteria independently verified by an identified authority.| Must| Initial| Proposed
FR-OPP-006| The platform displays a clear disclaimer that competency scores, recommendations, and matching do not guarantee hiring or commercial success.| Must| Initial| Proposed
FR-OPP-007| Individual applicants can express interest in an opportunity and provide a proposal or application.| Should| Near-term| Proposed
FR-OPP-008| Organizations can review applications and record candidate-selection decisions through a documented process.| Should| Near-term| Proposed
FR-OPP-009| Opportunity postings are moderated to address fraudulent, misleading, unsafe, or prohibited listings.| Must| Initial| Proposed
FR-OPP-010| Opportunities can be closed, withdrawn, or archived with an auditable record.| Must| Initial| Proposed
FR-OPP-012| Advanced eligibility matching and automated proposal generation require separate validation of matching quality, explainability, and fairness before implementation.| Could| Deferred| Proposed

Acceptance considerations:

- Opportunity publishers must be identifiable and authorized to publish on behalf of an organization.
- A listing must identify its category, relevant requirements, and applicable terms.
- Publisher-declared requirements must not be represented as independently verified.
- Any independently verified eligibility criterion must identify its verification source and scope.
- The system must not infer professional licensure, legal eligibility, or employment suitability solely from a competency score.
- The disclaimer must be visible on both opportunity search results and individual posting views.
- Users must be able to report suspicious or prohibited listings.
- Moderation decisions must be auditable and subject to the applicable governance process.
- Closing or withdrawing a listing must not erase historical records.

Economic participation boundaries:

Initial opportunity support covers publication, discovery, filtering, moderation, and transparent listing information.

The following capabilities are not included in the initial release unless separately approved:

- Application and proposal management.
- Employer review and candidate selection workflows.
- Automated eligibility decisions and advanced matching.
- Contract creation and agreement management.
- Payment processing, escrow, payouts, and refunds.
- Tax calculation and financial reporting.
- Commercial dispute resolution.

These capabilities must be specified in "docs/product/economic-participation.md" before implementation.

5.10 Community and Collaboration ("COM")

Purpose: Create an integrated environment where individuals and organizations exchange knowledge, solve problems, and collaborate.

ID| Requirement| Priority| Phase| Status
FR-COM-001| The system supports learning and engineering communities with membership management.| Must| Initial| Proposed
FR-COM-002| Community members can participate in technical discussions and question-and-answer activities.| Must| Initial| Proposed
FR-COM-003| Community members can publish and maintain technical knowledge resources.| Should| Initial| Proposed
FR-COM-004| The system supports collaborative workspaces for engineering projects, allowing multiple participants to work on shared tasks and deliverables.| Should| Near-term| Proposed
FR-COM-005| Collaborative workspaces support tasks, milestones, discussions, and shared file storage.| Should| Near-term| Proposed
FR-COM-006| The system supports research communities with publication and reference management.| Could| Later| Proposed
FR-COM-007| The system supports workshops, conferences, competitions, and technical events.| Could| Later| Proposed
FR-COM-008| Community content can be reported and moderated through a documented moderation process.| Must| Initial| Proposed
FR-COM-009| Community rules and moderation actions are recorded with reviewer, timestamp, and reason.| Must| Initial| Proposed
FR-COM-010| Community participation can connect to learning, professional development, and opportunity records where appropriate.| Should| Initial| Proposed
FR-COM-011| The system distinguishes voluntary community contributions from paid professional services.| Must| Initial| Proposed

Acceptance considerations:

- Community membership and content permissions must be enforced consistently.
- Users must be able to report content that violates community rules.
- Moderation actions must preserve an auditable record.
- Community contributions must not automatically be represented as paid work or verified professional capability.
- Accepted answers must not automatically be represented as independently verified technical facts.
- Collaborative project ownership, authorship, file access, and contribution history must be preserved.
- Research-related content must respect authorship, attribution, licensing, and applicable research integrity requirements.

5.11 Discovery and Search ("SRC")

Purpose: Provide permission-aware discovery across education, professional, community, and opportunity content.

ID| Requirement| Priority| Phase| Status
FR-SRC-001| The system provides unified search across education, taxonomy, communities, professional profiles, and opportunities.| Must| Initial| Proposed
FR-SRC-002| Search results respect the visibility and authorization settings of each object.| Must| Initial| Proposed
FR-SRC-003| Search results can be filtered by content type, discipline, and relevance.| Must| Initial| Proposed
FR-SRC-004| Search indexing and retrieval must not expose private or restricted content to unauthorized users.| Must| Initial| Proposed
FR-SRC-005| The system supports recommendations based on discipline, competency alignment, and permitted user activity.| Should| Near-term| Proposed
FR-SRC-006| Recommendations must not be presented as guarantees of outcomes, eligibility, or opportunity success.| Must| Initial| Proposed

Acceptance considerations:

- Unauthorized users must not retrieve restricted objects through search.
- Search indexing must respect changes to object visibility and authorization.
- Search results must not disclose restricted metadata through snippets, facets, counts, or autocomplete.
- Recommendations must be distinguishable from verified eligibility or professional evaluation.
- Users must not be penalized solely because they have limited platform activity or incomplete profiles.

5.12 Notifications ("NTF")

Purpose: Inform users of relevant events without exposing sensitive information or creating unnecessary notification pressure.

ID| Requirement| Priority| Phase| Status
FR-NTF-001| The system sends notifications for security-relevant events, including new-device authentication and password changes.| Must| Initial| Proposed
FR-NTF-002| The system sends notifications for relevant assessment, credential, and opportunity state changes.| Should| Initial| Proposed
FR-NTF-003| Users can configure notification preferences by category.| Should| Initial| Proposed
FR-NTF-004| Notifications are delivered through documented channels, including in-app and email delivery.| Must| Initial| Proposed
FR-NTF-005| Notifications never include passwords, authentication secrets, or sensitive environment values.| Must| Initial| Proposed

Acceptance considerations:

- Notification delivery must respect user preferences where legally and operationally permitted.
- Security-critical notifications must not be disabled where doing so would undermine account protection.
- Duplicate event processing must not create uncontrolled duplicate notifications.
- Notifications must not expose private information to unintended recipients.
- Failed delivery must be observable without exposing notification secrets.

5.13 Administration and Governance ("ADM")

Purpose: Provide platform administration, policy management, and governance capabilities.

ID| Requirement| Priority| Phase| Status
FR-ADM-001| Platform administrators can manage user accounts, organizations, and content through a governed administrative interface.| Must| Initial| Proposed
FR-ADM-002| Administrative actions are recorded in the audit log with actor, timestamp, action, and target.| Must| Initial| Proposed
FR-ADM-003| The system supports versioned policy management for moderation rules, content review requirements, and visibility defaults.| Must| Initial| Proposed
FR-ADM-004| Administrators can configure discipline-specific governance settings.| Should| Initial| Proposed
FR-ADM-005| The system supports a documented appeal and complaint workflow for administrative actions.| Should| Near-term| Proposed
FR-ADM-006| Administrative roles follow least privilege, and elevated access requires explicit assignment and auditability.| Must| Initial| Proposed
FR-ADM-007| The system supports content takedown and rights-holder complaint processes.| Must| Initial| Proposed

Acceptance considerations:

- Administrative access must be restricted by assigned permissions.
- High-impact administrative actions must require appropriate authorization.
- Policy changes must retain version history and an accountable actor.
- Takedown requests must have a documented review and decision process.
- Administrative actions must not silently bypass audit requirements.

5.14 Audit and Reporting ("AUD")

Purpose: Preserve accountability and support operational reporting.

ID| Requirement| Priority| Phase| Status
FR-AUD-001| The system records audit events for authentication, authorization, administrative actions, and security-relevant events.| Must| Initial| Proposed
FR-AUD-002| Audit records are tamper-evident and retain the actor, timestamp, action, and target where applicable.| Must| Initial| Proposed
FR-AUD-003| Audit records are retained according to an approved retention policy.| Must| Initial| Proposed
FR-AUD-004| The system provides operational reporting for administrators on platform activity.| Should| Initial| Proposed
FR-AUD-005| Reports do not expose personal data beyond what the requesting administrator is authorized to access.| Must| Initial| Proposed

Acceptance considerations:

- Audit records must not be silently modified or deleted by ordinary application users.
- Audit events must include enough context to investigate relevant actions without unnecessarily storing sensitive payloads.
- Retention and deletion must account for legal obligations, security investigations, and historical record integrity.
- Reports must enforce the same authorization boundaries as the underlying data.
- Audit access must itself be auditable where required.

5.15 Media and Storage ("MED")

Purpose: Store and manage files, media, evidence, and project artifacts.

ID| Requirement| Priority| Phase| Status
FR-MED-001| The system supports uploading and storing files as part of educational, assessment, professional, and collaborative workflows.| Must| Initial| Proposed
FR-MED-002| Uploaded files are associated with the object that references them, such as a lesson, assessment submission, portfolio item, community post, or collaborative workspace.| Must| Initial| Proposed
FR-MED-003| The system enforces file type, size, and content validation on upload.| Must| Initial| Proposed
FR-MED-004| Files inherit the visibility and authorization requirements of their parent object.| Must| Initial| Proposed
FR-MED-005| The system supports file deletion according to the approved retention policy.| Must| Initial| Proposed
FR-MED-006| Media access is logged for audit purposes where required.| Should| Initial| Proposed

Acceptance considerations:

- Uploads must reject unsupported, oversized, malformed, or prohibited files.
- File access must not bypass parent-object authorization.
- Direct file URLs must not expose restricted content.
- Deletion must account for references, retention obligations, and evidence integrity.
- File metadata must not be treated as proof of authorship or authenticity.

---

6. Non-Functional Requirements

Non-functional requirements define quality attributes and cross-cutting constraints. They apply to the relevant product capabilities regardless of the functional requirement area.

The priority and status columns follow the conventions in Section 3. All requirements in this revision remain "Proposed".

6.1 Security ("SEC")

ID| Requirement| Priority| Status
NFR-SEC-001| All communication between clients and the platform uses appropriately configured encrypted transport.| Must| Proposed
NFR-SEC-002| Authentication credentials are stored using a strong, salted, adaptive password-hashing function.| Must| Proposed
NFR-SEC-003| Authorization decisions are enforced by a trusted policy layer and cannot rely solely on client-controlled parameters.| Must| Proposed
NFR-SEC-004| The platform enforces least privilege for all roles, including administrators.| Must| Proposed
NFR-SEC-005| The platform applies rate limiting and abuse protection to authentication, search, and public endpoints.| Must| Proposed
NFR-SEC-006| Security-relevant events, including authentication failures, privilege changes, and credential issuance, are logged.| Must| Proposed
NFR-SEC-007| The platform maintains a documented vulnerability disclosure and response process.| Must| Proposed
NFR-SEC-008| The platform validates input and encodes output to mitigate injection and cross-site scripting vulnerabilities.| Must| Proposed

Verification: Security testing must include unauthorized access, privilege escalation, session abuse, injection, cross-site scripting, brute-force attempts, and direct-object-reference attacks.

6.2 Privacy ("PRV")

ID| Requirement| Priority| Status
NFR-PRV-001| The platform applies purpose limitation and data minimization across personal data processing.| Must| Proposed
NFR-PRV-002| Users can access, export, and request deletion of their personal data in accordance with applicable policy and law.| Must| Proposed
NFR-PRV-003| Visibility settings on profiles, portfolios, and evidence are enforced across search, verification, API, and direct-access paths.| Must| Proposed
NFR-PRV-004| Credential verification discloses only information permitted by the holder, issuer, and applicable policy whenever credential verification is provided.| Must| Proposed
NFR-PRV-005| Private assessment records and financial data are not exposed to unauthorized parties through any interface.| Must| Proposed
NFR-PRV-006| Personal data and records are retained according to documented retention schedules and applicable legal obligations.| Must| Proposed
NFR-PRV-007| Cross-border data processing follows applicable legal requirements documented in the compliance specification.| Must| Proposed

Verification: Privacy testing must include unauthorized access through search, direct links, APIs, exports, notifications, reports, and public verification interfaces.

6.3 Performance ("PRF")

ID| Requirement| Priority| Status
NFR-PRF-001| Interactive read operations complete within 2 seconds at the 95th percentile under a documented nominal workload.| Must| Proposed
NFR-PRF-002| Search queries return initial results within 2 seconds at the 95th percentile under a documented nominal workload.| Must| Proposed
NFR-PRF-003| File uploads enforce documented size limits and provide users with upload progress and failure feedback.| Must| Proposed
NFR-PRF-004| Supported bulk operations provide progress reporting and a defined cancellation or recovery behavior.| Should| Proposed

Measurement requirements:

- The architecture and test plans must define the nominal workload, dataset size, request mix, environment, and measurement method.
- Performance results must report percentile latency, error rate, and test duration.
- File upload performance must be measured against documented file-size and network conditions.
- The 2-second targets must not be treated as verified until the measurement environment is defined.

6.4 Availability ("AVL")

ID| Requirement| Priority| Status
NFR-AVL-001| The platform targets monthly availability of at least 99.5%, excluding approved and documented planned maintenance windows.| Must| Proposed
NFR-AVL-002| Planned maintenance windows are communicated in advance and minimized in duration.| Must| Proposed
NFR-AVL-003| The platform provides a documented service-status and incident-notification process.| Must| Proposed

Measurement requirements:

- Availability must be measured using a documented service-level measurement method.
- The measurement window, monitored endpoints, excluded events, and monitoring source must be defined.
- Planned maintenance exclusions must be documented and must not be used to conceal unplanned service failures.
- Incident records must preserve detection, response, and resolution timestamps.

6.5 Scalability ("SCL")

ID| Requirement| Priority| Status
NFR-SCL-001| The application architecture supports horizontal scaling of stateless application workloads without requiring application-code changes solely to add equivalent capacity.| Must| Proposed
NFR-SCL-002| The platform supports documented initial capacity targets defined in the architecture and performance plans.| Must| Proposed
NFR-SCL-003| Long-running operations, including bulk processing and large file handling, do not cause unacceptable degradation of interactive workloads under the documented workload model.| Should| Proposed

Verification: Capacity testing must use documented user, request, data-volume, and concurrency assumptions. The architecture must identify scaling constraints and stateful dependencies.

6.6 Accessibility ("ACC")

ID| Requirement| Priority| Status
NFR-ACC-001| Public-facing pages conform to WCAG 2.2 Level AA.| Must| Proposed
NFR-ACC-002| Authenticated interfaces conform to WCAG 2.2 Level AA. Any approved exception must have a documented rationale and remediation plan.| Must| Proposed
NFR-ACC-003| Educational content supports accessible delivery, including captions, transcripts, and alternative text where applicable to the content type.| Should| Proposed

Verification: Accessibility evaluation must include automated checks and manual testing of keyboard navigation, focus behavior, semantic structure, contrast, form labels, error feedback, and assistive-technology compatibility.

6.7 Interoperability ("INT")

ID| Requirement| Priority| Status
NFR-INT-001| The platform supports external identity-provider integration through established protocols, including OAuth 2.0 and OpenID Connect where applicable.| Must| Proposed
NFR-INT-002| The platform provides documented and access-controlled APIs for approved third-party integrations.| Should| Proposed
NFR-INT-003| The platform adopts relevant educational and professional data interoperability standards where justified by product needs and documented.| Should| Proposed

Verification: Each adopted standard must identify its supported version, implementation profile, conformance expectations, and interoperability test method.

6.8 Observability ("OBS")

ID| Requirement| Priority| Status
NFR-OBS-001| The platform emits structured logs, metrics, and traces sufficient for operational diagnosis.| Must| Proposed
NFR-OBS-002| Errors are reported with enough context to investigate failures without exposing secrets or unnecessary personal data.| Must| Proposed
NFR-OBS-003| The platform supports alerting on critical operational conditions, including errors, latency, and availability.| Must| Proposed

Verification: Operational tests must demonstrate detection and diagnosis of representative authentication, authorization, application, storage, and integration failures.

6.9 Compliance ("CMP")

ID| Requirement| Priority| Status
NFR-CMP-001| The platform supports applicable data protection obligations, including documented retention, deletion, and portability processes.| Must| Proposed
NFR-CMP-002| The platform preserves records required for applicable legal, tax, financial, and professional obligations.| Must| Proposed
NFR-CMP-003| The platform maintains a documented mapping of applicable jurisdiction-specific legal and regulatory requirements.| Must| Proposed

Verification: Compliance requirements must identify applicable jurisdictions, responsible owners, evidence of compliance, and review frequency. Legal applicability must be established through qualified review rather than inferred from a technical implementation.

6.10 Maintainability ("MNT")

ID| Requirement| Priority| Status
NFR-MNT-001| The platform maintains clear module boundaries and explicit ownership of each domain.| Must| Proposed
NFR-MNT-002| Significant architectural decisions are documented in Architecture Decision Records.| Must| Proposed
NFR-MNT-003| The platform provides documented deployment, upgrade, backup, recovery, and rollback procedures.| Must| Proposed
NFR-MNT-004| Automated tests cover critical workflows, authorization boundaries, and regression risks.| Must| Proposed

Verification: Engineering reviews must confirm that module ownership, dependency direction, test coverage, and operational procedures remain documented and maintainable.

---

7. Constraints and Assumptions

7.1 Product constraints

1. Regulatory boundaries: Some disciplines and opportunity categories are subject to professional licensing, safety, labor, and other regulation. EngHub must not imply authorization, licensure, or eligibility beyond what has been established.
2. Privacy: Personal data processing must follow applicable privacy requirements and documented platform policies.
3. Professional boundary: EngHub is not automatically an accrediting body, licensing authority, employer, or guarantor of professional outcomes.
4. Economic participation: Advanced commercial workflows require dedicated requirements, legal review, and validated business rules before implementation.
5. Interoperability: Established standards should be adopted where they provide meaningful interoperability and do not create unjustified complexity.
6. Content ownership: Educational and professional content must respect ownership, licensing, attribution, and usage permissions.
7. Evidence integrity: Evidence, evaluation decisions, and competency claims must retain their provenance and historical context.
8. Discipline diversity: The platform must support discipline-specific learning and evaluation without assuming that all engineering disciplines use identical methods.

7.2 Assumptions

1. Identity verification: The initial release verifies email addresses. Identity-document verification is not assumed.
2. Moderation: Initial community and opportunity capabilities require documented moderation workflows. Sophisticated automated abuse detection may be introduced later.
3. Data residency: The initial deployment may use a single jurisdiction, subject to a documented legal and operational assessment.
4. Payments and taxes: The initial release does not process payments, escrow, or tax obligations.
5. Discipline activation: Not all disciplines in the product vision must be active in the initial release. Activation is governed by release scope.
6. External partnerships: Institutional verification and some credential interoperability capabilities may depend on external partnerships.
7. Verification authority: A platform role alone does not establish a person's expertise or authority to verify a competency.
8. External qualifications: Recording an external qualification does not automatically establish its authenticity or recognition.

---

8. Release Scope Boundaries

8.1 Initial release capability areas

The following capability areas are proposed for initial-release consideration. Their final inclusion requires approval in "docs/product/scope.md".

1. Identity and account management ("IDN"): Registration, authentication, account recovery, profile information, and privacy controls.
2. Organizational foundations ("ORG"): Organization registration, membership, roles, and basic administration. Institutional verification is excluded from the initial commitment.
3. Taxonomy and competencies ("TAX"): Discipline classification, taxonomy governance, and versioned competency frameworks.
4. Education and catalog ("EDU"): Courses, learning paths, educational resources, catalog discovery, and enrollment.
5. Learning experience ("LRN"): Lessons, activities, practical projects, progress tracking, and foundational laboratory support where feasible.
6. Assessment and evidence ("ASM"): Assessment definitions, evidence collection, evaluation, competency claims, and foundational verification workflows.
7. Professional development ("PRO"): Professional profiles, portfolios, experience history, and visibility controls.
8. Community and knowledge exchange ("COM"): Communities, discussions, Q&A, knowledge resources, and moderation.
9. Basic opportunity discovery ("OPP"): Opportunity publication, browsing, filtering, moderation, and transparent listing information.
10. Platform foundations ("SRC", "NTF", "ADM", "AUD", "MED"): Search, notifications, administration, audit, and media management.
11. Cross-cutting quality attributes: Security, privacy, accessibility, observability, and maintainability requirements approved for the initial release.

8.2 Deferred capabilities

The following capabilities are not part of the proposed initial-release boundary:

- Institutional verification workflows ("FR-ORG-006").
- Digital credential definition, issuance, and public verification ("CRD").
- Advanced credential interoperability and external credential verification.
- Appeals and reassessment workflows ("FR-ASM-012").
- Developmental mentorship and professional networking ("FR-PRO-007", "FR-PRO-008").
- Opportunity applications and proposal management ("FR-OPP-007").
- Employer application review and candidate selection ("FR-OPP-008").
- Advanced eligibility matching and automated proposals ("FR-OPP-012").
- Contract and agreement management.
- Payment processing, escrow, payouts, refunds, and financial dispute workflows.
- Collaborative engineering workspaces ("FR-COM-004", "FR-COM-005").
- Research communities and publication management ("FR-COM-006").
- Workshops, conferences, competitions, and events ("FR-COM-007").
- Advanced recommendations ("FR-SRC-005").
- Advanced administrative appeals ("FR-ADM-005").
- Multi-region data residency and deployment.

A deferred capability must not be implemented solely because a related requirement is present in this document.

8.3 Economic participation boundary

The initial release provides discovery and transparent presentation of opportunities. It does not establish a complete commercial marketplace.

The following are separate capabilities and require dedicated specification:

- Application and proposal lifecycle.
- Employer selection and candidate engagement.
- Contractual agreements.
- Paid mentorship and advisory engagement management.
- Payment authorization and processing.
- Escrow, payouts, refunds, and chargebacks.
- Tax handling and financial reporting.
- Dispute resolution and commercial enforcement.

"docs/product/economic-participation.md" must define these capabilities, their actors, lifecycle states, legal constraints, business rules, and acceptance criteria before implementation is authorized.

8.4 Scope authority

"docs/product/scope.md" is the authoritative release-boundary document.

It must identify:

- Accepted requirements included in each release.
- Accepted requirements excluded from the release.
- Deferred requirements and their rationale.
- Dependencies and external commitments.
- Explicit exclusions and non-goals.
- Scope changes and approval records.

The absence of "scope.md" must not be interpreted as approval to implement every requirement marked "Initial".

8.5 Dependencies

Dependency| Type| Notes
Federated identity provider| External| Required if federated authentication is included in the release.
Payment infrastructure| External| Not required for the initial release.
Institutional verification partners| External| Required before implementing institutional verification that depends on external authorities.
Credential interoperability standards| External| Relevant when credential issuance and verification are introduced.
Architecture documentation| Internal| Must define system boundaries and technical constraints before implementation.
Engineering standards| Internal| Must define quality, testing, security, and delivery practices before implementation.
Product scope| Internal| Must be approved before release implementation commitments are made.
Economic participation specification| Internal| Required before commercial transaction workflows are implemented.

---

9. Requirement Traceability

9.1 Traceability to product pillars

Product pillar| Requirement areas
Education and Learning| "EDU", "LRN", "TAX"
Competency Development and Verification| "ASM", "CRD", "TAX"
Professional Growth and Development| "PRO", "COM" (partial)
Earning and Economic Participation| "OPP", commercial capabilities specified separately
Community, Collaboration, and Knowledge| "COM", "SRC" (partial)
Cross-pillar foundations| "IDN", "ORG", "NTF", "ADM", "AUD", "MED", and all NFR areas

9.2 Traceability to the product journey

The canonical journey is:

Learn → Practice → Build → Verify → Showcase → Connect → Earn → Advance

Journey stage| Requirement areas
Learn| "EDU", "LRN", "TAX"
Practice| "LRN", "ASM"
Build| "LRN", "COM", "MED"
Verify| "ASM", "CRD"
Showcase| "PRO", "CRD"
Connect| "COM", "PRO"
Earn| "OPP" and separately specified commercial capabilities
Advance| "PRO", "COM", "EDU", "OPP"

Collaboration and contribution are cross-cutting activities. They are not separate journey stages or independent product pillars.

9.3 Traceability to success indicators

Success indicator category| Requirement areas
Education outcomes| "EDU", "LRN"
Competency outcomes| "ASM", "CRD", "TAX"
Professional outcomes| "PRO", "COM"
Economic outcomes| "OPP" and commercial capabilities
Community and collaboration outcomes| "COM", "SRC"
Platform and ecosystem outcomes| "IDN", "ORG", "ADM", "AUD", and all NFR areas

Detailed metric definitions, baselines, targets, and measurement methods belong in "docs/product/success-metrics.md".

9.4 Traceability maintenance

Each accepted requirement must be traceable to at least one of the following:

- A product pillar.
- A user journey or actor need.
- A documented platform quality or compliance constraint.

Requirements without a clear product or operational justification must be reviewed before acceptance.

---

10. Open Questions

These questions require explicit decisions before the affected requirements can be accepted or implemented. They may be resolved through this document, a policy, an ADR, or a dedicated specification.

ID| Question| Affects
OQ-001| Which federated identity providers are required for the initial release?| FR-IDN-002
OQ-002| Which authorities can verify organizations, and what evidence and review process will be required?| FR-ORG-006
OQ-003| What competency-level definitions and scales are appropriate across different disciplines?| FR-ASM-013
OQ-004| How are assessor qualifications defined, verified, and scoped to disciplines and assessment types?| FR-ASM-008
OQ-005| What moderation model, ownership, and escalation process apply to opportunity postings?| FR-OPP-009
OQ-006| Which interoperability standards apply to educational, assessment, and credential data?| NFR-INT-003
OQ-007| What retention schedules apply to audit records, assessment evidence, credentials, and account data?| FR-AUD-003, NFR-PRV-006
OQ-008| Which disciplines and subject areas are activated in the initial release?| "TAX", "EDU", "LRN", "ASM"
OQ-009| What initial user, request, storage, and concurrency targets will be used for capacity planning?| NFR-SCL-002
OQ-010| How will external credentials be authenticated, evaluated, and recorded?| FR-CRD-006
OQ-011| What are the approved visibility levels and default privacy settings for professional profiles and portfolios?| FR-PRO-005, FR-PRO-009, FR-PRO-010
OQ-012| Which communication capabilities are required initially: asynchronous discussions only, integrated messaging, or a hybrid communication model?| "COM", "NTF", "PRO"
OQ-013| Which accessibility conformance and testing obligations apply to third-party educational content?| NFR-ACC-003
OQ-014| Which jurisdictions govern initial personal data processing and cross-border data transfers?| NFR-PRV-007, NFR-CMP-001, NFR-CMP-003
OQ-015| What workload profile and measurement environment define nominal performance?| NFR-PRF-001, NFR-PRF-002

An open question does not authorize an assumed implementation. Decisions must be documented and reflected in the affected requirements and scope.

---

11. Product Boundaries and Non-Goals

The following boundaries preserve the product direction established in the vision.

11.1 Product boundaries

EngHub is not intended to become:

1. A conventional learning management system limited to course delivery.
2. A standalone job board without learning, competency, and professional-development context.
3. A general-purpose social network centered on entertainment feeds and passive engagement.
4. An accrediting or professional licensing authority by default.
5. A full human-resource management system.
6. A financial institution or payment service provider by default.
7. A universal project-management replacement.
8. A replacement for specialized engineering, simulation, design, or scientific software.

11.2 Explicit non-goals

- Guaranteeing employment, income, commercial success, or professional recognition.
- Treating course completion as proof of competency.
- Treating submitted artifacts as verified evidence without evaluation.
- Treating self-declared qualifications as independently verified.
- Treating platform competency verification as professional licensure.
- Automatically validating every external credential or institution.
- Building a complete financial marketplace in the initial release.
- Forcing all engineering disciplines into identical educational or assessment workflows.
- Replacing specialized discipline-specific tools.

These boundaries may be revisited only through an explicit product decision and corresponding documentation updates.

---

12. Out of Scope for This Document

This document does not define:

1. Implementation technology: Programming languages, frameworks, databases, hosting, and infrastructure.
2. Data models: Database schemas, API contracts, and domain entity structures.
3. User interface design: Wireframes, visual systems, and interaction specifications.
4. Operational procedures: Deployment, monitoring, incident response, and support runbooks.
5. Business model: Revenue models, pricing, fees, and commercial strategy.
6. Legal instruments: Terms of service, privacy policies, contracts, and jurisdiction-specific legal advice.
7. Marketing: Public messaging, brand positioning, and promotional campaigns.
8. Detailed test plans: Test cases, fixtures, and automation implementation.
9. Deployment topology: Service topology, networking, infrastructure, and hosting architecture.

---

13. Document Governance

13.1 Ownership and approval

Attribute| Value
Document owner| EngHub Product Team
Document status| Draft for review
Document version| 1.1.0
Approval authority| Project owner
Last updated| 2026-12-26
Approval date| Pending

13.2 Change history

Version| Change
1.0.0| Initial product requirements draft.
1.1.0| Separated priority, delivery phase, and requirement status. Added explicit status to requirement tables. Corrected organization-verification scope, clarified economic participation and eligibility verification, relocated product exclusions, strengthened acceptance considerations, refined non-functional requirements, and updated traceability and governance.

13.3 Change control

Changes to this document must:

1. Preserve identifiers for existing requirements unless a documented restructuring requires otherwise.
2. Record changes to requirement meaning, priority, phase, or status.
3. Explain why a requirement is added, revised, deferred, rejected, or retired.
4. Review effects on "product-vision.md", "scope.md", "success-metrics.md", and related specifications.
5. Preserve traceability between requirements, product pillars, journeys, and tests.
6. Include security, privacy, accessibility, and compliance implications where applicable.
7. Avoid treating a proposed requirement as approved implementation scope.

Rejected and retired requirements must remain traceable and must not have their identifiers reused.

13.4 Approval criteria

This document is ready for approval when:

- Functional requirements are sufficiently atomic and verifiable.
- Non-functional requirements have measurable acceptance conditions or documented measurement plans.
- Priority, phase, and status are used consistently.
- Initial and deferred scope boundaries are internally consistent.
- Economic participation boundaries are clear.
- Cross-pillar ownership and traceability are sufficiently defined.
- Open questions affecting initial implementation are resolved or explicitly deferred.
- The document is consistent with the approved product vision.
- The release scope document identifies the requirements committed to the initial release.

Approval of this document does not automatically approve every requirement for implementation.

13.5 Relationship to implementation

Implementation may begin only when all of the following are true:

1. The requirement is marked "Accepted".
2. The requirement is included in an approved release scope.
3. Its dependencies and relevant open questions are resolved.
4. Its acceptance criteria are sufficiently clear.
5. Required architecture, domain, security, and engineering decisions are available.
6. A test strategy exists for verifying the requirement.

End of document.
