EngHub Success Metrics

Document status: Draft for review
Document version: 1.0.0
Document owner: EngHub Product Team
Document type: Product measurement framework
Repository: "hetfs/enghub"
Path: "docs/product/success-metrics.md"
Last updated: 2026-12-27
Approval status: Pending

---

1. Introduction

1.1 Purpose

This document defines how EngHub measures product performance, user outcomes, and progress toward its long-term vision.

It establishes a consistent framework for:

- Measuring meaningful user outcomes.
- Evaluating progress across the five product pillars.
- Understanding whether users achieve their intended goals.
- Measuring the quality and effectiveness of learning experiences.
- Evaluating competency development and verification.
- Assessing professional and economic participation.
- Measuring community and organizational value.
- Monitoring trust, safety, accessibility, and platform reliability.
- Establishing baselines, targets, and continuous improvement processes.

The purpose of measurement is to determine whether EngHub creates meaningful value, not simply whether users interact with the platform.

1.2 Product measurement principle

EngHub connects learning, practical experience, competency verification, professional development, economic participation, and collaborative knowledge creation.

Its measurement framework must therefore distinguish between:

1. Activity: What users do.
2. Progress: How users advance toward an intended outcome.
3. Achievement: What users successfully accomplish.
4. Verification: Whether an achievement or capability has been appropriately evaluated.
5. Impact: Whether the outcome creates meaningful value for individuals, organizations, or society.

These categories must not be treated as interchangeable.

For example:

- Course enrollment does not prove learning.
- Course completion does not prove competency.
- Project submission does not prove project quality.
- A competency assessment does not automatically establish professional licensure.
- An opportunity application does not prove employment.
- A community post does not necessarily represent a useful contribution.
- A published opportunity does not prove a successful economic engagement.

Metrics must reflect these distinctions.

1.3 Measurement authority

This document defines product measurement concepts and KPI definitions.

It does not independently authorize:

- New product capabilities.
- Initial-release scope expansion.
- Collection of additional personal information.
- Financial transactions.
- External verification services.
- A specific analytics platform, data warehouse, or instrumentation technology.

Product requirements, approved scope, engineering standards, privacy policies, and applicable governance decisions remain authoritative for those matters.

---

2. Measurement Principles

2.1 Outcome-oriented measurement

Metrics should measure progress toward meaningful user and organizational outcomes.

Activity metrics may provide diagnostic information, but they must not replace outcome measures.

2.2 Evidence-based measurement

A metric must have a defined source, calculation method, measurement window, and interpretation.

Claims about competency, verification, economic outcomes, or organizational impact must rely on appropriate evidence.

2.3 Multidisciplinary measurement

EngHub serves software engineering, electronics, mechanical engineering, civil engineering, agricultural technology, health technology, and other technical disciplines.

Measurement must accommodate differences in:

- Learning formats.
- Practical activities.
- Assessment methods.
- Competency frameworks.
- Evidence types.
- Professional contexts.
- Economic opportunities.

A single discipline-specific measurement model must not be imposed across the entire platform.

2.4 Balanced measurement

No single metric should determine product success.

The framework must balance:

- User outcomes.
- Product adoption.
- Learning effectiveness.
- Competency development.
- Professional and economic outcomes.
- Community quality.
- Organizational value.
- Platform quality and trust.

2.5 Quality over volume

Higher activity does not automatically indicate better outcomes.

For example, more community posts may increase moderation workload without improving knowledge exchange.

Metrics must discourage low-quality activity, misleading claims, artificial engagement, and unnecessary collection of personal information.

2.6 Privacy and data minimization

Measurement must follow purpose limitation, data minimization, access control, retention requirements, and applicable data protection obligations.

Sensitive assessment evidence, personal information, private communications, and financial information must not be exposed through analytics or reporting.

2.7 Explicit release boundaries

Long-term product metrics do not automatically become initial-release requirements.

Measurement capabilities must be introduced according to approved product scope and technical readiness.

---

3. Product Outcome Framework

