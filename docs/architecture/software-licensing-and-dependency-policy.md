Software Licensing and Dependency Policy

Attribute| Value
Status| Draft for review
Approval| Pending
Authority| HETFS LTD
Governing ADR| "ADR-LIC-001: EngHub Software Licensing" (../decisions/ADR-LIC-001-software-licensing.md)

1. Purpose

This policy defines how EngHub evaluates, approves, uses, and distributes third-party software and dependencies.

It implements ADR-LIC-001 and applies to software maintained or distributed as part of EngHub.

The policy does not approve a particular technology, dependency, vendor, or implementation.

2. Licensing Principles

- Every dependency must have identifiable licensing terms.
- Review exact versions, not product names alone.
- Review direct and transitive dependencies.
- Preserve third-party ownership, notices, and license obligations.
- Evaluate compatibility with EngHub's distribution and deployment model.
- Do not introduce dependencies with unresolved licensing risks.
- Record exceptions before adopting restricted dependencies.

EngHub's default license for eligible original software remains Apache-2.0.

Third-party software retains its original license.

3. License Classification

Classification| Examples| Default treatment
Permissive| Apache-2.0, MIT, BSD-2-Clause, BSD-3-Clause, ISC, Zlib| Permitted after review
Weak or file-level copyleft| MPL-2.0, EPL-2.0, LGPL| Compatibility review required
Strong copyleft| GPL| Explicit legal and distribution review
Network copyleft| AGPL| Explicit approval required
Restricted or source-available| SSPL, BSL| Explicit approval required
Proprietary or commercial| Vendor-specific terms| Contractual and legal review required
Unknown or unlicensed| NOASSERTION, NONE, missing or conflicting terms| Blocked pending investigation

These classifications are review defaults, not substitutes for examining the applicable license.

Reviewers must consider:

- Exact license version and applicable exceptions.
- Copyright and patent provisions.
- Modification and redistribution obligations.
- Linking, embedding, and integration methods.
- Network-use obligations.
- Source disclosure and notice requirements.
- Deployment and commercial use.
- Applicable legal and contractual restrictions.

4. Dependency Review

Review every dependency before adding, upgrading, replacing, or redistributing it.

A review record must include:

- Package and exact version.
- Direct or transitive dependency status.
- Package source or registry.
- Declared and verified license.
- Evidence supporting the license determination.
- Modification and integration details.
- Intended use and distribution model.
- Required notices and obligations.
- Reviewer and review outcome.
- Any conditions or approved exceptions.

Resolve conflicts between package metadata, source files, and published license documents before approval.

4.1 Permissive Dependencies

Verify that:

- The declared license matches the distributed package.
- Required copyright and license notices are preserved.
- No incompatible additional terms apply.
- The intended use and distribution are permitted.

4.2 Copyleft Dependencies

MPL, EPL, LGPL, and GPL dependencies require an assessment of their applicable obligations.

The assessment must address:

- License version and exceptions.
- Modified files and derivative works.
- Linking, embedding, and distribution boundaries.
- Source availability and notice requirements.
- Compatibility with the intended deployment model.

GPL dependencies require legal review before approval.

AGPL dependencies require explicit approval and legal review.

4.3 Restricted and Proprietary Dependencies

SSPL, BSL, and proprietary dependencies are not approved by default.

Adoption requires:

1. A documented technical justification.
2. An assessment of licensing and distribution obligations.
3. Legal review where required.
4. Explicit approval by the designated HETFS LTD authority.

4.4 Unknown or Conflicting Licensing

Dependencies with missing, unknown, or conflicting licensing information must not be introduced until their licensing status is established.

A scanner's classification alone is not sufficient evidence.

5. Governance and Approval

Licensing decisions require distinct technical, governance, and legal responsibilities.

5.1 Authorized Maintainer

An authorized maintainer is an individual explicitly appointed by HETFS LTD to maintain EngHub.

Appointment must be recorded in an authoritative project governance record.

Maintainers may:

- Review dependency changes.
- Verify licensing evidence.
- Enforce this policy.
- Request additional technical or legal review.
- Approve routine changes within their documented authority.

