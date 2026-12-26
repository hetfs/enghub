ADR-LIC-001: EngHub Software Licensing

Attribute| Value
Status| Accepted
Decision date| 2026-12-26
Decision owner| HETFS LTD
Project| EngHub
Target path| "docs/decisions/ADR-LIC-001-software-licensing.md"

---

1. Context

EngHub is an open engineering and applied-skills platform developed under HETFS LTD. Its intended ecosystem supports collaboration, extensibility, commercial participation, and independent development.

The project requires an explicit software licensing policy that:

- Allows individuals and organizations to use EngHub commercially.
- Permits modification, redistribution, and the creation of derivative works.
- Supports private modifications and independently operated deployments.
- Provides clear copyright and patent licensing terms.
- Establishes predictable obligations for contributors and downstream users.
- Preserves HETFS LTD's ownership of its trademarks and other separately governed assets.

The licensing decision must also distinguish software from educational content, assessment materials, user submissions, and third-party resources.

2. Decision

EngHub adopts the Apache License, Version 2.0 (Apache-2.0) as its default software license.

The approved licensing model is:

Property| Decision
Project model| Open-commercial
Modification policy| Permissive
Default software license| Apache License 2.0
SPDX identifier| "Apache-2.0"
Copyright holder| HETFS LTD, for software owned by the organization
Contribution mechanism| Developer Certificate of Origin (DCO) 1.1
Contributor License Agreement| Not required at this stage

The license applies to EngHub software components for which HETFS LTD has the necessary licensing rights. Contributions and third-party materials remain subject to their applicable copyright ownership and licensing terms.

3. Decision Drivers

The decision is based on the following requirements:

1. Commercial freedom: Individuals and organizations can use EngHub in commercial products and services.
2. Modification freedom: Users can modify the source code and maintain independent derivatives.
3. Redistribution freedom: Users can redistribute original or modified versions under the license's conditions.
4. Patent clarity: The license provides an express patent grant from contributors, subject to its terms.
5. Downstream flexibility: Apache-2.0 does not require recipients to publish private modifications or license an entire derivative work under Apache-2.0.
6. Contributor protection: The license defines patent-litigation termination provisions and warranty disclaimers.
7. Ecosystem compatibility: The license supports commercial adoption, integrations, hosted deployments, and independent development.

4. License Scope

4.1. Covered Materials

Apache-2.0 is the default license for eligible EngHub software, including:

- Application source code.
- Backend services and APIs.
- Frontend application code.
- Internal software libraries and reusable modules.
- Software tooling and automation maintained as part of the project.
- Software configuration and deployment code where HETFS LTD has the authority to license it.
- Technical documentation specifically designated as part of the software distribution.

Each component must have clear ownership and licensing provenance.

4.2. Excluded Materials

The software license does not automatically apply to:

- Educational courses and learning materials.
- Instructor resources and teaching materials.
- Assessment questions, examination materials, and answer keys.
- Learner submissions and portfolios.
- Institutional resources and restricted learning content.
- Third-party datasets and external resources.
- Personal information and user-generated content.
- HETFS LTD or EngHub trademarks, logos, and brand assets.

These materials require separate ownership, licensing, access, and usage policies.

4.3. Third-Party Materials

Third-party software and resources retain their respective licenses. Their inclusion in EngHub does not automatically relicense them under Apache-2.0.

The project must maintain appropriate third-party attribution, license notices, and distribution obligations.

5. Rights Granted

Subject to Apache-2.0's terms, recipients may:

- Use EngHub software for personal, educational, research, and commercial purposes.
- Modify the source code.
- Create derivative works.
- Distribute original or modified versions.
- Integrate EngHub components into commercial products and services.
- Operate independently hosted or managed deployments.
- Distribute software in source or object form.
- Apply additional terms to their own modifications or derivative works, provided they continue to comply with the applicable Apache-2.0 requirements for the original licensed material.

Apache-2.0 does not require recipients to publish private modifications or disclose independently developed source code.

6. Redistribution Requirements

Recipients redistributing EngHub software or derivative works must comply with the applicable Apache-2.0 conditions.