3.1 North-star outcome

EngHub's north-star outcome is:

People and organizations achieve meaningful, evidence-backed progress through connected engineering, technology, and applied-skills experiences.

This outcome reflects the complete product philosophy rather than one isolated feature or activity.

EngHub should measure meaningful progress across its five product pillars while preserving the differences between their outcomes.

3.2 North-star measurement approach

The proposed primary measure is:

Monthly Participants Achieving a Meaningful Outcome (MPAMO).

Definition:

The number of distinct individual participants who achieve at least one qualifying, evidence-backed outcome during a calendar month.

A qualifying outcome must:

1. Be associated with a defined product outcome.
2. Have an identifiable completion or decision state.
3. Be supported by the required evidence or system record.
4. Meet the relevant quality and validity conditions.
5. Be attributable to an eligible participant.
6. Avoid counting an ordinary activity as an achievement.

Examples of qualifying outcomes may include:

- Completing a learning activity with a recorded learning outcome.
- Completing a practical activity that produces assessable work.
- Receiving an assessment decision based on submitted evidence.
- Obtaining an appropriately verified competency.
- Publishing a professional portfolio item that meets defined publication requirements.
- Completing a meaningful community knowledge contribution.
- Establishing a documented professional or organizational collaboration.
- Successfully completing an eligible economic engagement.

The qualifying outcome definitions must be governed by the relevant product domain.

3.3 North-star interpretation

MPAMO is a proposed cross-product outcome measure, not a claim that every outcome has equal value.

Reports must:

- Break down participants by product pillar.
- Identify the qualifying outcome achieved.
- Distinguish first-time and returning participants.
- Avoid counting repeated events as additional unique participants.
- Report relevant quality and trust guardrails.
- Identify outcomes that cannot yet be measured reliably.

MPAMO must not be used alone to evaluate learning quality, competency quality, commercial success, or community health.

Its usefulness must be validated after real product usage begins.

3.4 Supporting outcome dimensions

The north-star measure is supported by five outcome dimensions.

Product pillar| Intended outcome
Education and Learning| Individuals develop relevant knowledge and apply it through meaningful learning experiences.
Competency Development and Verification| Individuals demonstrate capabilities through appropriate evidence and evaluation.
Professional Growth and Development| Individuals build credible professional identities, relationships, and development pathways.
Earning and Economic Participation| Individuals and organizations discover and participate in legitimate economic opportunities.
Community, Collaboration, and Knowledge| Participants exchange useful knowledge and make meaningful collaborative contributions.

These dimensions must be reported separately rather than combined into an unsupported composite score.

---

4. Metric Classification

Every metric must have a defined classification.

4.1 Outcome metrics

Outcome metrics measure whether users or organizations achieve intended results.

Examples:

- Demonstrated learning outcomes.
- Verified competency achievements.
- Successful professional development outcomes.
- Completed economic engagements.
- Useful knowledge contributions.
- Established collaborations.

4.2 Leading indicators

Leading indicators help explain or predict future outcomes.

Examples:

- Learning pathway enrollment.
- Practical activity participation.
- Assessment submission rates.
- Portfolio publication.
- Opportunity discovery.
- Community participation.

Leading indicators must not be presented as proof of successful outcomes.

4.3 Guardrail metrics

Guardrail metrics monitor conditions that must not deteriorate while the product grows.

Examples:

- Assessment dispute rates.
- Opportunity fraud reports.
- Moderation response times.
- Unauthorized data access incidents.
- Accessibility defects.
- Service availability.
- Data integrity failures.

4.4 Operational metrics

Operational metrics measure the reliability and maintainability of the platform.

Examples:

- Request failure rates.
- API latency.
- Background processing failures.
- Backup restoration results.
- Deployment failures.
- Incident recovery time.

Operational metrics support product success but do not independently demonstrate user value.

---

5. Product KPI Framework

The following metrics are proposed for product measurement. Their definitions require validation against the final domain model and approved product requirements before implementation.

5.1 Education and Learning

