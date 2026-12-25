# EngHub Product Requirements

**Document status:** Draft for review
**Document version:** 1.0.0
**Document owner:** EngHub Product Team
**Document type:** Product requirements
**Repository:** `hetfs/enghub`
**Path:** `docs/product/product-requirements.md`

---

## 1. Introduction and Purpose

This document defines the functional and non-functional requirements for EngHub, the multidisciplinary engineering, technology, and applied-skills development ecosystem described in [`docs/product/product-vision.md`](product-vision.md).

The purpose of this document is to:

- Translate the product vision into concrete, testable requirements.
- Establish a shared understanding of what EngHub must do.
- Provide traceability from requirements to product pillars, user journeys, and delivery phases.
- Serve as the basis for architecture, design, and test planning.

This document defines **what** EngHub must do. It does not prescribe implementation details, technology selection, data models, API contracts, or interface design. Those decisions belong in architecture documents, ADRs, and domain specifications.

---

## 2. Relationship to Other Documents

| Document | Relationship |
|---|---|
| `docs/product/product-vision.md` | Canonical source for pillars, journeys, non-goals, and success indicators. This document must remain traceable to it. |
| `docs/product/user-personas.md` | Defines user groups and motivations in depth. This document references personas but does not redefine them. |
| `docs/product/user-journeys.md` | Detailed end-to-end journeys. This document references journey stages but does not redefine them. |
| `docs/product/scope.md` | Release scope, exclusions, prioritization. This document defines requirements; scope determines what ships when. |
| `docs/product/success-metrics.md` | KPI definitions, targets, measurement. This document defines capabilities; success metrics determine whether they deliver value. |
| `docs/product/economic-participation.md` | Detailed marketplace and transaction requirements. This document covers foundations only; advanced marketplace requirements are deferred to the dedicated document. |
| `docs/architecture/system-architecture.md` | System boundaries, modules, integrations. Requirements here constrain architecture; architecture determines how requirements are met. |
| `docs/roadmap/` | Milestones and progressive delivery. Requirements map to milestones through `scope.md`. |

**Precedence:** Where a conflict exists, the product vision governs strategic direction, this document governs required capabilities, and architecture and design documents govern implementation. Conflicts must be resolved by updating the lower document, not by weakening the vision.

---

## 3. Requirement Conventions

### 3.1 Requirement identifiers

Requirement identifiers use the format `FR-<AREA>-<NNN>` for functional requirements and `NFR-<AREA>-<NNN>` for non-functional requirements.

Area codes:

| Code | Area |
|---|---|
| `IDN` | Identity and account management |
| `ORG` | Organizations |
| `TAX` | Taxonomy and competencies |
| `EDU` | Education and learning |
| `LRN` | Learning experience |
| `ASM` | Assessment and evidence |
| `CRD` | Credentials |
| `PRO` | Professional development |
| `OPP` | Economic opportunities |
| `COM` | Community and collaboration |
| `SRC` | Discovery and search |
| `NTF` | Notifications |
| `ADM` | Administration and governance |
| `AUD` | Audit and reporting |
| `MED` | Media and storage |
| `SEC` | Security (NFR) |
| `PRV` | Privacy (NFR) |
| `PRF` | Performance (NFR) |
| `AVL` | Availability (NFR) |
| `SCL` | Scalability (NFR) |
| `ACC` | Accessibility (NFR) |
| `INT` | Interoperability (NFR) |
| `OBS` | Observability (NFR) |
| `CMP` | Compliance (NFR) |
| `MNT` | Maintainability (NFR) |

Identifiers are permanent. A requirement that is removed is marked `Rejected` or `Deferred` and is not renumbered or reused.

### 3.2 Priority levels

Priorities follow MoSCoW:

| Priority | Meaning |
|---|---|
| **Must** | Required for the initial release. The release cannot ship without it. |
| **Should** | Strongly expected for the initial release. May be deferred only with an explicit, documented justification. |
| **Could** | Valuable. May be included if capacity permits. |
| **Won't** | Explicitly out of scope for the initial release. May be revisited later. |

Priority describes **initial release** scope only. It does not describe the long-term importance of the requirement.

### 3.3 Delivery phase

| Phase | Meaning |
|---|---|
| **Initial** | First public release. |
| **Near-term** | First expansion after the initial release. |
| **Later** | Not yet scheduled. |
| **Deferred** | Explicitly out of scope at this time. |

### 3.4 Status

| Status | Meaning |
|---|---|
| **Proposed** | Under consideration. |
| **Accepted** | Approved for implementation in the specified phase. |
| **Deferred** | Postponed to a later phase. |
| **Rejected** | Not required. |

A requirement must be `Accepted` to be implemented. Requirements may change priority or phase without changing status, but any change must be recorded in the change history.

### 3.5 Acceptance criteria

Each requirement must be verifiable through a concrete test. Where the acceptance criterion is not obvious from the requirement statement, it is stated explicitly.

Detailed test cases belong in test plans, not in this document.

### 3.6 Atomic requirements

Each requirement describes one capability or one observable behavior. Compound requirements must be split.

---

## 4. Actors and Roles

This document references the following actor categories. Detailed personas are defined in `docs/product/user-personas.md`.

### 4.1 Individual actors

