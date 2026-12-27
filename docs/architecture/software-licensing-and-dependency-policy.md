Software Licensing and Dependency Policy

Attribute| Value
Status| Draft for review
Approval| Pending
Authority| HETFS LTD
Governing decision| "ADR-LIC-001: Software Licensing" (../decisions/ADR-LIC-001-software-licensing.md)

1. Purpose

This policy defines how EngHub selects, reviews, records, and distributes software licenses and third-party dependencies.

It applies to:

- Application and infrastructure dependencies.
- Development, build, test, and deployment tools.
- Third-party source code and reusable components.
- Generated, vendored, and modified third-party code.
- Software distributed with or as part of EngHub.

The policy implements ADR-LIC-001. It does not replace the license terms of individual dependencies or applicable legal requirements.

2. Licensing Principles

EngHub follows these principles:

1. Default to Apache-2.0. Original project contributions use Apache-2.0 unless an approved decision establishes otherwise.
2. Review before adoption. Every third-party dependency requires a license and distribution-context review before approval.
3. Preserve attribution. Copyright notices, license texts, and other required notices must be retained.
4. Evaluate transitive dependencies. Review must cover the dependency tree, not only direct dependencies.
5. Record decisions. Dependency approvals and exceptions must be traceable.
6. Prefer compatible licenses. Dependencies must not introduce obligations that conflict with the project's licensing or distribution model.
7. Do not infer permission. Missing, ambiguous, or conflicting licensing information blocks adoption until resolved.

3. License Classification

The following classifications define the default review requirements. Classification does not constitute automatic approval of a particular dependency.

License category| Examples| Default treatment
Permissive| Apache-2.0, MIT, BSD, ISC, Zlib| Allowed after dependency review
File-level copyleft| MPL-2.0, EPL| Compatibility and distribution review required
Weak or strong copyleft| LGPL, GPL| Legal review and explicit approval required
Network copyleft| AGPL| Explicit legal and distribution approval required
Source-available or non-open-source| SSPL, BSL| Explicit approval required; compatibility must be established
Proprietary or commercial| Vendor-specific terms| Explicit approval required
Unknown or conflicting| Missing, ambiguous, or inconsistent license evidence| Blocked until resolved

A license's classification must be verified against the exact dependency version and its applicable license text.

4. Dependency Review

4.1 Required Review Information

Every dependency review must record:

- Dependency name and exact version.
- Direct or transitive dependency status.
- Package source and distribution channel.
- License identifier and supporting license evidence.
- Whether the dependency has been modified or redistributed.
- Intended use within EngHub.
- Applicable attribution, notice, source-disclosure, and redistribution obligations.
- Review outcome, reviewer, and review date.

A dependency without sufficient licensing evidence must not be approved.

4.2 Permissive Dependencies

Permissive dependencies may be approved after confirming:

- The declared license matches the exact version being adopted.
- Required copyright and license notices are available.
- Distribution and modification conditions are understood.
- No conflicting terms or additional restrictions apply.

Apache-2.0, MIT, BSD, ISC, and Zlib are examples of permissive licenses. Their presence does not remove the requirement for review.

4.3 Copyleft Dependencies

Dependencies under MPL, EPL, LGPL, or GPL-family licenses require a compatibility review.

The review must establish:

- How the dependency is linked, integrated, or executed.
- Whether it is modified or redistributed.
- Which components are covered by the license obligations.
- Whether source-code disclosure or other distribution obligations apply.
- Whether the intended deployment and distribution model remains compatible.

GPL-family dependencies require legal review and explicit approval before adoption. AGPL dependencies also require an explicit assessment of network-service obligations.

4.4 Restricted and Proprietary Dependencies

Dependencies under SSPL, BSL, proprietary, commercial, or other source-available terms require explicit approval.

The review must establish whether the license permits the intended development, deployment, hosting, modification, and distribution activities.

A dependency must not be treated as open source solely because its source code is publicly available.

4.5 Unknown or Conflicting Licenses

