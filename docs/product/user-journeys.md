EngHub User Journeys

Document status: Draft for review
Document version: 1.0.0
Document owner: EngHub Product Team
Document type: Product definition
Repository: "hetfs/enghub"
Path: "docs/product/user-journeys.md"
Last updated: 2026-12-27
Approval status: Pending

---

1. Introduction

1.1 Purpose

This document defines the principal user journeys within EngHub.

It describes how individuals and organizations discover, access, and participate in the platform's educational, competency, professional, economic, and collaborative capabilities.

The journeys provide a shared reference for:

- Product requirements and acceptance criteria.
- User experience and interaction design.
- Domain boundaries and workflow ownership.
- Authorization and privacy requirements.
- Cross-pillar integration.
- Product validation and usability testing.
- Product success measurement.

A user journey describes an intended experience. It does not prescribe a particular user interface, technical implementation, or release commitment.

1.2 Product context

EngHub is a multidisciplinary engineering, technology, and applied-skills development ecosystem.

It connects five equally important product pillars:

1. Education and Learning.
2. Competency Development and Verification.
3. Professional Growth and Development.
4. Earning and Economic Participation.
5. Community, Collaboration, and Knowledge.

The platform supports individuals and organizations participating in engineering, technology, education, research, professional development, and economic activity.

1.3 Relationship to other product documents

Document| Responsibility
"Product Vision" (product-vision.md)| Defines strategic direction and the central product journey.
"Product Requirements" (product-requirements.md)| Defines functional and non-functional requirements.
"User Personas" (user-personas.md)| Defines the user and stakeholder archetypes.
"User Journeys" (user-journeys.md)| Defines end-to-end user experiences and interactions.
"Product Scope" (scope.md)| Defines release boundaries and scope decisions.
"Success Metrics" (success-metrics.md)| Defines outcomes and measurement methods.
"Economic Participation" (economic-participation.md)| Defines commercial engagement and economic participation requirements.

The Product Requirements document remains authoritative for system behavior. The Product Scope document determines which accepted requirements belong to a release.

---

2. Journey Design Principles

2.1 Non-linear participation

The EngHub journey is a strategic model, not a required sequence.

Individuals may:

- Enter through different product pillars.
- Participate in several stages simultaneously.
- Repeat stages as their capabilities develop.
- Move between educational, professional, collaborative, and economic activities.
- Join primarily to contribute knowledge or expertise.
- Pursue opportunities without completing every learning pathway.

2.2 User-goal orientation

Each journey begins with a user goal or need.

The platform should support the shortest responsible path toward that goal while maintaining appropriate trust, authorization, privacy, and safety controls.

2.3 Multidisciplinary experiences

Journeys must accommodate different engineering and applied disciplines.

For example:

- A software engineering learner may complete programming exercises and build an application.
- An electronics learner may complete circuit exercises and document a prototype.
- A civil engineering student may develop a structural design project.
- An agricultural technology practitioner may document a field-based activity.
- A health technology researcher may contribute to a collaborative research project.

These experiences may share platform capabilities while retaining discipline-specific workflows and evidence requirements.

2.4 Evidence-aware progression

The platform must distinguish between participation, completion, demonstrated capability, assessment, and verification.

Completing a course does not automatically establish competency. Submitting a project does not automatically verify its quality or authenticity.

2.5 Explicit permissions and consent

Every journey involving personal information, organizational resources, assessment evidence, or commercial engagement must respect the applicable authorization and privacy rules.

2.6 Recoverable experiences

Journeys must account for interrupted sessions, incomplete submissions, rejected assessments, unavailable resources, expired opportunities, and other expected failure conditions.

Users should receive understandable feedback and an appropriate recovery path.

---

3. Central EngHub Journey

The central product journey is:

Learn → Practice → Build → Verify → Showcase → Connect → Earn → Advance

Stage| User objective| Representative capabilities
Learn| Acquire knowledge and understanding.| Courses, lessons, learning paths, educational resources.
Practice| Apply knowledge through structured activities.| Exercises, laboratories, simulations, assignments.
Build| Create practical work and meaningful solutions.| Engineering projects, prototypes, research, collaborative workspaces.
Verify| Demonstrate capabilities through evidence and evaluation.| Assessments, rubrics, evidence, competency verification.
Showcase| Present achievements and demonstrated capabilities.| Professional profiles, portfolios, credentials, project records.
Connect| Establish professional and collaborative relationships.| Mentorship, communities, institutions, industry networks.
Earn| Access and participate in economic opportunities.| Employment, freelance services, research funding, products, entrepreneurship.
Advance| Continue developing and contributing.| Advanced learning, professional growth, innovation, collaboration, leadership.