Objective: Determine whether learners discover relevant educational experiences, participate meaningfully, and achieve intended learning outcomes.

ID| Metric| Definition
KPI-EDU-001| Learning activation rate| Eligible new learners who begin a learning activity within the defined activation window, divided by eligible new learners.
KPI-EDU-002| Learning activity completion rate| Eligible learning activities completed divided by eligible learning activities started within the measurement cohort.
KPI-EDU-003| Learning outcome achievement rate| Learners meeting defined learning outcome criteria divided by learners evaluated against those criteria.
KPI-EDU-004| Learning pathway progression rate| Enrolled learners who advance to the next defined pathway milestone divided by eligible enrolled learners.
KPI-EDU-005| Practical learning participation rate| Active learners who participate in at least one qualifying practical activity during the measurement period.
KPI-EDU-006| Learning abandonment rate| Eligible learning activities abandoned before completion divided by eligible started activities.

Interpretation requirements:

- Completion must follow the activity's defined completion criteria.
- Learning outcome achievement must use an explicit assessment or evaluation method.
- Abandonment must account for withdrawal, suspension, and incomplete activity states.
- Comparisons must account for differences in activity length, discipline, and delivery format.

Course views, enrollment counts, and time spent may be retained as diagnostic indicators but must not replace outcome measures.

5.2 Competency Development and Verification

Objective: Measure whether individuals demonstrate capabilities and receive credible, evidence-based evaluation.

ID| Metric| Definition
KPI-CMP-001| Assessment submission rate| Eligible learners submitting required assessment evidence divided by eligible learners expected to submit.
KPI-CMP-002| Assessment completion rate| Assessments receiving a final decision divided by assessments submitted and eligible for evaluation.
KPI-CMP-003| Evidence acceptance rate| Submitted evidence accepted as sufficient for the applicable assessment criteria divided by evidence evaluated.
KPI-CMP-004| Competency verification rate| Competency claims receiving an approved verification outcome divided by competency claims reaching a final decision.
KPI-CMP-005| Assessment turnaround time| Time between a valid assessment submission and its final evaluation decision.
KPI-CMP-006| Assessment dispute rate| Assessment decisions receiving a valid dispute divided by assessment decisions eligible for dispute.
KPI-CMP-007| Verification reversal rate| Final verification decisions subsequently reversed through an approved review process divided by final verification decisions.

Interpretation requirements:

- Assessment submission must remain distinct from assessment completion.
- Self-declared, evaluated, and independently verified competency records must remain distinguishable.
- Verification rates must not be used as direct measures of assessment quality.
- Assessment difficulty and discipline-specific evaluation methods must be considered.
- Reversals and disputes must be interpreted with appropriate context.

A high verification rate is not automatically desirable if evaluation criteria are weak or inconsistent.

5.3 Professional Growth and Development

Objective: Measure whether individuals establish credible professional identities and make meaningful progress toward professional goals.

ID| Metric| Definition
KPI-PRO-001| Professional profile activation rate| Eligible individuals completing the defined professional profile requirements divided by eligible individuals starting profile setup.
KPI-PRO-002| Portfolio publication rate| Eligible individuals publishing at least one portfolio item divided by eligible professional profile holders.
KPI-PRO-003| Evidence-backed portfolio rate| Published portfolio items meeting defined evidence and attribution requirements divided by eligible published portfolio items.
KPI-PRO-004| Mentorship participation rate| Eligible participants completing a defined mentorship interaction during the measurement period.
KPI-PRO-005| Professional progression rate| Participants achieving a documented professional development milestone divided by participants enrolled in the corresponding development pathway.
KPI-PRO-006| Professional opportunity progression rate| Eligible participants progressing beyond initial discovery or application into a documented opportunity stage.

Interpretation requirements:

- Profile completion is an activation measure, not proof of professional credibility.
- Portfolio publication must respect ownership, attribution, licensing, and confidentiality.
- Mentorship activity must distinguish voluntary developmental relationships from paid services.
- Professional progression must use documented milestones.
- Opportunity progression must not be interpreted as employment or commercial success.