| Actor | Description |
|---|---|
| **Visitor** | Unauthenticated user exploring public content. |
| **Account holder** | Authenticated user with no defined professional role yet. |
| **Learner** | Account holder participating in learning experiences. |
| **Educator** | Account holder creating or delivering educational content. |
| **Assessor** | Account holder authorized to evaluate assessments and evidence. |
| **Professional** | Account holder with a professional profile, portfolio, and verified competencies. |
| **Mentor** | Professional offering mentorship. |
| **Researcher** | Account holder contributing to research activities. |
| **Entrepreneur** | Account holder offering products, services, or innovations. |
| **Administrator** | Account holder with platform or organizational administrative authority. |

### 4.2 Organizational actors

| Actor | Description |
|---|---|
| **Educational institution** | University, college, or training provider. |
| **Employer** | Organization offering employment or contracts. |
| **Client** | Organization or individual seeking freelance or professional services. |
| **Research institution** | Organization sponsoring or conducting research. |
| **Industry partner** | Organization sponsoring challenges, funding, or collaboration. |
| **Professional association** | Organization providing recognition or community services. |
| **Government or NGO** | Organization participating in capacity development or funded programs. |

An individual may hold multiple roles simultaneously. Role determination must be capability-based, not fixed at registration.

---

## 5. Functional Requirements

### 5.1 Identity and Account Management (`IDN`)

Purpose: provide secure, verifiable identity for individuals and support account lifecycle management.

| ID | Requirement | Priority | Phase |
|---|---|---|---|
| FR-IDN-001 | Visitors can register an account using a verified email address and password. | Must | Initial |
| FR-IDN-002 | Visitors can register or sign in using at least one federated identity provider (OAuth 2.0 / OpenID Connect). | Should | Initial |
| FR-IDN-003 | Account holders can authenticate using their registered credentials. | Must | Initial |
| FR-IDN-004 | Account holders can enable multi-factor authentication. | Should | Initial |
| FR-IDN-005 | Account holders can recover access to their account through a documented recovery process. | Must | Initial |
| FR-IDN-006 | Account holders can update their identity information (name, contact details, locale, time zone). | Must | Initial |
| FR-IDN-007 | Account holders can view and manage active sessions. | Should | Initial |
| FR-IDN-008 | Account holders can change their password and are notified of security-relevant account events. | Must | Initial |
| FR-IDN-009 | Account holders can control the visibility of identity attributes (display name, contact information, profile visibility). | Must | Initial |
| FR-IDN-010 | Account holders can request account deletion in accordance with the privacy policy. | Must | Initial |
| FR-IDN-011 | Administrators can suspend or deactivate accounts through a documented, auditable process. | Must | Initial |
| FR-IDN-012 | The system must prevent duplicate account creation for the same verified email address. | Must | Initial |

**Verification notes:** FR-IDN-004 acceptance requires proof of MFA enrollment, challenge, and recovery. FR-IDN-010 acceptance requires verification that user data is handled according to the retention and deletion policy in `NFR-PRV-*`.

---

### 5.2 Organizations (`ORG`)

Purpose: support institutional and organizational identity, membership, and governance.

| ID | Requirement | Priority | Phase |
|---|---|---|---|
| FR-ORG-001 | Organizations can register a profile with name, description, type, and contact information. | Must | Initial |
| FR-ORG-002 | Organizations can be associated with one or more organizational categories (educational institution, employer, research institution, industry partner, etc.). | Must | Initial |
| FR-ORG-003 | Organizations can invite individual account holders to become members. | Must | Initial |
| FR-ORG-004 | Organization administrators can assign roles and permissions to members. | Must | Initial |
| FR-ORG-005 | Organizations can define their own public profile and visibility settings. | Should | Initial |
| FR-ORG-006 | Organizations can request institutional verification through a documented verification workflow. | Should | Near-term |
| FR-ORG-007 | Organization membership and role changes are recorded in the audit log. | Must | Initial |
| FR-ORG-008 | An account holder can belong to multiple organizations simultaneously. | Must | Initial |
| FR-ORG-009 | Organization administrators can delegate administrative responsibilities to other members. | Should | Initial |
| FR-ORG-010 | Organizations can be deactivated or archived without deleting historical records required for audit or compliance. | Must | Initial |

---

### 5.3 Taxonomy and Competencies (`TAX`)

Purpose: provide a shared classification system for disciplines, subject areas, topics, concepts, competencies, and learning outcomes.

| ID | Requirement | Priority | Phase |
|---|---|---|---|
| FR-TAX-001 | The system supports disciplines as top-level classifications. | Must | Initial |
| FR-TAX-002 | Disciplines contain subject areas, topics, and concepts in a hierarchical structure. | Must | Initial |
| FR-TAX-003 | The system supports competency frameworks that define capabilities and measurable learning outcomes. | Must | Initial |
| FR-TAX-004 | Competency frameworks are versioned. Historical versions remain readable for traceability. | Must | Initial |
| FR-TAX-005 | Each discipline can define its own taxonomy, competency framework, and learning outcome structure. | Must | Initial |
| FR-TAX-006 | The system supports prerequisite relationships between competencies and learning outcomes. | Should | Initial |
| FR-TAX-007 | Taxonomy changes are recorded with author, timestamp, and reason. | Must | Initial |
| FR-TAX-008 | Administrators can create, edit, and retire taxonomy entries through a governed workflow. | Must | Initial |
| FR-TAX-009 | Taxonomy entries can be referenced by education, assessment, and credential records. | Must | Initial |
| FR-TAX-010 | Disciplines can be disabled without deleting associated historical records. | Should | Initial |

**Verification notes:** FR-TAX-004 acceptance requires that historical versions remain queryable and that current references resolve correctly to their versioned definitions.

---

### 5.4 Education and Learning (`EDU`)