These include:

1. Providing a copy of the Apache-2.0 license.
2. Clearly identifying modified files.
3. Retaining applicable copyright, patent, trademark, and attribution notices.
4. Preserving applicable attribution notices from a "NOTICE" file when one is included in the distribution.
5. Complying with the license's other applicable terms and conditions.

These obligations apply as specified by Apache-2.0. They do not create a general requirement to publish modified source code.

7. Copyright and Ownership

HETFS LTD retains copyright in software it owns and licenses under Apache-2.0.

Adopting Apache-2.0 does not transfer copyright ownership to recipients. Contributors generally retain copyright in their original contributions unless a separate written agreement establishes otherwise.

A contribution must not be assumed to belong exclusively to HETFS LTD merely because it was submitted to the repository or incorporated into EngHub.

Copyright notices must accurately identify the relevant copyright holders. The project must not replace contributor-owned copyright notices with HETFS LTD notices without an appropriate legal basis.

8. Contributor Policy

EngHub adopts the Developer Certificate of Origin (DCO), version 1.1, as its contribution certification mechanism.

The project does not require a Contributor License Agreement (CLA) at this stage.

8.1. Contributor Certification

Contributors must certify that they have the right to submit their contributions under the project's licensing terms.

Every non-merge commit submitted through a pull request must contain a valid "Signed-off-by" trailer matching the commit author's or committer's identity.

Contributors retain copyright in their original contributions unless a separate written agreement establishes otherwise.

8.2. DCO Implementation

The repository provides the following contribution governance files and controls:

File| Responsibility
"DCO"| Contains the unmodified DCO 1.1 text.
"CONTRIBUTING.md"| Documents contribution and sign-off requirements.
"scripts/check_dco.py"| Verifies commit sign-offs.
".github/workflows/dco.yml"| Enforces DCO verification on pull requests.

A DCO sign-off is a certification under the DCO. It does not transfer copyright ownership to HETFS LTD or replace an organization's intellectual property authorization requirements.

8.3. Organization-Sponsored Contributions

Contributions made on behalf of an employer or another organization require appropriate authorization.

Contributors are responsible for ensuring that their employment agreements, contractual obligations, and organizational policies permit the submission.

8.4. Future Contribution Agreements

A future decision to introduce a CLA or change the contribution certification mechanism requires a separate governance decision.

9. Trademark Policy

Apache-2.0 does not grant general permission to use HETFS LTD or EngHub trademarks, logos, or branding.

The following remain subject to separate brand governance:

- HETFS LTD name and identity.
- EngHub name and identity.
- Official project logos.
- Product marks and visual identity.
- Other registered or unregistered brand assets.

Redistribution rights under Apache-2.0 must not be interpreted as permission to imply official endorsement, affiliation, or sponsorship.

A separate trademark and brand usage policy should define permitted uses.

10. License Application Requirements

The project must implement the following repository-level requirements.

10.1. Root License File

A root-level "LICENSE" file must contain the complete, unmodified Apache License, Version 2.0 text.

The official license text must not be modified by inserting project-specific copyright headers or additional licensing conditions.

Copyright ownership for eligible EngHub software must instead be identified through appropriate source-file notices and other applicable attribution records.

10.2. Source-File Notices

Eligible original source files must identify their copyright holder and license using SPDX notices.

For HETFS LTD-owned software, use:

SPDX-FileCopyrightText: 2026 HETFS LTD
SPDX-License-Identifier: Apache-2.0

The copyright year must reflect the applicable year of creation or modification. Valid historical copyright notices must be preserved.

Contributor-owned files must retain appropriate contributor copyright notices. Third-party and generated files must not receive HETFS LTD copyright notices without verifying the relevant ownership and licensing rights.

Use the comment syntax appropriate to each file format.

Python

# SPDX-FileCopyrightText: 2026 HETFS LTD
# SPDX-License-Identifier: Apache-2.0

TypeScript and JavaScript

// SPDX-FileCopyrightText: 2026 HETFS LTD
// SPDX-License-Identifier: Apache-2.0

CSS

