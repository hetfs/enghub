M00 — Repository Initialization

Milestone: M00
Document status: Draft for review
Milestone status: Verification Required
Version: 1.0.0
Last updated: 2026-12-27
Repository: "hetfs/enghub"

---

1. Purpose

Milestone M00 establishes the initial EngHub repository and its project identity.

It provides the foundation for subsequent product definition, architectural design, engineering planning, and implementation milestones.

The milestone ensures that the project begins with:

- A clearly identified repository and project.
- An established project overview.
- Initial licensing and contribution governance.
- An organized documentation foundation.
- Traceable project decisions.
- A controlled development process.

M00 establishes repository readiness. It does not authorize application development.

2. Objectives

The objectives are to:

1. Establish EngHub as an identifiable software project under HETFS LTD.
2. Establish the primary repository and default development branch.
3. Provide an accurate project overview and contribution entry point.
4. Establish the initial software licensing policy.
5. Define contributor responsibilities and contribution requirements.
6. Establish the initial documentation organization.
7. Introduce project-level governance and decision traceability.
8. Prepare the repository for product requirements development.

3. Prerequisites

M00 has no application-level prerequisites.

The following information provides its initial context:

Item| Value
Project name| EngHub
Repository| "hetfs/enghub"
Repository model| Monorepo
Project owner| HETFS LTD
Default branch| "main"
Software license direction| Apache-2.0 for eligible project software
Contribution model| Developer Certificate of Origin 1.1
CLA| Not required under the current licensing decision

The licensing and contribution decisions must be verified against their authoritative repository files.

4. Scope

4.1 In Scope

M00 covers the initial repository foundation.

Repository identity

- Establish the repository name and project identity.
- Establish the primary branch.
- Provide an identifiable project overview.
- Establish the repository ownership context.

Project documentation

- Create the root "README.md".
- Establish the initial documentation entry point.
- Introduce the documentation organization.
- Document the project purpose and development direction.

Licensing

- Establish the project's default software licensing direction.
- Introduce the root license file.
- Establish the initial licensing decision record.
- Define the contribution ownership and licensing approach.

Contribution governance

- Establish "CONTRIBUTING.md".
- Document contributor responsibilities.
- Define the initial pull request expectations.
- Establish the DCO sign-off requirement.
- Define third-party material and attribution expectations.

Initial project governance

- Establish the initial documentation governance principles.
- Introduce Architecture Decision Records.
- Establish the initial milestone-based development approach.

4.2 Out of Scope

The following responsibilities belong to subsequent milestones.

Item| Responsible milestone
Product vision and detailed requirements| M01
User personas and user journeys| M01
Initial release scope| M01
Success metrics| M01
Economic participation requirements| M01
System architecture| M02
Domain boundaries and domain model| M02
Technology selection| M03
Engineering standards| M03
Repository structure and tooling| M04
Automated documentation validation| M04
CI/CD implementation| M04
Architecture fitness tests| M05
Application scaffolding| M06
Backend and frontend implementation| M06
Product capabilities| M07+

M00 must not become a substitute for the detailed responsibilities of these milestones.

5. Repository Baseline

The following baseline reflects the repository files inspected during roadmap preparation.

Resource| Observed state| Verification
"README.md"| Present| Initial inspection completed
"CONTRIBUTING.md"| Present| Initial inspection completed
"docs/README.md"| Present| Initial inspection completed
"docs/product/"| Present| Requires full inventory
"docs/architecture/"| Present| Requires full inventory
"docs/engineering/"| Present| Requires full inventory
"docs/decisions/"| Present| Requires full inventory
"LICENSE"| Referenced by contribution documentation| Verify actual file
Licensing ADR| Referenced in project documentation| Verify approval and consistency
".editorconfig"| Not found during inspection| Verify repository baseline

This inventory is preliminary. It does not establish that all files satisfy their acceptance criteria.

The repository must be inspected before final M00 completion is declared.

6. Expected Deliverables

ID| Deliverable| Expected outcome
M00-D01| Repository identity| Established repository and project identity
M00-D02| Project README| Accurate project overview and contributor entry point
M00-D03| License| Valid root software license file
M00-D04| Contribution guidelines| Documented contribution and review requirements
M00-D05| Documentation index| Central documentation navigation
M00-D06| Licensing decision| Recorded licensing and contribution model
M00-D07| Initial governance| Documented project and decision governance
M00-D08| Development roadmap| Established milestone-based development sequence

A deliverable is complete only when its contents and repository state have been verified.

7. Acceptance Criteria

M00 must satisfy the following criteria.

7.1 Repository Identity