3.1 Journey transitions

The stages are connected, but movement between them is optional and contextual.

Examples:

- A learner may move directly from Learn to Practice.
- An experienced engineer may enter through Connect.
- A researcher may enter through Build or Collaborate.
- A freelancer may enter through Showcase and Earn.
- A mentor may participate through Connect and Advance.
- An entrepreneur may move between Build, Connect, and Earn repeatedly.

3.2 Continuous collaboration

Collaboration and contribution can occur throughout the journey.

Examples include:

- Discussing a technical problem while learning.
- Working with peers during a project.
- Reviewing another participant's work.
- Contributing to a research initiative.
- Publishing a technical guide.
- Mentoring another participant.
- Participating in an industry-sponsored challenge.

Collaboration is not an additional mandatory journey stage.

---

4. Individual User Journeys

4.1 UJ-IND-001: Account Registration and Initial Setup

Primary persona: Learner, Student, Engineer, Researcher, or other individual participant.

Entry point: An individual discovers EngHub and decides to create an account.

User goal: Establish an account and access the platform.

Preconditions:

- The individual can access the registration experience.
- The applicable account eligibility and terms are available.
- Required identity and privacy information is presented.

Main flow:

1. The individual opens the registration experience.
2. The platform explains the account creation requirements.
3. The individual supplies the required registration information.
4. The platform validates the submitted information.
5. The platform initiates the required email verification process.
6. The individual completes verification.
7. The platform activates the account according to the applicable policy.
8. The individual completes available profile setup.
9. The platform presents relevant discovery and participation options.

Alternative flows:

- If registration information is invalid, the platform explains the validation error.
- If an account already exists, the platform offers the appropriate account recovery or sign-in route.
- If email verification expires, the individual can request a new verification message.
- If registration is restricted, the platform explains the restriction.
- If the individual stops during registration, the platform handles incomplete registration according to its retention policy.

Expected outcome:

The individual has an account that can access the capabilities permitted by the account's status and authorization context.

Trust and privacy considerations:

- Collect only information required for the stated purpose.
- Do not imply that account creation verifies professional qualifications.
- Apply appropriate account security controls.
- Communicate the handling of personal information.

Related requirements: Identity and account management ("IDN").

---

4.2 UJ-IND-002: Discover and Start a Learning Pathway

Primary persona: Learner, Student, Career Changer.

Entry point: An individual wants to develop knowledge or a practical skill.

User goal: Find and begin a suitable learning experience.

Preconditions:

- Relevant learning resources or programs are available.
- The individual can access the discovery experience.

Main flow:

1. The individual identifies a learning goal.
2. The individual explores available disciplines, subjects, and learning resources.
3. The platform presents relevant learning experiences and their prerequisites.
4. The individual reviews learning objectives, expected outcomes, and participation requirements.
5. The individual selects a learning experience.
6. The platform checks eligibility and any applicable enrollment conditions.
7. The individual begins the learning activity.
8. The platform records relevant participation and progress.

Alternative flows:

- If no suitable learning resource is found, the platform offers alternative discovery paths.
- If prerequisites are not met, the platform explains the requirements.
- If enrollment requires approval, the platform communicates the review process.
- If a resource is unavailable, the platform explains its status.
- If the individual leaves the learning activity, progress is retained according to the relevant policy.

Expected outcome:

The individual begins a learning experience aligned with an identified goal.

Trust and accessibility considerations:

- Learning objectives and prerequisites must be clear.
- Content must communicate relevant accessibility and equipment requirements.
- The platform must not imply that enrollment establishes competency.

Related requirements: Taxonomy, education, and learning ("TAX", "EDU", "LRN").

---

4.3 UJ-IND-003: Complete a Practical Learning Activity

Primary persona: Learner, Student, Career Changer.

Entry point: An individual is participating in a learning experience that includes practical activities.

User goal: Apply acquired knowledge through an exercise, laboratory, simulation, assignment, or project.