Maintainer status does not independently authorize legal exceptions or contractual commitments.

5.2 Licensing Reviewer

The licensing reviewer examines dependency evidence and determines whether the proposed use satisfies this policy.

The review must be documented with the dependency change or release record.

5.3 Legal Reviewer

Legal review must be performed by qualified legal counsel authorized by HETFS LTD.

Legal review is required for GPL dependencies and for other dependencies where licensing interpretation, redistribution obligations, or contractual restrictions require legal judgment.

A technical reviewer must not substitute personal interpretation for required legal review.

5.4 Final Approval Authority

HETFS LTD must designate the individual or role authorized to approve licensing exceptions and restricted dependencies.

The approval authority must be identifiable in the relevant decision or exception record.

An unresolved appointment prevents the corresponding approval from being granted.

6. Exceptions

An exception is a narrowly scoped authorization to deviate from this policy.

Every exception must document:

- Affected dependency, version, or material.
- Applicable license and relevant terms.
- Technical justification.
- Intended use and distribution model.
- Legal assessment, where required.
- Risks and obligations.
- Conditions and compensating controls.
- Named reviewer and approving authority.
- Approval date and review or expiry date.

Exceptions apply only to their documented scope.

An exception does not automatically approve other versions, dependencies, components, or distribution models.

Exceptions cannot override applicable law or contractual obligations.

7. Copyright and Source-File Notices

Eligible original EngHub source files must identify their copyright ownership and license.

For example:

Python and shell

# SPDX-FileCopyrightText: 2026 HETFS LTD
# SPDX-License-Identifier: Apache-2.0

TypeScript and JavaScript

// SPDX-FileCopyrightText: 2026 HETFS LTD
// SPDX-License-Identifier: Apache-2.0

Preserve third-party copyright and licensing notices.

Do not apply HETFS LTD ownership or Apache-2.0 notices to third-party, copied, vendored, or separately licensed material without the necessary rights.

8. Contribution and Distribution

Contributions follow the "EngHub contribution guidelines" (../../CONTRIBUTING.md).

The project uses Developer Certificate of Origin 1.1 sign-off. A DCO sign-off does not replace licensing review or transfer copyright ownership.

Distributions must preserve applicable third-party:

- License texts.
- Copyright notices.
- Attribution requirements.
- Required source availability.
- Other redistribution obligations.

The root LICENSE file contains the complete Apache-2.0 license.

Add a NOTICE file when required by Apache-2.0 or to preserve applicable attribution.

9. Verification and Compliance

Dependency review is required before adoption and during release review.

Verification tooling must be evaluated before adoption. Its configuration must define:

- Supported package ecosystems.
- Direct and transitive dependency coverage.
- License identification and evidence.
- Exception handling.
- Unresolved and conflicting license treatment.
- False-positive and false-negative review.
- Maintenance ownership.

An automated scan does not constitute legal approval or prove licensing compliance.

The project may evaluate tools such as the "OSS Review Toolkit" (https://oss-review-toolkit.org/), subject to validation against actual project dependencies.

10. Unresolved Governance Appointments

The following appointments remain pending:

Responsibility| Required appointment
Authorized maintainer| Named HETFS LTD appointee
Licensing reviewer| Named responsible reviewer
Legal reviewer| Qualified legal counsel
Final exception authority| Named HETFS LTD approval authority

Until these appointments are recorded, approvals requiring those responsibilities remain blocked.

References

- "ADR-LIC-001: EngHub Software Licensing" (../decisions/ADR-LIC-001-software-licensing.md)
- "Contributing to EngHub" (../../CONTRIBUTING.md)
- "Apache License 2.0" (https://www.apache.org/licenses/LICENSE-2.0)
- "SPDX License List" (https://spdx.org/licenses/)
- "SPDX Specifications" (https://spdx.github.io/spdx-spec/)
- "CycloneDX" (https://cyclonedx.org/)
- "Developer Certificate of Origin 1.1" (https://developercertificate.org/)
- "OSS Review Toolkit" (https://oss-review-toolkit.org/)