Purpose: provide the structural foundation for courses, learning paths, educational resources, and enrollment.

| ID | Requirement | Priority | Phase |
|---|---|---|---|
| FR-EDU-001 | Educators can create courses with a title, description, discipline, and target competency alignment. | Must | Initial |
| FR-EDU-002 | Courses are organized into modules and lessons. | Must | Initial |
| FR-EDU-003 | Educators can attach educational resources (text, documents, media, links) to lessons. | Must | Initial |
| FR-EDU-004 | Educators can define learning paths composed of ordered courses, modules, or activities. | Must | Initial |
| FR-EDU-005 | Learning paths can be aligned with competency frameworks and learning outcomes. | Must | Initial |
| FR-EDU-006 | Courses and learning paths are versioned. Published versions are immutable; changes produce new versions. | Must | Initial |
| FR-EDU-007 | Educational content passes through a governance and review workflow before publication. | Should | Initial |
| FR-EDU-008 | The system provides a catalog of published courses, learning paths, and resources that visitors can browse and search. | Must | Initial |
| FR-EDU-009 | The catalog supports filtering by discipline, subject area, level, and competency alignment. | Must | Initial |
| FR-EDU-010 | Learners can enroll in courses and learning paths. | Must | Initial |
| FR-EDU-011 | Enrollment records track learner progress through modules and lessons. | Must | Initial |
| FR-EDU-012 | Learners can access enrolled content and resume from their last completed point. | Must | Initial |
| FR-EDU-013 | Educators can view enrollment and progress for the courses they own or administer. | Should | Initial |
| FR-EDU-014 | Educators can define prerequisites for courses and learning paths. | Should | Initial |
| FR-EDU-015 | The system supports organizational ownership of courses, so institutional educational providers can manage their own catalogs. | Must | Initial |
| FR-EDU-016 | Learners can leave a course or learning path; enrollment history is retained. | Should | Initial |

---

### 5.5 Learning Experience (`LRN`)

Purpose: connect theoretical knowledge with practical application through structured activities, laboratories, projects, and instructor-led delivery.

| ID | Requirement | Priority | Phase |
|---|---|---|---|
| FR-LRN-001 | The system supports interactive lessons with exercises and activities. | Must | Initial |
| FR-LRN-002 | The system supports practical laboratories and simulations. | Should | Initial |
| FR-LRN-003 | The system supports engineering and technology projects as structured learning activities. | Must | Initial |
| FR-LRN-004 | Learning activities can be associated with the competency they develop and the evidence they produce. | Must | Initial |
| FR-LRN-005 | Learners can submit practical activity outputs (files, text, links) as part of a learning experience. | Must | Initial |
| FR-LRN-006 | The system supports instructor-led learning experiences with scheduled sessions or delivered content. | Should | Initial |
| FR-LRN-007 | The system records learner activity progress, completion, and engagement. | Must | Initial |
| FR-LRN-008 | Practical activities can define their own requirements (files, tools, environment, discipline-specific setup) without forcing a single model across disciplines. | Must | Initial |
| FR-LRN-009 | Learners can receive feedback on submitted activities from educators or automated evaluation. | Should | Initial |
| FR-LRN-010 | Practical activity definitions are versioned alongside the parent course or learning path. | Must | Initial |

**Verification notes:** FR-LRN-008 acceptance requires that a software exercise, an electronics laboratory, a civil engineering project, and an agricultural field activity can each be defined without forcing identical delivery models. This directly implements the vision statement on discipline-specific delivery.

---

### 5.6 Assessment and Evidence (`ASM`)

Purpose: enable structured evaluation of knowledge and demonstration of practical capability, with evidence collection and verification.

| ID | Requirement | Priority | Phase |
|---|---|---|---|
| FR-ASM-001 | Educators can define assessments with a description, competency alignment, and evaluation method. | Must | Initial |
| FR-ASM-002 | Assessments can be automated, human-evaluated, or both. | Must | Initial |
| FR-ASM-003 | Assessments use versioned rubrics with defined criteria and scoring scales. | Must | Initial |
| FR-ASM-004 | Learners can submit assessment attempts with the required artifacts. | Must | Initial |
| FR-ASM-005 | The system supports project-based assessment with structured deliverables. | Should | Initial |
| FR-ASM-006 | Evidence submitted as part of an assessment is stored with provenance (author, timestamp, source, context). | Must | Initial |
| FR-ASM-007 | Assessors can review submissions and record evaluation decisions. | Must | Initial |
| FR-ASM-008 | Assessors must be authorized for the discipline and assessment type before evaluating. | Must | Initial |
| FR-ASM-009 | Learners can raise claims of competency based on completed assessments and evidence. | Must | Initial |
| FR-ASM-010 | Competency claims pass through a verification workflow with defined reviewers and outcomes. | Must | Initial |
| FR-ASM-011 | The system records whether a competency is self-declared, evaluated, or independently verified. | Must | Initial |
| FR-ASM-012 | The system supports appeals and reassessment of evaluation decisions. | Should | Near-term |
| FR-ASM-013 | Assessment results include a visible competency level or status consistent with the rubric. | Must | Initial |
| FR-ASM-014 | The system prevents submission of the same evidence for unrelated competencies without explicit, auditable justification. | Should | Initial |

**Verification notes:** FR-ASM-011 acceptance requires that a learner's competency record distinguish clearly between the three states stated in the vision (§6.2). FR-ASM-013 must not present assessed competency as professional licensure.

---

### 5.7 Credentials (`CRD`)