5.4 Earning and Economic Participation

Objective: Measure whether participants discover legitimate opportunities and progress toward meaningful economic outcomes.

ID| Metric| Definition
KPI-ECO-001| Opportunity discovery rate| Eligible participants discovering at least one relevant opportunity during the measurement period.
KPI-ECO-002| Opportunity engagement rate| Eligible participants taking a defined action on a discovered opportunity divided by participants exposed to that opportunity.
KPI-ECO-003| Opportunity application rate| Eligible opportunity applications submitted divided by eligible opportunity detail views or qualified discovery events.
KPI-ECO-004| Opportunity progression rate| Eligible applications or expressions of interest advancing to a documented subsequent stage.
KPI-ECO-005| Successful engagement rate| Eligible commercial engagements reaching their defined successful completion state divided by eligible engagements initiated.
KPI-ECO-006| Opportunity quality report rate| Valid reports concerning misleading, fraudulent, exploitative, or otherwise non-compliant opportunities divided by published opportunities.

Interpretation requirements:

- Opportunity views and applications are leading indicators.
- Opportunity publication does not establish legitimacy without the required governance checks.
- Application progression does not guarantee employment.
- Commercial success must use a documented completion definition.
- Payments, fees, escrow, refunds, taxes, and payouts must not be included in measurement until the associated capabilities and legal requirements are approved.
- The initial release must not report transaction success where no transaction workflow exists.

Economic outcome measurement must respect the separate boundaries between opportunity discovery, recruitment, professional services, contracts, and commercial transactions.

5.5 Community, Collaboration, and Knowledge

Objective: Measure whether participants exchange useful knowledge, collaborate effectively, and contribute to a trustworthy technical community.

ID| Metric| Definition
KPI-COM-001| Meaningful community participation rate| Eligible community members completing at least one qualifying contribution or knowledge interaction during the measurement period.
KPI-COM-002| Knowledge contribution rate| Eligible participants publishing qualifying technical knowledge contributions during the measurement period.
KPI-COM-003| Knowledge usefulness rate| Eligible knowledge contributions meeting a defined usefulness criterion divided by contributions evaluated against that criterion.
KPI-COM-004| Question resolution rate| Eligible technical questions reaching an accepted resolution divided by eligible questions submitted.
KPI-COM-005| Collaboration completion rate| Eligible collaborative activities reaching their defined completion state divided by eligible activities initiated.
KPI-COM-006| Moderation response time| Time between a valid moderation report and the first documented moderation action.
KPI-COM-007| Community safety incident rate| Confirmed community policy violations divided by an explicitly defined participation denominator.

Interpretation requirements:

- Posting frequency must not be treated as knowledge quality.
- A question response must not automatically count as a resolution.
- Accepted answers and knowledge resources must have appropriate quality criteria.
- Moderation activity must be interpreted alongside report volume, severity, and resolution quality.
- Community participation must distinguish voluntary contributions from paid professional services.

---

6. Organizational Success Metrics

Objective: Determine whether organizations gain meaningful value from participating in EngHub.

ID| Metric| Definition
KPI-ORG-001| Organization activation rate| Eligible organizations completing the defined foundational setup requirements divided by organizations beginning registration.
KPI-ORG-002| Organization member activation rate| Invited members completing the required participation or account activation process divided by eligible invited members.
KPI-ORG-003| Program participation rate| Eligible participants joining an organizational educational or development program divided by eligible participants invited or targeted.
KPI-ORG-004| Organizational opportunity engagement| Eligible opportunities receiving meaningful participant engagement divided by published opportunities.
KPI-ORG-005| Organizational collaboration rate| Organizations establishing at least one documented collaboration during the measurement period.
KPI-ORG-006| Organizational outcome achievement| Organizations achieving documented program, workforce, research, or collaboration outcomes divided by organizations with eligible outcome records.

Organizational metrics must distinguish between:

- Registered organizations.
- Verified organizations.
- Active organizations.
- Organizations publishing programs or opportunities.
- Organizations achieving documented outcomes.

An organization's registration does not establish its legitimacy, operational maturity, or impact.

---

7. Platform Quality and Trust Metrics

Product outcomes depend on a reliable, secure, accessible, and trustworthy platform.

7.1 Reliability and performance

ID| Metric| Definition
KPI-PLT-001| Service availability| Eligible service time divided by the documented measurement window, using approved availability rules.
KPI-PLT-002| Request success rate| Successful eligible requests divided by all eligible requests.
KPI-PLT-003| API latency| Response-time distribution for defined API operations, including percentile measurements.
KPI-PLT-004| Background processing success rate| Successfully completed eligible background jobs divided by eligible jobs processed.
KPI-PLT-005| Recovery time| Time required to restore an affected service to its approved operating condition after an incident.
KPI-PLT-006| Backup restoration success rate| Verified successful restoration exercises divided by scheduled restoration exercises.

7.2 Security, privacy, and governance

ID| Metric| Definition
KPI-TRU-001| Confirmed unauthorized access incidents| Number of confirmed unauthorized access incidents during the measurement period.
KPI-TRU-002| Privacy incident rate| Confirmed privacy incidents within the defined reporting period.
KPI-TRU-003| Data access compliance| Audited access events meeting applicable authorization requirements divided by audited access events.
KPI-TRU-004| Audit completeness| Eligible auditable operations with the required audit records divided by eligible auditable operations.
KPI-TRU-005| Moderation resolution rate| Eligible moderation reports receiving a documented resolution divided by eligible reports.
KPI-TRU-006| Policy enforcement consistency| Audited policy enforcement decisions meeting the applicable policy criteria divided by decisions audited.

7.3 Accessibility and inclusion

ID| Metric| Definition
KPI-ACC-001| Critical accessibility defect rate| Confirmed critical accessibility defects within the defined product test scope.
KPI-ACC-002| Accessibility remediation time| Time between confirmation of an accessibility defect and its verified resolution.
KPI-ACC-003| Accessibility test coverage| Eligible critical user journeys evaluated against the approved accessibility test criteria divided by eligible journeys.
KPI-ACC-004| Participation accessibility gap| Differences in defined participation or outcome measures across responsibly collected and authorized accessibility-related research groups.

Accessibility measurement must not require unnecessary disclosure of disability or other sensitive personal information.

Research involving sensitive participant information requires appropriate consent, governance, and privacy safeguards.

---

8. Metric Definition and Calculation Standards

8.1 Required metric specification

Every production KPI must have a documented definition containing:

Attribute| Requirement
Metric ID| Stable identifier.
Name| Clear and unambiguous metric name.
Objective| Product question the metric helps answer.
Classification| Outcome, leading indicator, guardrail, or operational.
Formula| Explicit numerator, denominator, and calculation rules where applicable.
Unit| Count, percentage, duration, rate, or distribution.
Measurement window| The period over which the metric is calculated.
Population| Eligible users, organizations, events, or records.
Exclusions| Events or records excluded from calculation.
Segmentation| Relevant discipline, role, cohort, or product context.
Source| Authoritative event or domain record.
Owner| Accountable product or operational owner.
Data quality| Validation and completeness requirements.
Target| Approved target or explicitly unassigned status.
Limitations| Known interpretation risks and constraints.

8.2 Numerator and denominator integrity

Percentage-based metrics must define their numerator and denominator explicitly.

The calculation must prevent:

- Duplicate event counting.
- Ineligible records entering the denominator.
- Missing records being interpreted as failures.
- Repeated activity being interpreted as unique participation.
- Changes in eligibility rules silently altering historical comparisons.

A metric with an undefined or unstable denominator must not be presented as a reliable KPI.

8.3 Measurement windows

Measurement windows must match the behavior being evaluated.

Examples include:

- Daily monitoring for operational reliability.
- Weekly monitoring for moderation operations.
- Monthly reporting for product participation.
- Cohort-based measurement for learning and competency progression.
- Longer observation periods for professional and economic outcomes.

The reporting period must be documented and applied consistently.

8.4 Cohort analysis

Where appropriate, metrics should be segmented by:

- First-time and returning participants.
- Individual and organizational participation.
- Product pillar.
- Engineering or technology discipline.
- Learning format.
- User journey.
- Enrollment or participation cohort.
- Geographic or delivery context, where lawful and necessary.
- Approved product release.

Segmentation must not expose identifiable individuals or create unsupported conclusions from small populations.

8.5 Metric versioning

A material change to a metric's formula, eligibility criteria, source, or interpretation must produce a documented metric definition update.

Historical reports must retain enough information to identify which definition was used.

Changes must not silently rewrite historical results.

---

9. Event and Data Measurement Principles

9.1 Domain events as measurement sources

Measurement should rely on authoritative domain events and records rather than presentation-layer activity alone.

Examples of relevant events include:

- AccountActivated.
- LearningPathEnrolled.
- LearningActivityStarted.
- LearningActivityCompleted.
- LearningOutcomeEvaluated.
- AssessmentSubmitted.
- AssessmentDecisionRecorded.
- CompetencyVerified.
- PortfolioItemPublished.
- OpportunityPublished.
- OpportunityApplicationSubmitted.
- EconomicEngagementCompleted.
- CommunityContributionPublished.
- KnowledgeResourceAccepted.
- CollaborationCompleted.
- ModerationReportResolved.

These are illustrative event names, not an approved implementation contract.

The actual event vocabulary, ownership, versioning, and publication mechanisms must be defined through the domain model and relevant architecture decisions.

9.2 Event quality

Measurement events must have sufficient context to support reliable interpretation.

Where applicable, event records should include:

- Event identifier.
- Event type and version.
- Occurrence timestamp.
- Relevant domain object identifier.
- Responsible actor or authorized pseudonymous reference.
- Correlation or workflow identifier.
- Outcome or status.
- Relevant source context.
- Applicable consent and privacy constraints.

Events must not include unnecessary credentials, secrets, private assessment evidence, or sensitive personal information.

9.3 Source of truth

The authoritative domain record remains the source of truth for business outcomes.

Analytics records and derived reports must not replace authoritative assessment, competency, opportunity, financial, or audit records.

Discrepancies between analytical data and domain records must be investigated.

9.4 Data quality

Measurement pipelines must account for:

- Missing events.
- Duplicate events.
- Delayed delivery.
- Out-of-order events.
- Invalid timestamps.
- Inconsistent identifiers.
- Schema changes.
- Incorrect eligibility rules.
- Incomplete historical data.
- Unauthorized access.

Metrics must be marked unreliable when source data does not meet the required quality conditions.

9.5 Data retention and access

Measurement data must follow approved retention and access policies.

Access to analytical records must be role-appropriate and limited to legitimate purposes.

Where aggregated or pseudonymized data is sufficient, identifiable personal data should not be used.

---

10. Targets, Baselines, and Performance Reviews

10.1 Baseline establishment

No numerical target should be presented as approved without supporting evidence and an accountable decision.

Initial baselines should be established after:

1. The relevant product capability is available.
2. The measurement definition is approved.
3. Instrumentation is validated.
4. Data quality has been assessed.
5. A suitable observation period has elapsed.
6. Relevant user and organizational cohorts have been identified.

10.2 Target-setting principles

Targets must be based on:

- Observed baseline performance.
- User research.
- Product objectives.
- Operational capacity.
- Relevant industry or domain evidence.
- Accessibility and fairness considerations.
- Risk and quality guardrails.
- Available resources and delivery constraints.

Targets must not be selected solely because they appear ambitious.

10.3 Target ownership

Each approved target must identify:

- Metric owner.
- Target value or range.
- Effective date.
- Measurement window.
- Baseline reference.
- Supporting rationale.
- Review date.
- Related guardrail metrics.