- [ ] Repository exists under the intended organization or owner.
- [ ] Repository name is "EngHub".
- [ ] The default branch is established as "main".
- [ ] Project ownership and identity are clear.
- [ ] Repository visibility and access permissions are appropriate.

7.2 Project Overview

- [ ] Root "README.md" exists.
- [ ] README accurately describes EngHub.
- [ ] Project status is explicit.
- [ ] Product direction is distinguishable from approved implementation.
- [ ] Development milestones are documented.
- [ ] Contributor documentation is discoverable.

7.3 Licensing and Contribution

- [ ] Root "LICENSE" exists.
- [ ] License contents match the approved licensing decision.
- [ ] Licensing ADR exists and records the decision accurately.
- [ ] DCO 1.1 contribution requirements are documented.
- [ ] CLA requirements are consistent with the licensing decision.
- [ ] Third-party licensing and attribution requirements are documented.
- [ ] Contribution guidelines do not contradict the licensing policy.

7.4 Documentation Foundation

- [ ] "docs/README.md" exists.
- [ ] Documentation categories are clearly identified.
- [ ] Existing documentation links resolve.
- [ ] Document authority and status conventions are established.
- [ ] Roadmap navigation is documented.
- [ ] Planned directories are not misrepresented as implemented.

7.5 Governance

- [ ] Contribution expectations are documented.
- [ ] Pull request review expectations are documented.
- [ ] Architecture decisions have a defined recording mechanism.
- [ ] Milestone scope and approval requirements are documented.
- [ ] Project documentation has identifiable ownership.

7.6 Repository Integrity

- [ ] No application implementation has been introduced outside an authorized milestone.
- [ ] No unexplained generated or unrelated files are included.
- [ ] No secrets or private credentials are committed.
- [ ] Repository documentation accurately represents the current repository state.

8. Verification Strategy

M00 completion requires a repository-level review.

8.1 Structural verification

Inspect the repository's actual directory and file structure.

Verify that required files exist at their expected paths.

8.2 Documentation verification

Review:

- Root README.
- Contribution guidelines.
- Documentation index.
- Licensing policy.
- Licensing ADR.
- Initial roadmap documentation.

Check internal links, consistency, and document authority.

8.3 Licensing verification

Confirm:

- The actual license text.
- The licensing decision recorded in the ADR.
- The relationship between the project license and contributor obligations.
- Third-party material handling.

8.4 Governance verification

Confirm that contribution, review, documentation, and decision processes are consistent.

8.5 Evidence recording

Record the following for each acceptance criterion:

Field| Description
Criterion| Acceptance criterion identifier
Result| Pass, Fail, or Not Verified
Evidence| File, repository path, or review result
Finding| Identified issue or observation
Resolution| Required corrective action
Reviewer| Responsible reviewer

A criterion marked Not Verified must not be treated as passed.

9. Risks and Dependencies

Risk| Impact| Mitigation
Inconsistent licensing information| Legal and distribution uncertainty| Verify the license against the accepted ADR
Inaccurate project documentation| Incorrect expectations| Review README and documentation together
Missing governance requirements| Uncontrolled contributions| Establish contribution and review expectations
Premature implementation| Scope expansion| Enforce milestone boundaries
Broken documentation references| Poor contributor experience| Validate internal links
Unverified repository state| Incorrect completion claims| Require direct repository inspection

10. Exit Conditions

M00 can be declared Completed only when:

1. All mandatory deliverables exist.
2. All mandatory acceptance criteria pass.
3. Licensing and contribution governance are consistent.
4. Repository documentation accurately reflects the project.
5. Outstanding critical findings are resolved.
6. Verification evidence is recorded.
7. The milestone receives the required review and approval.

Completion must be recorded in the roadmap register.

M00 completion does not automatically approve M01 requirements or authorize application implementation.

11. Milestone Status

Current assessment: Verification Required

The repository already contains several foundational resources, including its project README, contribution guidelines, documentation index, and licensing decision references.

However, the complete M00 acceptance checklist has not yet been verified against the repository.

No completion claim is made at this stage.

12. Review History

Date| Activity| Outcome
2026-12-27| Initial milestone specification prepared| Draft for review

---

13. Related Documentation

- "Project README" (../../README.md)
- "Documentation Index" (../README.md)
- "Product Vision" (../product/product-vision.md)
- "Software Licensing and Dependency Policy" (../architecture/software-licensing-and-dependency-policy.md)
- "Licensing ADR" (../decisions/ADR-LIC-001-software-licensing.md)
- "Contribution Guidelines" (../../CONTRIBUTING.md)
- "Development Roadmap" (README.md)

---

Milestone principle: Establish the repository correctly, document its governance, and verify its foundation before progressing to product definition and architectural implementation.