Purpose: make verified achievements and competencies demonstrable through digital credentials.

| ID | Requirement | Priority | Phase |
|---|---|---|---|
| FR-CRD-001 | Educators and organizations can define credentials aligned with competencies and assessment outcomes. | Should | Near-term |
| FR-CRD-002 | The system issues digital credentials to learners who meet defined eligibility criteria. | Should | Near-term |
| FR-CRD-003 | Credentials include the holder, the issuing body, the competency or achievement, the issue date, and a unique identifier. | Should | Near-term |
| FR-CRD-004 | Credentials can be verified by third parties through a public verification mechanism. | Should | Near-term |
| FR-CRD-005 | Credentials support expiration, renewal, and revocation with audit records. | Should | Near-term |
| FR-CRD-006 | The system can record external credentials earned outside EngHub. | Should | Near-term |
| FR-CRD-007 | Public credential verification discloses only the information permitted by the credential holder and applicable policy. | Must | Near-term |

**Verification notes:** FR-CRD-007 must not expose private assessment records, personal contact information, or financial records through any verification endpoint.

---

### 5.8 Professional Development (`PRO`)

Purpose: help individuals establish professional identities, build portfolios, and access professional relationships.

| ID | Requirement | Priority | Phase |
|---|---|---|---|
| FR-PRO-001 | Account holders can create a professional profile with headline, summary, discipline, and professional interests. | Must | Initial |
| FR-PRO-002 | Professional profiles distinguish self-declared information, evaluated achievements, verified competencies, and externally recognized qualifications. | Must | Initial |
| FR-PRO-003 | Account holders can build portfolios composed of projects, evidence, and achievements. | Must | Initial |
| FR-PRO-004 | Portfolio items can link to evidence, credentials, and completed activities. | Must | Initial |
| FR-PRO-005 | Account holders control the visibility of each profile and portfolio section. | Must | Initial |
| FR-PRO-006 | Account holders can record work experience and education history. | Must | Initial |
| FR-PRO-007 | The system supports mentorship relationships between mentors and mentees. | Should | Near-term |
| FR-PRO-008 | Professional networking features allow account holders to connect, follow, or be discoverable according to visibility settings. | Should | Near-term |
| FR-PRO-009 | Professional profiles are discoverable through search subject to visibility settings. | Must | Initial |
| FR-PRO-010 | Account holders can designate portfolio items as private, unlisted, or public. | Must | Initial |

---

### 5.9 Economic Opportunities (`OPP`)

Purpose: enable learners and professionals to access income-generating opportunities.

Foundational requirements are included here. Detailed marketplace, transaction, and payment requirements belong in `docs/product/economic-participation.md` and are deferred from the initial release.

| ID | Requirement | Priority | Phase |
|---|---|---|---|
| FR-OPP-001 | Organizations and individuals can publish opportunity postings in defined categories (employment, freelance, mentorship, research participation). | Must | Initial |
| FR-OPP-002 | Opportunity postings include the role, requirements, competency alignment, compensation information where applicable, and duration. | Must | Initial |
| FR-OPP-003 | Opportunities can be discovered through catalog browsing and search. | Must | Initial |
| FR-OPP-004 | Opportunity discovery supports filtering by category, discipline, competency requirement, and location or remote status. | Must | Initial |
| FR-OPP-005 | Opportunity postings clearly distinguish self-declared requirements from verified eligibility criteria. | Must | Initial |
| FR-OPP-006 | The platform displays a clear disclaimer that competency scores and opportunity matching are not guarantees of hiring or commercial success. | Must | Initial |
| FR-OPP-007 | Individual applicants can express interest in an opportunity and provide a proposal or application. | Should | Near-term |
| FR-OPP-008 | Organizations can review applications and select candidates through a documented process. | Should | Near-term |
| FR-OPP-009 | Opportunity postings are moderated to detect and prevent fraudulent, misleading, or prohibited listings. | Must | Initial |
| FR-OPP-010 | Opportunities can be closed, withdrawn, or archived with an auditable record. | Must | Initial |
| FR-OPP-011 | Transaction workflows, agreements, payments, and dispute handling are deferred to the dedicated economic participation specification. | Won't | Deferred |
| FR-OPP-012 | Advanced eligibility matching and automated proposals are deferred pending validation of matching quality and fairness. | Won't | Deferred |

**Verification notes:** FR-OPP-006 acceptance requires that the disclaimer is visible at both the opportunity list view and the individual posting view. FR-OPP-009 acceptance requires documented moderation criteria and a reporting mechanism.

---

### 5.10 Community and Collaboration (`COM`)

Purpose: create an integrated environment where individuals and organizations exchange knowledge, solve problems, and collaborate.

| ID | Requirement | Priority | Phase |
|---|---|---|---|
| FR-COM-001 | The system supports learning and engineering communities with membership management. | Must | Initial |
| FR-COM-002 | Community members can participate in technical discussions and Q&A. | Must | Initial |
| FR-COM-003 | Community members can publish and maintain technical knowledge resources. | Should | Initial |
| FR-COM-004 | The system supports collaborative workspaces for engineering projects, allowing multiple participants to work on shared tasks and deliverables. | Should | Near-term |
| FR-COM-005 | Collaborative workspaces support tasks, milestones, discussion, and shared file storage. | Should | Near-term |
| FR-COM-006 | The system supports research communities with publication and reference management. | Could | Later |
| FR-COM-007 | The system supports workshops, conferences, competitions, and technical events. | Could | Later |
| FR-COM-008 | Community content can be reported and moderated through a documented moderation process. | Must | Initial |
| FR-COM-009 | Community rules and moderation actions are recorded with reviewer, timestamp, and reason. | Must | Initial |
| FR-COM-010 | Community participation connects to learning, professional development, and opportunity records where appropriate. | Should | Initial |
| FR-COM-011 | The system distinguishes voluntary community contributions from paid services. | Must | Initial |
| FR-COM-012 | EngHub does not provide general social-networking features (personal feeds, entertainment content) as a primary function. | Won't | Deferred |