Targets must be reviewed when product behavior, release scope, or measurement conditions change materially.

10.4 Performance review cadence

The proposed review cadence is:

Review| Frequency| Purpose
Operational review| Continuous or daily| Detect service failures, security issues, and operational degradation.
Product health review| Weekly| Identify emerging participation, quality, and experience issues.
KPI review| Monthly| Evaluate product outcomes and progress against approved targets.
Strategic review| Quarterly| Reassess product direction, pillar balance, and long-term outcomes.
Metric governance review| When definitions change and at scheduled intervals| Validate metric quality, ownership, and continued relevance.

These are proposed governance intervals. Final ownership and operating procedures require approval.

---

11. Initial-Release Measurement

11.1 Initial-release objective

The initial release should establish the ability to measure meaningful progress across the approved product scope.

Measurement must be proportionate to the capabilities actually delivered.

The initial release must not be treated as though advanced marketplace transactions, external credential verification, sophisticated recommendation systems, or full commercial workflows already exist.

11.2 Initial-release measurement priorities

The following areas are proposed for initial measurement, subject to final scope approval.

Area| Initial measurement focus
Identity| Account activation and successful account workflows.
Organizations| Organization setup and member participation where included in approved scope.
Taxonomy and competencies| Availability and use of defined discipline and competency structures.
Education| Learning discovery, enrollment, and participation.
Practical learning| Activity completion and production of assessable work.
Assessment| Evidence submission, evaluation completion, and decision traceability.
Professional development| Profile activation and portfolio publication.
Community| Meaningful participation, knowledge exchange, and moderation.
Economic opportunities| Opportunity publication, discovery, and eligible engagement.
Platform quality| Availability, performance, security, privacy, and accessibility.

11.3 Deferred measurement

The following measures require capabilities or evidence that may not exist in the initial release:

- Verified employment outcomes.
- Completed commercial contracts.
- Payment and payout success.
- Escrow and dispute outcomes.
- Long-term career progression.
- Sustained income improvement.
- Long-term research impact.
- External professional accreditation.
- Cross-organization economic impact.

These metrics must remain deferred until the corresponding workflows, evidence requirements, and governance arrangements are approved.

11.4 Initial-release acceptance

Before release approval, the product must demonstrate that:

1. Critical user journeys have defined measurement events.
2. Outcome events are distinguishable from ordinary activity.
3. KPI calculations have documented definitions.
4. Measurement data respects privacy and authorization requirements.
5. Required operational metrics are available.
6. Data quality has been validated.
7. Reporting does not expose unauthorized personal information.
8. Known measurement limitations are documented.

A KPI does not need an approved numerical target to be instrumented, but it must have a valid definition and source.

---

12. Measurement Governance

12.1 Ownership

The EngHub Product Team owns the product measurement framework.

Metric ownership should be assigned to the relevant domain or operational owner.

Responsibility| Proposed owner
Product measurement strategy| EngHub Product Team
Product KPI definitions| Relevant product/domain owner
Domain event integrity| Owning engineering domain
Data quality| Designated data or engineering owner
Security and privacy controls| Authorized security and privacy governance roles
Operational metrics| Infrastructure and operations owner
Target approval| Authorized product decision authority
Metric review and retirement| Metric owner with Product Team oversight

These are proposed responsibilities, not confirmed appointments.

12.2 Metric approval

A metric may be promoted from proposal to approved status when:

- Its objective is clear.
- Its formula is unambiguous.
- Its data source is authoritative.
- Its population and exclusions are defined.
- Its privacy implications have been reviewed.
- Its interpretation limitations are documented.
- An accountable owner is assigned.
- Its relationship to product outcomes is established.

12.3 Metric retirement

A metric may be retired when:

- The underlying capability is removed.
- It no longer supports a meaningful product decision.
- Its source data is unreliable.
- It duplicates another metric without providing additional value.
- Its collection creates disproportionate privacy or operational risk.
- A better-defined replacement is approved.

Retired metric identifiers must not be reused.