/* SPDX-FileCopyrightText: 2026 HETFS LTD */
/* SPDX-License-Identifier: Apache-2.0 */

Shell

# SPDX-FileCopyrightText: 2026 HETFS LTD
# SPDX-License-Identifier: Apache-2.0

10.3. SPDX Identification and Verification

The repository must use SPDX identifiers to make source-file licensing explicit.

Automated source-file verification must check for:

- An "SPDX-FileCopyrightText" notice.
- "SPDX-License-Identifier: Apache-2.0".

The verification script is:

scripts/check_source_licenses.py

It is executed through:

.github/workflows/license-compliance.yml

Exceptions for third-party and generated files must be explicit and reviewable.

10.4. NOTICE File

A root-level "NOTICE" file must be added when required to preserve applicable attributions or when project distributions need to provide additional attribution information.

The project must not use "NOTICE" to introduce restrictions that conflict with Apache-2.0.

The existence of a root-level "LICENSE" does not, by itself, establish that a "NOTICE" file is required.

10.5. Dependency Compliance

The project must maintain a dependency licensing process that:

- Identifies direct and transitive dependencies.
- Records package names, versions, sources, and license identifiers.
- Reviews declared and detected license information.
- Classifies dependencies according to the approved dependency policy.
- Preserves third-party license and attribution notices.
- Blocks dependencies with unknown, unlicensed, or unapproved licensing terms.
- Requires explicit review for copyleft, source-available, and proprietary dependencies.
- Generates and reviews software bills of materials before releases.

The detailed requirements are defined in:

docs/engineering/software-licensing-and-dependency-policy.md

OSS Review Toolkit (ORT) is the selected dependency analysis and reporting tool.

The project must maintain and validate a project-owned ORT policy configuration before claiming that all EngHub-specific dependency classifications are automatically enforced.

10.6. Automated Compliance Workflows

The repository must provide automated verification for:

Control| Implementation
Source-file SPDX notices| "scripts/check_source_licenses.py"
Source and dependency checks| ".github/workflows/license-compliance.yml"
DCO commit sign-offs| "scripts/check_dco.py"
DCO pull request enforcement| ".github/workflows/dco.yml"
Dependency analysis and reporting| OSS Review Toolkit

Dependency analysis must run when supported manifests or lockfiles are present.

A successful dependency-analysis run must not be interpreted as proof of full EngHub policy compliance until project-owned ORT rules have been implemented and validated.

11. Dependency License Classifications

The following classifications define the project's default dependency review requirements.

Classification| Examples| Default Decision
Permissive| Apache-2.0, MIT, BSD-2-Clause, BSD-3-Clause, ISC, Zlib| Allowed after license and notice review
File-level or weak copyleft| MPL-2.0, EPL-2.0, LGPL variants| Requires compatibility and distribution review
Strong copyleft| GPL variants| Requires explicit legal and distribution review
Network copyleft| AGPL variants| Not approved by default; requires explicit approval
Source-available or restricted| SSPL, BSL variants| Not approved by default; requires explicit approval
Proprietary or commercial| Vendor-specific terms| Requires explicit approval and documented rights
Unknown or unlicensed| "NOASSERTION", "NONE", missing or conflicting metadata| Block pending investigation

These classifications are review defaults, not a substitute for examining the actual license text, version, exceptions, linking model, distribution model, and applicable law.

A dependency must not be approved solely because a scanner reports a familiar SPDX identifier.

11.1. Permissive Dependencies

Permissive dependencies may be accepted after maintainers verify:

- The declared license matches the distributed package.
- Required copyright and attribution notices are preserved.
- Required license text is included in distributions.
- The dependency does not introduce incompatible additional terms.

11.2. Copyleft Dependencies

Dependencies under MPL, EPL, LGPL, GPL, or AGPL require a documented compatibility review.

The review must consider:

- The exact license version and any exceptions.
- Whether the dependency is modified.
- Whether it is linked, embedded, dynamically loaded, or distributed separately.
- Whether source code or notices must accompany distribution.
- Whether network-use obligations apply.
- Whether the planned deployment and distribution model is compatible.

An unapproved copyleft dependency must not be merged.