Preconditions:

- The learning activity is available.
- Required instructions and resources are accessible.
- Any safety requirements are communicated.

Main flow:

1. The individual opens the practical activity.
2. The platform presents objectives, instructions, and expected outputs.
3. The individual reviews the required tools, resources, and safety information.
4. The individual performs the activity.
5. The individual records relevant work or results.
6. The individual submits the required output when submission is supported.
7. The platform records completion or submission status.
8. The individual receives available feedback.

Alternative flows:

- If required resources are unavailable, the platform communicates alternatives where possible.
- If the activity requires specialized equipment, the platform identifies the dependency.
- If the submission is incomplete, the platform explains what remains.
- If the activity is assessed, the platform communicates the assessment process.
- If an activity is interrupted, the platform preserves recoverable progress where supported.

Expected outcome:

The individual has completed or attempted a practical activity and has an appropriate record of participation.

Trust and safety considerations:

- Safety instructions must be appropriate to the activity.
- Completion must not be confused with successful competency verification.
- Submitted work must have clear ownership and attribution information.

Related requirements: Learning, assessment, and evidence ("LRN", "ASM").

---

4.4 UJ-IND-004: Build and Document a Practical Project

Primary persona: Student, Engineer, Technologist, Researcher, Entrepreneur.

Entry point: An individual wants to create a practical solution or document existing work.

User goal: Develop a project and preserve evidence of the work.

Preconditions:

- The individual has access to the relevant project or collaboration capabilities.
- Applicable ownership and participation rules are understood.

Main flow:

1. The individual identifies a problem or project objective.
2. The individual defines the intended outcome.
3. The individual creates or joins a project.
4. The individual identifies relevant tasks, resources, and collaborators.
5. The individual performs project activities.
6. The individual records relevant design decisions, outputs, and results.
7. The individual documents contributions and attribution.
8. The individual completes or publishes the project according to its visibility settings.

Alternative flows:

- If collaboration is required, the individual invites or joins appropriate participants.
- If the project scope changes, relevant project information is updated.
- If a collaborator leaves, ownership and access are handled through the applicable policy.
- If the project contains confidential information, access is restricted.
- If a project cannot be completed, its status and available work are retained appropriately.

Expected outcome:

The individual has a documented project or practical work record that can support learning, collaboration, assessment, or professional presentation.

Trust and privacy considerations:

- Contributions and ownership must be represented accurately.
- Confidential information must not become publicly visible by default.
- Project completion must not automatically imply independent verification.

Related requirements: Learning, assessment, professional development, and collaboration ("LRN", "ASM", "PRO", "COM").

---

4.5 UJ-IND-005: Submit Evidence for Competency Assessment

Primary persona: Learner, Student, Engineer, Technologist.

Entry point: An individual wants to demonstrate a defined competency.

User goal: Submit appropriate evidence for assessment.

Preconditions:

- A competency or assessment framework is available.
- Assessment criteria are defined.
- An authorized assessment process exists.
- The individual can access the submission workflow.

Main flow:

1. The individual selects a competency or assessment opportunity.
2. The platform presents the relevant criteria and evidence requirements.
3. The individual reviews the requirements.
4. The individual prepares supporting evidence.
5. The individual submits the evidence.
6. The platform validates the submission structure and records its provenance.
7. The assessment is assigned according to the applicable authorization rules.
8. The assessor reviews the evidence against the defined criteria.
9. The assessment decision and feedback are recorded.
10. The individual receives the outcome.

Alternative flows:

- If evidence is incomplete, the platform communicates the missing information.
- If the submission is invalid, the platform explains the issue.
- If the assessor identifies a conflict of interest, reassignment is handled through the applicable process.
- If additional evidence is required, the individual receives a request.
- If the assessment is unsuccessful, the platform communicates the result and any available reassessment process.
- If the individual disputes the decision, the applicable appeal process is followed.

Expected outcome:

An assessment outcome is recorded with appropriate supporting evidence, criteria, and decision history.

Trust and privacy considerations:

- Assessors must have appropriate authority for the assessment.
- Assessment decisions must be traceable.
- Evidence access must be restricted to authorized participants.
- Submission does not guarantee a positive assessment result.

Related requirements: Assessment and evidence, credentials ("ASM", "CRD").

---