---

### 5.11 Discovery and Search (`SRC`)

Purpose: provide permission-aware discovery across education, professional, community, and opportunity content.

| ID | Requirement | Priority | Phase |
|---|---|---|---|
| FR-SRC-001 | The system provides unified search across education, taxonomy, communities, professional profiles, and opportunities. | Must | Initial |
| FR-SRC-002 | Search results respect visibility and authorization settings of each object. | Must | Initial |
| FR-SRC-003 | Search results can be filtered by type, discipline, and relevance. | Must | Initial |
| FR-SRC-004 | Search indexing must not expose private or restricted content to unauthorized users. | Must | Initial |
| FR-SRC-005 | The system supports recommendations based on discipline, competency alignment, and user activity. | Should | Near-term |
| FR-SRC-006 | Recommendations must not be presented as guarantees of outcome, eligibility, or opportunity success. | Must | Initial |

**Verification notes:** FR-SRC-004 acceptance requires negative testing: a search performed by an unauthorized user must not return restricted objects, and a search performed by an authorized user must return them.

---

### 5.12 Notifications (`NTF`)

Purpose: inform users of relevant events without overwhelming or manipulating them.

| ID | Requirement | Priority | Phase |
|---|---|---|---|
| FR-NTF-001 | The system sends notifications for security-relevant events (login from new device, password change, credential issuance). | Must | Initial |
| FR-NTF-002 | The system sends notifications for assessment, credential, and opportunity state changes relevant to the user. | Should | Initial |
| FR-NTF-003 | Users can configure notification preferences per category. | Should | Initial |
| FR-NTF-004 | Notifications are delivered through documented channels (in-app, email). | Must | Initial |
| FR-NTF-005 | Notifications never include credentials, secrets, or sensitive environment values in their payload. | Must | Initial |

---

### 5.13 Administration and Governance (`ADM`)

Purpose: provide platform administration, policy management, and governance.

| ID | Requirement | Priority | Phase |
|---|---|---|---|
| FR-ADM-001 | Platform administrators can manage user accounts, organizations, and content through a governed administrative interface. | Must | Initial |
| FR-ADM-002 | Administrative actions are recorded in the audit log with actor, timestamp, action, and target. | Must | Initial |
| FR-ADM-003 | The system supports policy management (moderation rules, content review requirements, visibility defaults) with versioned policies. | Must | Initial |
| FR-ADM-004 | Administrators can configure discipline-specific governance settings. | Should | Initial |
| FR-ADM-005 | The system supports a documented appeal and complaint workflow for administrative actions. | Should | Near-term |
| FR-ADM-006 | Administrative roles follow least privilege; elevated access requires explicit assignment and is auditable. | Must | Initial |
| FR-ADM-007 | The system supports content takedown and rights-holder complaint processes. | Must | Initial |

---

### 5.14 Audit and Reporting (`AUD`)

Purpose: preserve accountability and support operational reporting.

| ID | Requirement | Priority | Phase |
|---|---|---|---|
| FR-AUD-001 | The system records audit events for authentication, authorization, administrative actions, and security-relevant events. | Must | Initial |
| FR-AUD-002 | Audit records are tamper-evident and retain actor, timestamp, action, and target. | Must | Initial |
| FR-AUD-003 | Audit records are retained according to the retention policy. | Must | Initial |
| FR-AUD-004 | The system provides operational reporting for administrators on platform activity. | Should | Initial |
| FR-AUD-005 | Reports do not expose personal data beyond what the requesting administrator is authorized to see. | Must | Initial |

---

### 5.15 Media and Storage (`MED`)

Purpose: store and manage files, media, evidence, and project artifacts.

| ID | Requirement | Priority | Phase |
|---|---|---|---|
| FR-MED-001 | The system supports uploading and storing files as part of educational, assessment, professional, and collaborative workflows. | Must | Initial |
| FR-MED-002 | Uploaded files are associated with the object that references them (lesson, assessment submission, portfolio item, community post, collaborative workspace). | Must | Initial |
| FR-MED-003 | The system enforces file type, size, and content-type validation on upload. | Must | Initial |
| FR-MED-004 | Files inherit the visibility and authorization of their parent object. | Must | Initial |
| FR-MED-005 | The system supports deletion of uploaded files according to the retention policy. | Must | Initial |
| FR-MED-006 | Media access is logged for audit purposes where required. | Should | Initial |

---

## 6. Non-Functional Requirements

### 6.1 Security (`SEC`)

| ID | Requirement | Priority |
|---|---|---|
| NFR-SEC-001 | All communication between clients and the platform uses encrypted transport. | Must |
| NFR-SEC-002 | Authentication credentials are stored using a strong, salted, adaptive password-hashing function. | Must |
| NFR-SEC-003 | Authorization decisions are made by a centralized policy layer; direct object access is not authorized by client-controlled parameters alone. | Must |
| NFR-SEC-004 | The platform enforces least privilege for all roles, including administrators. | Must |
| NFR-SEC-005 | The platform enforces rate limiting and abuse protection on authentication, search, and public endpoints. | Must |
| NFR-SEC-006 | Security-relevant events (authentication failures, privilege changes, credential issuance) are logged. | Must |
| NFR-SEC-007 | The platform supports a documented vulnerability disclosure and response process. | Must |
| NFR-SEC-008 | The platform performs input validation and output encoding to prevent injection and cross-site scripting classes of vulnerability. | Must |