Dependencies must be blocked when:

- No reliable license information is available.
- Package metadata conflicts with the published license.
- License terms are ambiguous.
- The dependency contains code with unclear provenance.
- Required notices or source materials cannot be established.

The dependency may be reconsidered when sufficient evidence resolves the issue.

5. Governance and Approval

5.1 Authorized Maintainer

An authorized maintainer is responsible for reviewing dependency changes and enforcing this policy during project maintenance.

The authorized maintainer must be formally appointed by HETFS LTD. The appointment must identify the person, scope of authority, and effective date in an authoritative governance record.

5.2 Licensing Reviewer

The licensing reviewer evaluates dependency metadata, license evidence, compatibility, attribution, and distribution obligations.

The reviewer records the outcome and identifies cases that require legal review.

5.3 Legal Reviewer

A qualified legal reviewer evaluates dependencies requiring legal interpretation, including GPL-family, AGPL, proprietary, and other restricted licensing terms.

A technical reviewer must not substitute their own interpretation for required legal review.

5.4 Approval Authority

HETFS LTD retains final authority over licensing exceptions and restricted dependency adoption.

Approval must be documented before the dependency is introduced into the project.

The appointment of an authorized maintainer does not, by itself, grant authority to waive legal review or approve restricted licenses.

6. Exceptions

Exceptions require documented approval before adoption.

Each exception must record:

- Dependency name and exact version.
- License and supporting evidence.
- Reason for the exception.
- Intended use and scope.
- Distribution and compliance obligations.
- Required safeguards or restrictions.
- Approver and approval date.
- Review or expiration date.

An exception applies only to its recorded scope. It must not be interpreted as general approval of the same license or other versions of the dependency.

7. Copyright and Source-File Notices

Original source files must include the applicable copyright and license notices required by project policy.

For source files where a license identifier is appropriate, use the SPDX identifier:

# SPDX-License-Identifier: Apache-2.0

// SPDX-License-Identifier: Apache-2.0

Third-party files must retain their original notices and license conditions. Do not replace third-party licensing information with the project's default license.

8. Contributions and Distribution

Contributions and releases must comply with ADR-LIC-001 and the project's contribution requirements.

- Contributors retain copyright in their contributions.
- Contributions are made under the project's accepted licensing terms.
- A Developer Certificate of Origin sign-off is required as defined by the contribution policy.
- A DCO sign-off does not replace a license review or transfer copyright.
- No Contributor License Agreement is required under the current licensing decision.
- Distribution must include applicable license texts, copyright notices, and third-party attribution.

The release process must not proceed while unresolved licensing obligations remain.

9. Verification and Compliance

Licensing compliance must be reviewed during dependency changes and before releases.

The project currently relies on manual review. Automated dependency analysis, REUSE validation, and Software Bill of Materials generation are not considered implemented until their tools, configuration, validation, and ownership have been established.

Any proposed automation must have:

- A defined review scope.
- A documented configuration.
- Validation against known dependency and license cases.
- A process for handling false positives and false negatives.
- A maintenance owner.
- Documented limitations.

Automation supports review but does not replace approval or legal interpretation.

10. Unresolved Governance Appointments

The following appointments must be resolved before this policy can receive final approval.

Appointment| Required responsibility| Status
Authorized maintainer| Dependency review and policy enforcement| Unassigned
Licensing reviewer| License evidence and compatibility review| Unassigned
Legal reviewer| Legal interpretation of restricted and copyleft licenses| Unassigned
Final approval authority| Licensing exceptions and restricted dependency adoption| HETFS LTD

These are governance appointments, not technology decisions. No individual or role is assumed to hold authority until formally appointed.

11. References

- "ADR-LIC-001: Software Licensing" (../decisions/ADR-LIC-001-software-licensing.md)
- "Contributing" (../../CONTRIBUTING.md)
- "Engineering Standards" (../engineering/engineering-standards.md)
- "Technology Stack" (../engineering/technology-stack.md)