4.6 UJ-IND-006: Showcase Professional Capabilities

Primary persona: Engineer, Technologist, Student, Freelancer, Researcher.

Entry point: An individual wants to present professional capabilities and achievements.

User goal: Build a professional profile and portfolio.

Preconditions:

- The individual has an account.
- Profile and portfolio capabilities are available.

Main flow:

1. The individual opens their professional profile.
2. The individual adds relevant professional information.
3. The individual identifies skills and competencies.
4. The individual adds projects, work records, and supporting evidence.
5. The platform distinguishes self-declared information from assessed or verified information.
6. The individual configures visibility settings.
7. The individual reviews the profile as permitted by those settings.
8. The individual publishes or updates the profile.

Alternative flows:

- If evidence is unavailable, the individual may present a self-declared claim where permitted.
- If a credential is awaiting verification, its status remains clear.
- If an individual changes visibility settings, the platform applies the appropriate access rules.
- If information is disputed or found to be inaccurate, the applicable correction or review process is followed.

Expected outcome:

The individual has a professional profile that communicates capabilities and achievements with clear evidence and verification status.

Trust and privacy considerations:

- Self-declared skills must not appear independently verified.
- Credentials must retain their actual issuer and verification status.
- Individuals must control appropriate profile and portfolio visibility.

Related requirements: Professional development and credentials ("PRO", "CRD").

---

4.7 UJ-IND-007: Find a Mentor or Professional Community

Primary persona: Learner, Student, Career Changer, Engineer, Mentor.

Entry point: An individual wants guidance, technical discussion, or professional connections.

User goal: Establish a useful professional or learning relationship.

Preconditions:

- Relevant community or mentorship capabilities are available.
- Applicable participation and moderation policies are in place.

Main flow:

1. The individual identifies a learning, technical, or professional need.
2. The individual explores relevant communities, experts, or mentorship opportunities.
3. The platform presents available profiles and participation information.
4. The individual reviews suitability and expectations.
5. The individual requests to join a community or establish a mentorship relationship.
6. The relevant participant accepts or declines where approval is required.
7. Participants agree on the interaction context and expectations.
8. The relationship or community participation begins.
9. Participants contribute, communicate, and review progress.

Alternative flows:

- If no suitable mentor is available, the platform presents other discovery options.
- If a request is declined, the individual may explore alternatives.
- If a participant violates community policy, reporting and moderation processes apply.
- If a mentorship relationship ends, participants retain appropriate control over future contact.
- If paid professional services are offered, the commercial engagement process applies separately.

Expected outcome:

The individual establishes an appropriate community or professional relationship.

Trust and safety considerations:

- Participation must respect consent and boundaries.
- Moderation and reporting mechanisms must be available.
- Mentorship must not imply guaranteed outcomes.
- Minors or other protected groups require appropriate safeguarding controls where applicable.

Related requirements: Community and collaboration, professional development ("COM", "PRO").

---

4.8 UJ-IND-008: Discover and Participate in an Economic Opportunity

Primary persona: Freelancer, Engineer, Consultant, Student, Entrepreneur, Researcher.

Entry point: An individual wants to find employment, a project, a contract, funding, or another relevant opportunity.

User goal: Discover and pursue a suitable economic opportunity.

Preconditions:

- Relevant opportunities are published.
- Opportunity participation requirements are defined.
- Appropriate moderation and reporting mechanisms exist.

Main flow:

1. The individual identifies an economic or professional goal.
2. The individual explores relevant opportunities.
3. The platform presents opportunity details, eligibility, expectations, and terms.
4. The individual reviews the opportunity.
5. The individual evaluates their suitability.
6. The individual submits an expression of interest or application.
7. The opportunity owner reviews the submission.
8. The parties communicate through the permitted engagement process.
9. The parties establish an agreement outside or through an explicitly supported platform workflow.
10. The opportunity progresses according to the agreed terms.

Alternative flows:

- If the opportunity is closed, the platform communicates its status.
- If eligibility requirements are not met, the platform explains the restriction.
- If an application is rejected, the individual receives an appropriate status update.
- If an opportunity appears misleading or fraudulent, reporting and moderation processes apply.
- If the parties cannot agree on terms, the engagement does not proceed.
- If payment or dispute handling is not supported by EngHub, the platform must not imply that it provides those services.