### 6.2 Privacy (`PRV`)

| ID | Requirement | Priority |
|---|---|---|
| NFR-PRV-001 | The platform applies purpose limitation and data minimization across all personal data processing. | Must |
| NFR-PRV-002 | Users can view, export, and delete their personal data in accordance with the privacy policy. | Must |
| NFR-PRV-003 | Visibility settings on profiles, portfolios, and evidence are respected across all access paths, including search, verification, and API access. | Must |
| NFR-PRV-004 | Public credential verification discloses only information permitted by the credential holder and policy. | Must |
| NFR-PRV-005 | Private assessment records and financial data are not exposed to unauthorized parties through any interface. | Must |
| NFR-PRV-006 | The platform retains records only as long as required by the retention policy. | Must |
| NFR-PRV-007 | Cross-border data processing complies with applicable legal requirements documented in the compliance specification. | Must |

### 6.3 Performance (`PRF`)

| ID | Requirement | Priority |
|---|---|---|
| NFR-PRF-001 | Interactive read operations (page loads, list views, single-record views) complete within 2 seconds at the 95th percentile under nominal load. | Must |
| NFR-PRF-002 | Search queries return initial results within 2 seconds at the 95th percentile under nominal load. | Must |
| NFR-PRF-003 | File upload operations accept files up to a documented maximum size within reasonable time and display progress to the user. | Must |
| NFR-PRF-004 | Bulk operations (mass enrollment, mass review assignment) support progress reporting and cancellation. | Should |

### 6.4 Availability (`AVL`)

| ID | Requirement | Priority |
|---|---|---|
| NFR-AVL-001 | The platform targets a monthly availability of at least 99.5%, excluding documented planned maintenance windows. | Must |
| NFR-AVL-002 | Planned maintenance windows are announced in advance and minimized in duration. | Must |
| NFR-AVL-003 | The platform provides a documented status and incident notification process. | Must |

### 6.5 Scalability (`SCL`)

| ID | Requirement | Priority |
|---|---|---|
| NFR-SCL-001 | The platform architecture supports horizontal scaling of application services without requiring code changes. | Must |
| NFR-SCL-002 | The platform supports growth to documented initial capacity targets defined in the architecture document. | Must |
| NFR-SCL-003 | Long-running operations (bulk processing, large file handling) do not degrade interactive performance. | Should |

### 6.6 Accessibility (`ACC`)

| ID | Requirement | Priority |
|---|---|---|
| NFR-ACC-001 | Public-facing pages meet WCAG 2.1 Level AA. | Must |
| NFR-ACC-002 | Authenticated interfaces apply WCAG 2.1 Level AA where practical; deviations are documented with rationale. | Should |
| NFR-ACC-003 | Educational content supports accessible delivery (captions, transcripts, alternative text) where the content type allows. | Should |

### 6.7 Interoperability (`INT`)

| ID | Requirement | Priority |
|---|---|---|
| NFR-INT-001 | The platform supports integration with external identity providers through standard protocols (OAuth 2.0, OpenID Connect). | Must |
| NFR-INT-002 | The platform provides documented APIs for third-party integration with education, opportunity, and verification systems. | Should |
| NFR-INT-003 | The platform supports common educational and professional data interoperability standards where practical and documented. | Should |

### 6.8 Observability (`OBS`)

| ID | Requirement | Priority |
|---|---|---|
| NFR-OBS-001 | The platform emits structured logs, metrics, and traces sufficient for operational diagnosis. | Must |
| NFR-OBS-002 | Errors are reported with sufficient context to reproduce the failure without exposing sensitive data. | Must |
| NFR-OBS-003 | The platform supports alerting on critical operational conditions (errors, latency, availability). | Must |

### 6.9 Compliance (`CMP`)

| ID | Requirement | Priority |
|---|---|---|
| NFR-CMP-001 | The platform complies with applicable data protection regulation, including documented retention, deletion, and portability obligations. | Must |
| NFR-CMP-002 | The platform maintains records necessary for legal, tax, financial, and professional compliance where applicable. | Must |
| NFR-CMP-003 | The platform provides a documented legal and regulatory mapping for jurisdiction-specific requirements. | Should |

### 6.10 Maintainability (`MNT`)

| ID | Requirement | Priority |
|---|---|---|
| NFR-MNT-001 | The platform architecture maintains clear module boundaries and explicit ownership of each domain. | Must |
| NFR-MNT-002 | All significant architectural decisions are recorded in ADRs. | Must |
| NFR-MNT-003 | The platform provides documented deployment, upgrade, and rollback procedures. | Must |
| NFR-MNT-004 | The platform's test suite provides automated coverage of critical paths and regressions. | Must |

---

## 7. Constraints and Assumptions

### 7.1 Constraints

1. **Regulatory.** Some disciplines and some opportunity categories are subject to professional licensing, safety, or labor regulation. Requirements in these areas must not imply authorization, licensure, or eligibility beyond what is verifiable.
2. **Privacy.** Requirements that involve personal data must respect the privacy policy and applicable regulation.
3. **Professional boundary.** The platform must not present itself as an accrediting body, licensure authority, or employment guarantor.
4. **Scope discipline.** Advanced marketplace capabilities (transactions, escrow, payouts) are explicitly deferred until their requirements, legal constraints, and business models are validated.
5. **Interoperability preference.** Where a well-established standard exists, the platform should integrate rather than reinvent.

