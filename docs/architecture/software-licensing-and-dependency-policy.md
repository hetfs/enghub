Software Licensing and Dependency Policy

1. Purpose

This document defines how EngHub identifies, licenses, reviews, and distributes software and third-party dependencies.

It implements the decisions recorded in "ADR-LIC-001: EngHub Software Licensing" (../decisions/ADR-LIC-001-software-licensing.md).

The default license for eligible EngHub software is the Apache License, Version 2.0 ("Apache-2.0").

This document defines policy requirements. It does not imply that automated scanning, CI enforcement, or release reporting is currently implemented.

2. Scope

This policy applies to:

- Original EngHub application source code.
- Backend and frontend software.
- Internal libraries and reusable modules.
- Build, test, deployment, and automation code.
- Direct and transitive software dependencies.
- Third-party software distributed with EngHub.

This policy does not establish licensing terms for educational content, assessments, learner submissions, personal information, third-party datasets, or HETFS LTD and EngHub trademarks. Those materials require separate governance.

3. Ownership and Source-File Notices

3.1. HETFS LTD-owned source files

Original source files owned by HETFS LTD must identify the copyright holder and license.

Use these SPDX identifiers:

SPDX-FileCopyrightText: 2026 HETFS LTD
SPDX-License-Identifier: Apache-2.0

The copyright year must reflect the applicable year of creation or modification. Preserve valid historical copyright notices.

3.2. Contributor-owned files

Contributors retain copyright in their original contributions unless a separate written agreement establishes otherwise.

A contributor's copyright notice must not be replaced with a HETFS LTD notice merely because the contribution is included in EngHub. The project may identify multiple copyright holders where appropriate.

3.3. Third-party and generated files

Do not apply HETFS LTD copyright or Apache-2.0 notices to:

- Third-party source files.
- Vendored dependencies.
- Generated code whose ownership or licensing is different.
- Files copied from external projects.
- Assets with separate licensing terms.

Preserve the original notices and required attribution for these materials.

3.4. File-header examples

Python:

# SPDX-FileCopyrightText: 2026 HETFS LTD
# SPDX-License-Identifier: Apache-2.0

TypeScript and JavaScript:

// SPDX-FileCopyrightText: 2026 HETFS LTD
// SPDX-License-Identifier: Apache-2.0

CSS:

/* SPDX-FileCopyrightText: 2026 HETFS LTD */
/* SPDX-License-Identifier: Apache-2.0 */

Shell:

# SPDX-FileCopyrightText: 2026 HETFS LTD
# SPDX-License-Identifier: Apache-2.0

Use the comment syntax appropriate to the file format. These examples are templates, not a requirement to add notices to documentation or unrelated file types.

4. Dependency Licensing Policy

Every direct and transitive dependency must have an identifiable license or documented legal basis for use.

Review dependencies before adding, upgrading, replacing, or redistributing them. Do not infer permission from public availability, a package registry listing, or the absence of an explicit prohibition.

4.1. License classifications

Classification| Examples| Default decision
Permissive| Apache-2.0, MIT, BSD-2-Clause, BSD-3-Clause, ISC, Zlib| Allowed after license and notice review
File-level or weak copyleft| MPL-2.0, EPL-2.0, LGPL variants| Requires compatibility and distribution review
Strong copyleft| GPL variants| Requires explicit legal and distribution review
Network copyleft| AGPL variants| Not approved by default; requires explicit approval
Source-available or restricted| SSPL, BSL variants| Not approved by default; requires explicit approval
Proprietary or commercial| Vendor-specific terms| Requires explicit approval and documented rights
Unknown or unlicensed| "NOASSERTION", "NONE", missing or conflicting metadata| Block pending investigation

These classifications are review defaults, not a substitute for examining the actual license text, version, exceptions, linking model, distribution model, and applicable law.

A dependency must not be approved solely because a scanner reports a familiar SPDX identifier.

4.2. Permissive dependencies

Permissive dependencies may be accepted after maintainers verify:

- The declared license matches the distributed package.
- Required copyright and attribution notices are preserved.
- Required license text is included in distributions.
- The dependency does not introduce incompatible additional terms.

4.3. Copyleft dependencies

Dependencies under MPL, EPL, LGPL, GPL, or AGPL require a documented compatibility review.

The review must consider:

- The exact license version and any exceptions.
- Whether the dependency is modified.
- Whether it is linked, embedded, dynamically loaded, or distributed separately.
- Whether source code or notices must accompany distribution.
- Whether network-use obligations apply.
- Whether the planned deployment and distribution model is compatible.