Expected outcome:

The individual discovers and pursues a relevant opportunity, with the engagement outcome recorded where supported.

Trust and commercial considerations:

- Opportunity terms must be transparent.
- The platform must distinguish discovery from a guaranteed engagement.
- Commercial agreements require appropriate contractual and legal treatment.
- EngHub must not imply that it is a bank, payment institution, or guarantor by default.

Related requirements: Economic opportunities and professional development ("OPP", "PRO").

---

4.9 UJ-IND-009: Share Technical Knowledge

Primary persona: Engineer, Educator, Researcher, Mentor, Technologist.

Entry point: An individual wants to contribute useful technical knowledge.

User goal: Publish or share a technical resource with an appropriate audience.

Preconditions:

- Knowledge contribution capabilities are available.
- Content ownership and moderation policies are established.

Main flow:

1. The individual identifies a topic or knowledge contribution.
2. The individual creates a resource or contribution.
3. The individual identifies relevant disciplines and subjects.
4. The individual reviews ownership, attribution, and licensing information.
5. The individual submits or publishes the contribution.
6. The platform applies applicable moderation and governance checks.
7. The contribution becomes available according to its visibility settings.
8. Other participants discover, discuss, or reuse the resource under its stated terms.

Alternative flows:

- If the content contains third-party material, appropriate rights and attribution must be established.
- If moderation is required, publication remains pending until the applicable review is completed.
- If content is disputed, the relevant reporting and review process applies.
- If a resource becomes outdated, the contributor or authorized maintainer can update its status.

Expected outcome:

A technical knowledge contribution is available to its intended audience with appropriate attribution and governance.

Trust and intellectual property considerations:

- Content ownership must be respected.
- Third-party material must not be presented as original work.
- Licensing and reuse conditions must be clear.
- Publication does not imply that every technical claim has been independently validated.

Related requirements: Community and collaboration, education ("COM", "EDU").

---

5. Organizational User Journeys

5.1 UJ-ORG-001: Register an Organization

Primary persona: Educational Institution, Employer, Engineering Company, Research Institution, Startup.

Entry point: An organization wants to establish a presence on EngHub.

User goal: Register an organizational profile and establish initial administration.

Preconditions:

- Organizational registration is available.
- Registration and membership policies are defined.

Main flow:

1. An authorized representative opens organizational registration.
2. The representative provides the required organization information.
3. The platform validates the submitted information.
4. The representative accepts the applicable organizational terms.
5. The platform creates the organizational record.
6. The representative receives the initial organizational administration permissions.
7. The representative completes the organizational profile.
8. The organization can manage its permitted activities.

Alternative flows:

- If required information is missing, the platform explains the validation failure.
- If the organization already exists, the platform provides an appropriate review or membership route.
- If registration requires manual review, the organization receives a pending status.
- If the representative cannot establish authority, the platform must not grant unrestricted organizational administration.

Expected outcome:

An organizational record is established with an appropriate status and authorized representative.

Trust considerations:

- Registration does not automatically establish verified institutional status.
- Organizational claims must remain distinguishable from verified information.
- Administrative permissions must be explicitly assigned.

Related requirements: Organization management ("ORG").

---

5.2 UJ-ORG-002: Invite and Manage Organization Members

Primary persona: Organizational Administrator.

Entry point: An organization wants to collaborate with employees, educators, researchers, or other participants.

User goal: Establish and manage organization membership.

Preconditions:

- The organization has an active record.
- The representative has appropriate membership administration permissions.

Main flow:

1. The administrator opens organization membership management.
2. The administrator identifies the intended participant.
3. The administrator sends an invitation or initiates an approved membership process.
4. The participant receives the invitation.
5. The participant accepts or declines.
6. The platform records the membership relationship.
7. The administrator assigns permitted organization-scoped responsibilities.
8. Membership and authorization changes are recorded.

Alternative flows:

- If an invitation expires, the administrator may issue another.
- If an invitation is declined, membership is not established.
- If a participant leaves, membership is revoked or deactivated according to policy.
- If an administrator loses authority, the platform must prevent further unauthorized membership changes.
- If a member disputes an assignment, the appropriate review process applies.

Expected outcome:

The organization has an appropriately managed membership structure.

Trust and privacy considerations:

- Membership does not grant unrestricted access to individual data.
- Permissions must be organization-scoped.
- Membership changes must be auditable.
- Individuals must retain appropriate personal account control.

Related requirements: Organization management, identity and authorization ("ORG", "IDN", "ADM").

---

5.3 UJ-ORG-003: Publish an Educational Program

Primary persona: Educational Institution, Training Organization.

Entry point: An institution wants to make an educational program available.

User goal: Publish a structured learning program for eligible participants.

Preconditions:

- The organization has appropriate publishing permissions.
- Educational program governance is established.
- Required content and assessment information are available.

Main flow:

1. An authorized representative opens program management.
2. The representative creates a program.
3. The institution defines the intended audience and learning objectives.
4. The institution organizes the relevant educational resources and activities.
5. The institution defines enrollment and participation requirements.
6. The institution configures assessment and completion conditions where applicable.
7. The institution reviews the program.
8. The program is submitted for any required approval.
9. The program is published according to the applicable governance process.
10. Eligible participants can discover and join it.

Alternative flows:

- If required information is incomplete, the platform explains what must be corrected.
- If review is required, the program remains unpublished until approval.
- If a program is suspended or withdrawn, its status is communicated to affected participants.
- If content changes materially, the platform preserves appropriate version history.

Expected outcome:

An educational program is available to its intended audience with clear objectives and participation conditions.

Trust considerations:

- The institution's verified status must be represented accurately.
- Program completion must not be presented as professional licensure.
- Assessment and credential claims must reflect actual authority.

Related requirements: Education, organizations, assessment ("EDU", "ORG", "ASM").

---

5.4 UJ-ORG-004: Publish a Professional or Economic Opportunity

Primary persona: Employer, Engineering Company, Startup, Research Institution.

Entry point: An organization wants to attract candidates, collaborators, or service providers.

User goal: Publish an opportunity with transparent requirements.

Preconditions:

- The organization has the necessary publication permissions.
- Opportunity categories and moderation rules are defined.

Main flow:

1. The organization opens opportunity management.
2. An authorized representative selects the opportunity type.
3. The representative provides the opportunity description.
4. The representative defines eligibility, required capabilities, location or remote conditions, and relevant terms.
5. The representative reviews the opportunity for accuracy and compliance.
6. The opportunity is submitted for any required moderation.
7. The opportunity is published.
8. Interested participants discover and respond.
9. The organization reviews submissions.
10. The organization communicates the next steps to relevant participants.

Alternative flows:

- If the opportunity is incomplete, publication is rejected or returned for correction.
- If moderation identifies a policy violation, the opportunity is withheld or restricted.
- If the opportunity expires, its status is updated.
- If the opportunity is withdrawn, affected participants receive an appropriate update.
- If a participant reports misleading terms, the reporting process is initiated.

Expected outcome:

The organization publishes an opportunity that participants can evaluate and pursue.

Trust considerations:

- Opportunity terms must be clear and accurate.
- Publication does not establish that an organization can fulfill every advertised commitment.
- Moderation decisions must be traceable.
- The platform must not guarantee hiring, funding, or commercial outcomes.

Related requirements: Organizations and economic opportunities ("ORG", "OPP").

---

5.5 UJ-ORG-005: Establish an Industry or Research Collaboration

Primary persona: Engineering Company, Research Institution, Educational Institution, Startup.

Entry point: Two or more organizations identify a shared technical, research, or educational objective.

User goal: Establish a collaboration with clear responsibilities.

Preconditions:

- Relevant organization and collaboration capabilities are available.
- Participants have appropriate authority to represent their organizations.

Main flow:

1. An organization identifies a collaboration objective.
2. The representative discovers relevant organizations or expertise.
3. The representative initiates a collaboration proposal.
4. The receiving organization reviews the proposal.
5. Both parties discuss objectives, responsibilities, and expected contributions.
6. The parties agree on participation conditions.
7. Authorized representatives confirm the collaboration.
8. The collaboration is recorded where supported.
9. Participants carry out the agreed activities.
10. Progress and outcomes are documented according to the agreement.

Alternative flows:

- If the proposal is declined, no collaboration is established.
- If a party lacks representation authority, confirmation is withheld.
- If responsibilities change, the parties review and update the agreement.
- If a conflict arises, the parties follow their agreed resolution process.
- If the collaboration involves confidential information, appropriate controls must be established before access is granted.