### 7.2 Assumptions

1. **Identity verification depth.** Initial release verifies email addresses but does not require identity document verification. Enhanced verification may be added later through a dedicated requirement.
2. **Content moderation model.** Initial release supports documented moderation workflows for community content and opportunity postings; sophisticated abuse detection may be introduced later.
3. **Data residency.** Initial release deploys in a single jurisdiction; multi-region data residency is deferred.
4. **Tax and financial handling.** The initial release does not process payments or manage tax obligations. These are deferred to the economic participation specification.
5. **Discipline onboarding.** Not all disciplines defined in the vision will be active in the initial release. Discipline activation is a scope decision, not a requirement.
6. **Integration partnerships.** Institutional verification, credential interoperability, and external identity verification may depend on partnerships that are not established at initial release.

---

## 8. Initial Release Scope

### 8.1 Initial scope capability areas

The initial release covers the foundational capabilities prioritized in the vision (§15):

1. Identity and account management (`IDN`) — account creation, authentication, profile, privacy controls.
2. Organizational foundations (`ORG`) — organization registration, membership, roles, verification workflow.
3. Discipline and competency taxonomy (`TAX`) — disciplines, taxonomy, versioned competency frameworks.
4. Educational content and catalog (`EDU`) — courses, learning paths, resources, catalog, enrollment.
5. Learning experience (`LRN`) — lessons, activities, laboratories, projects, progress tracking.
6. Assessment and evidence foundations (`ASM`) — assessment definition, evidence collection, evaluation, competency claims, verification workflow.
7. Professional profiles and portfolios (`PRO`) — profile, portfolio, experience, visibility controls.
8. Community and knowledge exchange (`COM`) — communities, discussions, Q&A, knowledge resources, moderation.
9. Basic opportunity discovery (`OPP`) — opportunity postings, discovery, filtering, moderation, disclaimer.
10. Platform foundations (`SRC`, `NTF`, `ADM`, `AUD`, `MED`) — search, notifications, administration, audit, media.

### 8.2 Deferred from initial scope

The following capabilities are explicitly deferred:

- Credentials and public verification (`CRD`) — deferred to near-term.
- Full marketplace transactions, agreements, payments, dispute handling (`OPP`) — deferred pending a dedicated specification.
- Advanced eligibility matching and automated proposals (`OPP`) — deferred pending validation of matching quality and fairness.
- Appeals and reassessment workflows (`ASM`) — deferred to near-term.
- Mentorship and professional networking (`PRO`) — deferred to near-term.
- Collaborative workspaces (`COM`) — deferred to near-term.
- Research communities and publications (`COM`) — deferred.
- Workshops, conferences, and events (`COM`) — deferred.
- Recommendations and advanced discovery (`SRC`) — deferred to near-term.
- Multi-region data residency (`PRV`) — deferred.

The complete initial release scope is defined in `docs/product/scope.md`. Where this document and `scope.md` differ, `scope.md` governs the release boundary.

### 8.3 Dependencies

Initial release depends on the following external and internal dependencies:

| Dependency | Type | Notes |
|---|---|---|
| Federated identity provider | External | Required for FR-IDN-002 |
| Payment infrastructure | External | Not required for initial release; required before economic transaction requirements are implemented |
| Institutional verification partners | External | Not required for initial release; required for FR-ORG-006 |
| Interoperability standards bodies | External | Followed where applicable; not blocking |
| Architecture document | Internal | `docs/architecture/system-architecture.md` must exist before implementation begins |
| Engineering standards | Internal | `docs/engineering/` must define baseline standards before implementation begins |

---

## 9. Requirement Traceability

### 9.1 Traceability to product pillars

| Pillar | Requirement areas |
|---|---|
| Education and Learning | `EDU`, `LRN`, `TAX` (partial) |
| Competency Development and Verification | `ASM`, `CRD`, `TAX` |
| Professional Growth and Development | `PRO`, `COM` (partial), `OPP` (partial) |
| Earning and Economic Participation | `OPP`, deferred marketplace requirements |
| Community, Collaboration, and Knowledge | `COM`, `SRC` (partial) |
| Cross-pillar foundations | `IDN`, `ORG`, `NTF`, `ADM`, `AUD`, `MED` |

### 9.2 Traceability to journey stages

| Journey stage | Requirement areas |
|---|---|
| Learn | `EDU`, `LRN`, `TAX` |
| Practice | `LRN` |
| Build | `LRN`, `COM` (collaborative workspaces) |
| Verify | `ASM`, `CRD` |
| Showcase | `PRO`, `CRD` |
| Connect | `COM`, `PRO` (networking) |
| Earn | `OPP`, deferred marketplace requirements |
| Advance | Cross-cutting: `PRO`, `COM`, `OPP` |

Collaboration and contribution — not represented as separate journey stages — are activities distributed across `COM`, `LRN`, `PRO`, and `OPP`.

### 9.3 Traceability to success indicators

| Success indicator category (vision §16) | Requirement areas |
|---|---|
| Education outcomes | `EDU`, `LRN` |
| Competency outcomes | `ASM`, `CRD` |
| Professional outcomes | `PRO`, `COM` |
| Economic outcomes | `OPP`, deferred marketplace requirements |
| Community and collaboration outcomes | `COM`, `SRC` |
| Platform and ecosystem outcomes | `IDN`, `ORG`, `ADM`, `AUD`, all NFRs |