11.3. Restricted and Proprietary Dependencies

SSPL, BSL, proprietary, and other source-available or restricted licenses are not approved by default.

A maintainer must obtain the required approval and document the applicable commercial and distribution rights before adoption.

11.4. Unknown, Missing, or Conflicting Licenses

A dependency with missing, unknown, ambiguous, or conflicting license information must be blocked pending investigation.

Permission must not be inferred from public availability, a package registry listing, or the absence of an explicit prohibition.

11.5. Dependency Review Records

A dependency review must record, at minimum:

- Package name.
- Exact version.
- Direct or transitive status.
- Package source or registry.
- Declared license.
- Detected license and evidence.
- Whether the dependency is modified.
- Distribution and usage context.
- Required notices and obligations.
- Review outcome and reviewer.

Any approved exception must also record its rationale, scope, conditions, approval, and review date.

12. Software Bills of Materials

Before a release, maintainers must generate and review an SBOM for the distributed software.

The project should produce:

- SPDX SBOM.
- CycloneDX SBOM.

The release review must verify dependency identity, versions, license information, and required notices.

SBOMs and dependency reports should be retained as release artifacts.

ORT is the selected tool for dependency analysis, license evaluation, and report generation. Its configuration and output must be reviewed as part of the release process.

13. Alternatives Considered

13.1. MIT License

Status: Not selected.

MIT provides permissive usage, modification, and redistribution rights. However, Apache-2.0 provides an express patent license and a more detailed redistribution framework.

13.2. GNU General Public License v3.0

Status: Rejected.

GPL-3.0 introduces reciprocal distribution requirements that do not align with EngHub's intended permissive downstream modification policy.

13.3. GNU Affero General Public License v3.0

Status: Rejected.

AGPL-3.0 introduces source-code disclosure obligations for certain modified versions operated as network services. This conflicts with the intended commercial flexibility and permissive modification policy.

13.4. Proprietary License

Status: Rejected.

A proprietary license would restrict the open-commercial model and the intended freedom to modify and redistribute EngHub.

13.5. Contributor License Agreement

Status: Not selected.

A CLA can establish additional rights and permissions through a separate agreement. However, EngHub does not currently require a copyright assignment or additional licensing grant beyond the contribution certification established by DCO 1.1.

The DCO is the selected mechanism because it provides contributor certification while allowing contributors to retain copyright in their original work.

A CLA may be reconsidered through a separate governance decision if future project requirements justify it.

14. Consequences

14.1. Positive Consequences

- EngHub can be adopted by individuals, educational institutions, startups, and enterprises.
- Commercial organizations can integrate and operate EngHub.
- Independent developers can create and distribute modified versions.
- The project has explicit patent licensing terms.
- Downstream organizations can maintain private modifications.
- The license supports a broad contributor and integration ecosystem.
- Contributors retain copyright in their original work unless separately agreed otherwise.
- DCO provides a documented contribution certification mechanism.
- Automated checks provide a foundation for repeatable licensing verification.

14.2. Trade-Offs

- HETFS LTD cannot prevent compliant redistribution of the software merely because it is commercial.
- Competitors may independently host or modify EngHub.
- Copyright and attribution notices must be preserved as required.
- The organization must establish clear contribution ownership and licensing processes.
- Trademark protection and educational content governance require separate policies.
- Apache-2.0 does not guarantee that all third-party dependencies are compatible.
- Automated license detection can produce incomplete or incorrect results and requires human review.
- A permissive license does not prevent third parties from maintaining private modifications.

15. Implementation Checklist

The following checklist tracks implementation of this decision.

15.1. Licensing Foundation

- [x] Add "LICENSE" at the repository root.
- [ ] Verify that "LICENSE" contains the complete, unmodified official Apache-2.0 text.
- [x] Establish Apache-2.0 as the default software license.
- [x] Define source-file copyright and SPDX notice requirements.
- [x] Document contributor copyright preservation.
- [ ] Apply appropriate notices to eligible original source files when source code is introduced.
- [ ] Determine whether a "NOTICE" file is required.

15.2. Contribution Governance