12.4 Anti-gaming safeguards

Metric owners must consider how a metric could be manipulated or optimized at the expense of user outcomes.

Examples include:

- Increasing course completion by weakening completion criteria.
- Increasing verification rates by reducing assessment difficulty.
- Increasing opportunity engagement through misleading descriptions.
- Increasing community activity through low-quality posts.
- Reducing moderation response time by closing reports without adequate review.
- Increasing profile completion by collecting unnecessary personal information.

Where gaming risks exist, the metric must be paired with quality and trust guardrails.

---

13. Open Questions

The following questions require product, technical, or governance decisions.

ID| Question| Area
OQ-MET-001| Should MPAMO remain the primary north-star measure after initial product validation?| Product strategy
OQ-MET-002| Which outcomes qualify as meaningful progress for each product pillar?| Product measurement
OQ-MET-003| What evidence is sufficient to classify a learning outcome as achieved?| Education
OQ-MET-004| Which assessment outcomes should contribute to competency verification metrics?| Competency
OQ-MET-005| How should professional progression be measured when outcomes occur outside EngHub?| Professional development
OQ-MET-006| What constitutes a successful economic engagement for each opportunity category?| Economic participation
OQ-MET-007| Which criteria determine whether a knowledge contribution is useful?| Community
OQ-MET-008| Which organizational outcomes can be measured without collecting excessive personal information?| Organizations
OQ-MET-009| What minimum event and metric governance is required for the initial release?| Engineering
OQ-MET-010| Which roles will own data quality, analytics, and metric approval?| Governance
OQ-MET-011| What reporting and data access restrictions apply to organizational analytics?| Privacy
OQ-MET-012| Which geographic and demographic comparisons are lawful, necessary, and sufficiently supported?| Inclusion and privacy
OQ-MET-013| What observation periods are appropriate for long-term learning and professional outcomes?| Measurement
OQ-MET-014| Which analytics and reporting technologies should be evaluated after measurement requirements are established?| Technology

Open questions must be resolved through documented product, architecture, privacy, or governance decisions. They must not be settled through undocumented implementation assumptions.

---

14. Document Governance

14.1 Ownership and approval

Attribute| Value
Document owner| EngHub Product Team
Document status| Draft for review
Document version| 1.0.0
Approval authority| Project owner
Last updated| 2026-12-27
Approval date| Pending

14.2 Change control

Changes to this document must:

1. Preserve stable metric identifiers unless a documented restructuring is required.
2. Explain changes to formulas, eligibility, sources, or interpretation.
3. Review the effect on product requirements and user journeys.
4. Preserve consistency with the Product Vision and Product Scope.
5. Consider privacy, security, accessibility, and fairness.
6. Identify affected dashboards, reports, and historical comparisons.
7. Record metric owners and approval decisions.
8. Avoid introducing targets without a documented rationale.

14.3 Approval criteria

This document is ready for approval when:

- The measurement framework reflects all five product pillars.
- Outcome metrics are distinguished from activity metrics.
- The north-star approach has been reviewed.
- Metric definitions are sufficiently precise.
- Initial-release measurement is consistent with Product Scope.
- Data quality and privacy principles are established.
- Metric ownership and governance responsibilities are clear.
- Open questions are documented.
- The document is consistent with Product Vision, Product Requirements, User Personas, and User Journeys.

Approval of this document does not approve a specific analytics platform, data warehouse, numerical target, or product capability.

---

15. References

- "Product Vision" (product-vision.md)
- "Product Requirements" (product-requirements.md)
- "Product Scope" (scope.md)
- "User Personas" (user-personas.md)
- "User Journeys" (user-journeys.md)
- "Economic Participation" (economic-participation.md)
- "System Architecture" (../architecture/system-architecture.md)
- "Domain Model" (../architecture/domain-model.md)
- "Engineering Standards" (../engineering/engineering-standards.md)
- "Architecture Validation and Foundational Tests" (../engineering/architecture-validation-and-foundational-tests.md)

---

End of document.