Detailed metric definitions and measurement methods belong in `docs/product/success-metrics.md`.

---

## 10. Open Questions

The following questions remain unresolved and should be addressed before the affected requirements move to `Accepted` status.

| ID | Question | Affects |
|---|---|---|
| OQ-001 | Which federated identity providers are required for the initial release? | FR-IDN-002 |
| OQ-002 | What is the institutional verification workflow, and which authorities are recognized? | FR-ORG-006 |
| OQ-003 | What defines a competency level, and what is the standard scale across disciplines? | FR-ASM-013 |
| OQ-004 | How are discipline-specific assessor qualifications defined and verified? | FR-ASM-008 |
| OQ-005 | What is the moderation model for opportunity postings, and who performs moderation? | FR-OPP-009 |
| OQ-006 | What interoperability standards apply to education, assessment, and credential data? | NFR-INT-003 |
| OQ-007 | What is the retention policy for audit records, assessment evidence, and credentials? | FR-AUD-003, NFR-PRV-006 |
| OQ-008 | Which disciplines are activated in the initial release? | All discipline-scoped requirements |
| OQ-009 | What is the initial capacity target for NFR-SCL-002? | NFR-SCL-002 |
| OQ-010 | How are external credentials verified and recorded? | FR-CRD-006 |

Open questions must be closed through a documented decision — typically an ADR, a policy document, or a revision to this document — and must be recorded in the change history.

---

## 11. Out of Scope

The following items are outside the scope of this document:

1. **Implementation technology.** Programming languages, frameworks, databases, hosting, and infrastructure are documented in architecture and engineering standards.
2. **Data models and schemas.** Database design, API contracts, and data structures belong in architecture and domain specifications.
3. **User interface design.** Wireframes, visual design, and interaction design belong in design documents.
4. **Operational procedures.** Deployment, monitoring, incident response, and support procedures belong in engineering and operations documentation.
5. **Business model.** Revenue models, pricing, and commercial strategy belong in a dedicated product strategy document.
6. **Legal contracts.** Terms of service, privacy policies, and customer agreements are legal documents maintained separately.
7. **Marketing and positioning.** Public messaging and marketing materials are outside the requirements process.
8. **Test plans.** Concrete test cases and test data belong in test plans that reference requirement identifiers.
9. **Deployment topology.** Service topology, network architecture, and infrastructure design belong in architecture documents.

---

## 12. Related Documentation

| Document | Responsibility |
|---|---|
| `docs/product/product-vision.md` | Canonical product vision, pillars, journeys, non-goals, and success indicators |
| `docs/product/user-personas.md` | Detailed user groups and personas |
| `docs/product/user-journeys.md` | Detailed end-to-end journeys |
| `docs/product/scope.md` | Release scope, exclusions, prioritization |
| `docs/product/success-metrics.md` | KPI definitions, targets, measurement |
| `docs/product/economic-participation.md` | Economic opportunity and earning requirements (deferred from initial release) |
| `docs/architecture/system-architecture.md` | System boundaries, modules, integrations |
| `docs/architecture/domain-model.md` | Domain entities, relationships, boundaries |
| `docs/decisions/` | Architecture Decision Records |
| `docs/engineering/` | Development standards and engineering practices |
| `docs/roadmap/` | Milestones and progressive delivery |

Referenced documents may be in progress. The current status of each document is tracked in `docs/`.

---

## 13. Document Governance

### 13.1 Ownership and review

| Attribute | Value |
|---|---|
| Document owner | EngHub Product Team |
| Status | Draft for review |
| Version | 1.0.0 |
| Approval authority | Project owner |
| Last updated | 2026-12-25 |
| Approval date | Pending |

### 13.2 Change history

| Version | Change |
|---|---|
| 1.0.0 | Initial product requirements draft |

### 13.3 Change control

Changes to this document must:

1. Preserve requirement identifiers for accepted requirements.
2. Record any change to priority, phase, or status in the change history.
3. Cross-reference related changes in `scope.md` and `success-metrics.md` where applicable.
4. Be reviewed against the product vision for traceability and consistency.

Requirements marked `Rejected` are not deleted. They are retained for traceability and must not be reused for different requirements.

Where a requirement conflicts with the product vision, the vision governs and this document must be updated.

### 13.4 Relationship to other documents

This document defines **required capabilities**. It does not:

- Define implementation approach (architecture documents).
- Define release scheduling (roadmap and scope documents).
- Define test cases (test plans).
- Define success criteria for the product as a whole (success-metrics document).
- Define legal or regulatory obligations (legal and compliance documents).

Where this document references other documents by identifier or path, those references are binding constraints on interpretation.

**End of document.**

---

### Next actions

The following items are recommended before this document moves from `Draft for review` to `Accepted`:

1. **Resolve open questions OQ-001 through OQ-010** — or explicitly defer them with documented rationale and a target resolution milestone.
2. **Confirm the initial release scope boundary** against `docs/product/scope.md` (which must be created or updated to align).
3. **Cross-reference against `product-vision.md`** to confirm traceability in §9 is complete and accurate.
4. **Confirm priority designations** — particularly for FR-OPP-* where initial scope covers discovery only and defers transactions.
5. **Confirm the deferred capability list** — verify that all deferred items are captured in §8.2 and reference a target resolution point.

Once accepted, this document becomes the reference for architecture, design, and test planning. Implementation work should not begin on a requirement until it is `Accepted`.