Expected outcome:

Organizations establish a collaboration with identifiable participants, responsibilities, and boundaries.

Trust considerations:

- EngHub must not treat a proposal as a binding agreement.
- Intellectual property and confidentiality must be addressed explicitly.
- Organizational representatives must have appropriate authority.
- External contracts remain subject to the parties' legal and commercial arrangements.

Related requirements: Organizations, community and collaboration, economic opportunities ("ORG", "COM", "OPP").

---

6. Cross-Journey States and Recovery

The following conditions can occur across multiple journeys and must be considered in product design.

6.1 Authentication and session interruption

If a user loses an authenticated session during an activity:

- The platform must protect restricted information.
- Recoverable progress should be retained where supported.
- The user must be able to authenticate again.
- The platform must not silently complete a restricted action.

6.2 Incomplete or invalid submissions

If a submission is incomplete or invalid:

- The platform must communicate the reason.
- The user should be able to correct and resubmit where permitted.
- The system must preserve relevant submission history.
- Invalid submissions must not be treated as accepted evidence.

6.3 Authorization failure

If a user attempts an action without the required permission:

- The platform must deny the action.
- The platform should communicate an appropriate explanation.
- Restricted information must not be disclosed through error messages.
- Relevant security events must be recorded where required.

6.4 Content and opportunity moderation

If content or an opportunity is reported:

- The report must enter an appropriate review process.
- Access restrictions must follow the applicable policy.
- Review outcomes must be recorded.
- Participants must receive appropriate status information.
- Appeals or further review must be available where required.

6.5 Disputed assessment outcomes

If an assessment decision is disputed:

- The original decision and evidence must remain traceable.
- The dispute must follow an established review process.
- Reviewers must have appropriate authority.
- Reassessment must not silently overwrite the original outcome.

6.6 Withdrawal and deletion

When an individual or organization withdraws from an activity:

- Participation status must be updated.
- Access must be reviewed.
- Ownership and responsibilities must be handled appropriately.
- Retention obligations must be respected.
- Historical records must not be silently altered where auditability is required.

---

7. Journey-to-Pillar Mapping

Journey| Education| Competency| Professional Growth| Economic Participation| Community and Knowledge
Account registration| Supporting| Supporting| Supporting| Supporting| Supporting
Discover learning| Primary| Supporting| Supporting| —| Supporting
Complete practical activity| Primary| Primary| Supporting| —| Supporting
Build project| Supporting| Primary| Supporting| Supporting| Primary
Submit competency evidence| Supporting| Primary| Supporting| —| Supporting
Showcase capabilities| —| Primary| Primary| Supporting| Supporting
Find mentor or community| Supporting| Supporting| Primary| Supporting| Primary
Discover opportunity| —| Supporting| Primary| Primary| Supporting
Share technical knowledge| Supporting| Supporting| Supporting| Supporting| Primary
Register organization| Supporting| Supporting| Supporting| Supporting| Supporting
Manage membership| Supporting| Supporting| Supporting| Supporting| Primary
Publish educational program| Primary| Supporting| Supporting| —| Supporting
Publish opportunity| —| Supporting| Supporting| Primary| Supporting
Establish collaboration| Supporting| Supporting| Supporting| Supporting| Primary

The mapping describes relationships between journeys and product pillars. It does not determine implementation priority or release inclusion.

---

8. Journey Quality and Acceptance

Each implemented journey should be reviewed against the following quality criteria.

8.1 Usability

- The user can understand the purpose of the journey.
- Required information is communicated clearly.
- Actions and next steps are understandable.
- Errors provide actionable guidance.
- The journey avoids unnecessary steps.

8.2 Accessibility

- The journey supports applicable accessibility requirements.
- Controls and content are usable through supported assistive technologies.
- Important information is not communicated through color alone.
- Forms and validation messages are understandable.
- Alternative access conditions are considered.

8.3 Security and privacy

- Authentication and authorization are enforced.
- Personal information is protected.
- Consent and visibility choices are respected.
- Sensitive actions are auditable where required.
- Unauthorized access is denied.

8.4 Reliability

- Interrupted journeys have appropriate recovery behavior.
- Submissions have clear status information.
- Duplicate actions are handled safely.
- Relevant state changes are traceable.
- Users receive clear feedback when an operation fails.