- [x] Select DCO 1.1 as the contribution certification mechanism.
- [x] Decide against requiring a CLA at this stage.
- [x] Document contribution authorization and sign-off requirements.
- [x] Add the DCO 1.1 text to the repository.
- [x] Document contributor requirements in "CONTRIBUTING.md".
- [x] Define automated DCO verification.
- [ ] Validate DCO enforcement through an actual GitHub Actions pull request run.

15.3. Dependency Governance

- [x] Document third-party dependency licensing requirements.
- [x] Define default dependency license classifications.
- [x] Define dependency review and exception requirements.
- [x] Select ORT for dependency analysis and reporting.
- [x] Establish the initial dependency-analysis workflow.
- [ ] Implement project-owned ORT policy rules for EngHub dependency classifications.
- [ ] Test accepted, review-required, and blocked dependency scenarios.
- [ ] Validate dependency analysis against actual project manifests and lockfiles.
- [ ] Generate and review SBOMs for release distributions.

15.4. Automated Compliance

- [x] Define automated source-file SPDX verification.
- [x] Define automated DCO verification.
- [x] Establish a workflow for source-file and dependency license checks.
- [ ] Validate the workflows in GitHub Actions.
- [ ] Verify that policy violations fail the relevant CI checks.
- [ ] Confirm that dependency reports and SBOM artifacts are retained appropriately.

15.5. Separate Governance Requirements

- [ ] Define educational content licensing separately.
- [ ] Define assessment material access and licensing separately.
- [ ] Establish HETFS LTD and EngHub trademark usage rules.
- [ ] Review existing files for ownership and licensing provenance before applying the license retrospectively.

Verification note: The root "LICENSE" exists, and GitHub identifies the repository license as Apache-2.0. Exact text verification against the official Apache license remains outstanding.

Implementation note: The policy and automation definitions establish the intended compliance controls. They must be committed and tested in the repository before their implementation can be considered verified. Source-file notice application depends on the introduction of eligible source files. Dependency inventory and project-specific ORT policy enforcement depend on the introduction and validation of dependency manifests and lockfiles.

16. Acceptance Criteria

This decision is considered fully implemented when:

1. The ADR is present in the repository and marked Accepted.
2. The root "LICENSE" contains the complete, unmodified official Apache-2.0 text.
3. The copyright holder is correctly identified for organization-owned software.
4. Eligible original source files carry appropriate copyright and SPDX notices, with automated verification.
5. Third-party dependencies have a documented licensing policy and automated analysis process, with project-specific policy rules validated before full enforcement is claimed.
6. Contribution licensing requirements are documented and DCO sign-offs are automatically verified.
7. Educational content, assessment materials, and trademarks have separate governance boundaries.
8. License verification is incorporated into the repository's release process.
9. SBOM generation and review are integrated into release preparation.
10. All required compliance workflows have passed validation.

Acceptance of this ADR establishes the licensing decision. It does not mean that all implementation requirements have already been completed.

17. References

- "Apache License, Version 2.0" (https://www.apache.org/licenses/LICENSE-2.0)
- "Applying the Apache License, Version 2.0" (https://www.apache.org/legal/apply-license)
- "Apache Licensing and Distribution FAQ" (https://www.apache.org/foundation/license-faq)
- "SPDX License List" (https://spdx.org/licenses/)
- "SPDX Specifications" (https://spdx.github.io/spdx-spec/)
- "Developer Certificate of Origin" (https://developercertificate.org/)
- "OSS Review Toolkit" (https://oss-review-toolkit.org/)

---

18. Approval Record

Attribute| Value
Decision| Approved
Approved by| HETFS LTD
Approval date| 2026-12-26
Decision status| Accepted
Selected license| Apache License 2.0 ("Apache-2.0")
Copyright holder| HETFS LTD
Contribution mechanism| DCO 1.1
CLA requirement| Not required at this stage
Project model| Open-commercial
Modification policy| Permissive

This ADR is the authoritative record of EngHub's software licensing decision. Any future change to the default software license or contribution licensing mechanism requires a new decision or a formally recorded superseding ADR.