Do not merge an unapproved copyleft dependency.

4.4. Restricted and proprietary dependencies

SSPL, BSL, proprietary, and other source-available or restricted licenses are not approved by default.

A maintainer must obtain the required approval and document the applicable commercial and distribution rights before adoption.

4.5. Unknown, missing, or conflicting licenses

A dependency with missing, unknown, ambiguous, or conflicting license information must be blocked pending investigation.

Do not assume that a dependency is permitted because its source code or package is publicly accessible.

5. Dependency Review Records

A dependency review must record, at minimum:

- Package name.
- Exact version.
- Direct or transitive status.
- Package source or registry.
- Declared license.
- Detected license and supporting evidence, where available.
- Whether the dependency is modified.
- Distribution and usage context.
- Required notices and obligations.
- Review outcome and reviewer.

Any approved exception must also record its rationale, scope, conditions, approval, and review date.

6. Verification and Tooling Status

6.1. Source-file verification policy

Eligible original source files must carry the appropriate copyright and SPDX notices described in Section 3.

Automated source-file verification is not currently an active repository control. The previous custom source-license checker and licensing workflow have been removed from the active project configuration.

The project is deferring REUSE tooling adoption and license-metadata remediation. This policy therefore does not claim that source-file notices are automatically scanned or enforced.

If the project revisits automated verification, maintainers must first agree on the required scope, exclusions, exception format, maintenance burden, and validation criteria.

6.2. Dependency analysis

Dependency analysis is a policy requirement for release and dependency review, but automated analysis is not currently active in repository CI.

OSS Review Toolkit (ORT) is documented as a candidate tool for dependency inventory, license analysis, policy evaluation, and reporting. ORT adoption, project-specific configuration, and automated enforcement have not been implemented or validated. A successful default scanner run must not be treated as proof of policy compliance.

Any future tooling decision must include validation against the project's actual manifests and lockfiles, documented handling of unsupported ecosystems, and review of false positives and false negatives.

6.3. Pull request review

Until automated checks are implemented and validated, maintainers must review licensing changes manually.

Pull request review must consider:

- Ownership and provenance of new source files and assets.
- Required source-file notices.
- New, upgraded, or replaced dependencies.
- License compatibility and redistribution obligations.
- Required third-party notices and attribution.
- DCO sign-offs on all non-merge commits, as required by the contribution policy.

This is a manual review requirement, not a claim that a CI workflow currently enforces these checks.

7. Software Bills of Materials

Before a release, maintainers should generate and review an SBOM for the distributed software when the project's dependency inventory and release process support it.

Preferred formats are:

- SPDX SBOM.
- CycloneDX SBOM.

The release review should verify dependency identity, versions, license information, and required notices. SBOM generation, review, and artifact retention are not currently automated repository controls.

8. License and Notice Distribution

The root "LICENSE" file must contain the complete, unmodified Apache License, Version 2.0 text.

Preserve third-party license texts, copyright notices, and attributions as required by their licenses.

Add a root "NOTICE" file when required by Apache-2.0 or when project distributions need to preserve applicable attribution information.

Do not create a "NOTICE" file merely to restate the project's license or introduce restrictions inconsistent with Apache-2.0.

9. Contribution Requirements

EngHub uses Developer Certificate of Origin version 1.1. Every non-merge commit submitted through a pull request must include a valid "Signed-off-by" trailer matching the commit author's or committer's identity.

The project does not require a CLA at this stage.

The DCO requirement is currently checked manually. Automated DCO enforcement is not configured in the repository.

See:

- "Developer Certificate of Origin 1.1" (https://developercertificate.org/)
- "Contributing to EngHub" (../../CONTRIBUTING.md)
- "ADR-LIC-001: EngHub Software Licensing" (../decisions/ADR-LIC-001-software-licensing.md)

10. Governance and Exceptions

HETFS LTD maintainers are responsible for reviewing dependency licensing and applying this policy.

An exception must be explicit, documented, scoped to the relevant package and version, and approved by an authorized maintainer.

A material change to the default software license or contribution licensing mechanism requires a new or superseding architecture decision record.

11. References

- "Apache License 2.0" (https://www.apache.org/licenses/LICENSE-2.0)
- "Applying the Apache License" (https://www.apache.org/legal/apply-license)
- "SPDX License List" (https://spdx.org/licenses/)
- "SPDX specifications" (https://spdx.github.io/spdx-spec/)
- "Developer Certificate of Origin 1.1" (https://developercertificate.org/)
- "OSS Review Toolkit" (https://oss-review-toolkit.org/)
