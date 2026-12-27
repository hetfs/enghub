Contributing to EngHub

EngHub is developed by HETFS LTD. Project software is licensed under "Apache-2.0" (LICENSE) unless an applicable file or component states otherwise.

Before contributing, read the "Software Licensing and Dependency Policy" (docs/architecture/software-licensing-and-dependency-policy.md) and the relevant project documentation.

1. Contributor Responsibilities

By submitting a contribution, you confirm that:

- You have the legal right to submit the contribution under the applicable project license.
- You have identified third-party material and verified that its use and distribution are permitted.
- You comply with the "Developer Certificate of Origin 1.1" (https://developercertificate.org/) (DCO).
- Your contribution does not knowingly violate confidentiality, intellectual property, employment, or other contractual obligations.

You retain copyright in your original contributions unless a separate written agreement states otherwise.

A Contributor License Agreement (CLA) is not required under the current project licensing decision.

Sponsored work: Obtain authorization before submitting work owned, controlled, or restricted by an employer or another organization. A DCO sign-off does not override employment, confidentiality, intellectual property, or other contractual obligations.

2. Sign Your Commits

Every non-merge commit submitted in a pull request must contain a "Signed-off-by" trailer matching the author's or committer's identity.

Configure your Git identity:

git config user.name "Your Name"
git config user.email "you@example.com"

Sign off when creating a commit:

git commit -s -m "feat: add learning resource management"

To sign off existing unpublished commits:

# Sign off the latest commit.
git commit --amend -s

# Sign off commits since main.
git rebase --signoff main

Do not sign off on behalf of another person.

A DCO sign-off is a certification of contribution rights and obligations. It is not a cryptographic signature and does not transfer copyright.

Sign-offs are currently checked manually during review.

3. Third-Party Material and Dependencies

Verify the origin and permitted use of third-party code, documentation, assets, and dependencies before introducing them into the repository.

Record the relevant information:

- Name and exact version.
- Source or package registry.
- Copyright holder, where known.
- License identifier and supporting evidence.
- Whether the material has been modified or redistributed.
- Intended use within EngHub.
- Attribution, notice, redistribution, and other applicable obligations.

Third-party material retains its original license and notices. Do not replace its licensing information with the project's default license.

Dependency changes must follow the "Dependency Review" (docs/architecture/software-licensing-and-dependency-policy.md#4-dependency-review) requirements.

Dependencies with missing, ambiguous, or conflicting licensing information must not be introduced until the issue is resolved through the applicable review process.

4. Source-File Notices

New original source files must include applicable copyright and license notices in accordance with the project's licensing policy.

Use the appropriate SPDX identifier where supported:

# SPDX-License-Identifier: Apache-2.0

// SPDX-License-Identifier: Apache-2.0

Do not replace or remove third-party copyright notices or license conditions.

See "Copyright and Source-File Notices" (docs/architecture/software-licensing-and-dependency-policy.md#7-copyright-and-source-file-notices) for the applicable requirements.

5. Development and Engineering Expectations

Contributions must follow the project's approved architecture, engineering standards, and milestone scope.

Before implementing a change:

- Identify the relevant product requirement or engineering task.
- Review the applicable architecture and domain ownership boundaries.
- Confirm that the proposed work belongs to the current implementation milestone.
- Check whether the required technology and design decisions have been approved.
- Avoid introducing dependencies, tools, or infrastructure without the required review.

Follow the "Engineering Standards" (docs/engineering/engineering-standards.md) for implementation practices, testing, security, code review, and documentation.

Follow the "Repository Structure and Development Tooling" (docs/engineering/repository-structure-and-tooling.md) specification for repository organization and development tooling requirements.

6. Submit a Pull Request

Submit contributions through GitHub pull requests.

Before opening a pull request, review this checklist:

- [ ] The change addresses an approved requirement or documented issue.
- [ ] The change stays within the authorized milestone scope.
- [ ] Relevant tests have been added or updated.
- [ ] Applicable tests have been executed.
- [ ] Every non-merge commit contains the required DCO sign-off.
- [ ] New original source files contain applicable notices.
- [ ] Third-party material and dependency changes have been reviewed.
- [ ] Relevant documentation has been updated.
- [ ] Secrets, private information, and unrelated generated files have been excluded.
- [ ] The pull request description explains the changes, rationale, and impact.

6.1 Pull request description

A pull request should explain:

- Purpose: What requirement or problem does the change address?
- Changes: What has been modified?
- Architecture impact: Does the change affect module boundaries, contracts, data ownership, or integration behavior?
- Validation: Which tests and checks were executed?
- Risks: Are there compatibility, security, licensing, or operational concerns?
- Documentation: Which documentation was added or updated?

6.2 Review expectations

Maintainer review considers:

- Correctness.
- Maintainability.
- Security and privacy.
- Licensing and attribution.
- Architecture and domain ownership.
- Test coverage.
- Documentation quality.
- Milestone and scope compliance.

Automated checks support review but do not replace it.

Required CI checks must be enforced when the CI platform and applicable workflows have been approved and implemented. Contributors must not assume that a check exists merely because it is described in project documentation.

7. Licensing Questions and Exceptions

If ownership, licensing, attribution, compatibility, or distribution obligations are unclear, do not introduce or merge the affected material until the required review is complete.

Exceptions require documented approval before adoption.

An exception record must identify:

- The affected material or dependency and exact version.
- License and supporting evidence.
- Justification and intended use.
- Scope and conditions.
- Distribution and compliance obligations.
- Required safeguards or restrictions.
- Approver and approval date.
- Review or expiration date.

An exception applies only to its documented scope. It does not establish general approval for the same license or other versions of a dependency.

The licensing policy requires formal appointment of the relevant authorized maintainer and licensing reviewers. Until those appointments are recorded, contributors must not assume that an individual has authority to approve an exception or waive a required legal review.

See "Exceptions" (docs/architecture/software-licensing-and-dependency-policy.md#6-exceptions) and "Governance and Approval" (docs/architecture/software-licensing-and-dependency-policy.md#5-governance-and-approval).

8. Questions and Project Resources

For questions about contribution scope, architecture, or engineering requirements, consult the relevant project documentation and raise the issue through the repository's established discussion or issue process.

Useful resources:

- "EngHub Repository" (https://github.com/hetfs/enghub)
- "Project README" (README.md)
- "Documentation Index" (docs/README.md)
- "System Architecture" (docs/architecture/system-architecture.md)
- "Domain Model" (docs/architecture/domain-model.md)
- "Technology Stack" (docs/engineering/technology-stack.md)
- "Engineering Standards" (docs/engineering/engineering-standards.md)
- "Repository Structure and Development Tooling" (docs/engineering/repository-structure-and-tooling.md)
- "Software Licensing and Dependency Policy" (docs/architecture/software-licensing-and-dependency-policy.md)
- "Apache License 2.0" (https://www.apache.org/licenses/LICENSE-2.0)
- "Developer Certificate of Origin 1.1" (https://developercertificate.org/)
- "SPDX License List" (https://spdx.org/licenses/)