8.5 Verifiability

- Journey outcomes can be observed or measured.
- Acceptance criteria are linked to relevant requirements.
- Important alternative and failure paths are testable.
- Success is not inferred from page views or clicks alone.

---

9. Journey Prioritization and Release Scope

These journeys describe the long-term product experience.

They do not authorize implementation of every described capability.

The proposed initial-release scope in "Product Scope" (scope.md) is the authority for R1 inclusion.

Before a journey is implemented, the responsible team must establish:

1. Which user goal is being addressed.
2. Which requirements support the journey.
3. Whether those requirements are accepted.
4. Whether the capabilities are included in an approved release scope.
5. Which dependencies and authorization rules apply.
6. How the journey will be tested.
7. How the outcome will be measured.

A journey may be implemented incrementally. The initial release does not need to deliver every stage of the central EngHub journey.

---

10. Open Questions

ID| Question| Affected journeys
OQ-JRN-001| Which user journeys are included in the approved initial release?| All
OQ-JRN-002| Which account recovery and verification flows are required?| UJ-IND-001
OQ-JRN-003| Which learning formats and practical activities are supported initially?| UJ-IND-002, UJ-IND-003
OQ-JRN-004| Which project collaboration capabilities are required for the initial release?| UJ-IND-004, UJ-ORG-005
OQ-JRN-005| Which assessment and reassessment workflows are required?| UJ-IND-005
OQ-JRN-006| Which profile and portfolio visibility settings are approved?| UJ-IND-006
OQ-JRN-007| Which community and communication capabilities are included initially?| UJ-IND-007, UJ-IND-009
OQ-JRN-008| Which opportunity categories and application workflows are supported?| UJ-IND-008, UJ-ORG-004
OQ-JRN-009| What moderation and reporting processes are required for user-generated content and opportunities?| UJ-IND-007, UJ-IND-008, UJ-IND-009, UJ-ORG-004
OQ-JRN-010| Which organizational verification processes are required?| UJ-ORG-001, UJ-ORG-002
OQ-JRN-011| Which organizational collaboration workflows are supported?| UJ-ORG-005
OQ-JRN-012| What retention and deletion behavior applies to incomplete journeys and historical records?| All
OQ-JRN-013| Which accessibility and offline or low-connectivity scenarios must be supported?| All
OQ-JRN-014| Which economic transactions, if any, will be handled directly by EngHub?| UJ-IND-008, UJ-ORG-004, UJ-ORG-005

Open questions must be resolved through the relevant product requirement, scope decision, policy, or dedicated specification. They must not be settled through undocumented implementation assumptions.

---

11. Document Governance

11.1 Ownership and approval

Attribute| Value
Document owner| EngHub Product Team
Document status| Draft for review
Document version| 1.0.0
Approval authority| Project owner
Last updated| 2026-12-27
Approval date| Pending

11.2 Change control

Changes to this document must:

1. Preserve journey identifiers unless a documented restructuring requires otherwise.
2. Explain changes to journey goals, actors, or outcomes.
3. Review impacts on User Personas and Product Requirements.
4. Maintain consistency with the Product Vision.
5. Identify new authorization, privacy, security, and operational implications.
6. Review affected success metrics.
7. Avoid treating long-term journeys as release commitments.

Retired journey identifiers must not be reused for unrelated journeys.

11.3 Approval criteria

This document is ready for approval when:

- The journeys represent the intended EngHub product experience.
- Individual and organizational participation are covered.
- The non-linear central journey is preserved.
- Alternative and failure paths are sufficiently defined.
- Trust, privacy, accessibility, and authorization considerations are addressed.
- Journey scope is consistent with Product Requirements and Product Scope.
- Each journey has identifiable outcomes that can be measured.
- Open questions are understood and assigned for resolution.

Approval of this document does not authorize implementation of the journeys.

---

12. References

- "Product Vision" (product-vision.md)
- "Product Requirements" (product-requirements.md)
- "User Personas" (user-personas.md)
- "Product Scope" (scope.md)
- "Success Metrics" (success-metrics.md)
- "Economic Participation" (economic-participation.md)
- "System Architecture" (../architecture/system-architecture.md)
- "Domain Model" (../architecture/domain-model.md)

---

End of document.
