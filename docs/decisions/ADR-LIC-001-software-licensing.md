ADR-LIC-001: EngHub Software Licensing

Attribute| Value
Status| Accepted
Decision date| 2026-12-26
Decision owner| HETFS LTD
Project| EngHub
Decision category| Licensing and governance

---

1. Context

EngHub is an open engineering and applied-skills platform developed by HETFS LTD. Its intended ecosystem supports collaboration, extensibility, commercial participation and independent development.

EngHub requires a clear software licensing model that:

- Allows individuals and organizations to use the software commercially.
- Permits modification, redistribution and the creation of derivative works.
- Supports private modifications and independently operated deployments.
- Provides clear copyright and patent licensing terms.
- Establishes predictable obligations for contributors and downstream users.
- Preserves HETFS LTD's ownership of its trademarks and separately governed assets.

The licensing decision must distinguish software from educational content, assessment materials, learner submissions, personal information, third-party resources and other materials that require separate governance.

The project also requires a contribution model that establishes contributors' authority to submit their work without automatically transferring their copyright to HETFS LTD.

2. Decision

EngHub adopts the Apache License, Version 2.0 ("Apache-2.0") as its default license for eligible software.

The approved licensing model is:

Property| Decision
Project model| Open-commercial
Modification policy| Permissive
Default software license| Apache License 2.0
SPDX identifier| "Apache-2.0"
Copyright holder| HETFS LTD, for software owned by the organization
Contribution certification| Developer Certificate of Origin (DCO) 1.1
Contributor License Agreement| Not required at this stage

The license applies only to software components for which HETFS LTD has the necessary licensing rights. Contributions and third-party materials remain subject to their applicable copyright ownership and licensing terms.

The operational requirements for applying this decision are defined in the "Software Licensing and Dependency Policy" (../architecture/software-licensing-and-dependency-policy.md).

3. Decision Drivers

The decision is based on the following requirements:

1. Commercial freedom: Individuals and organizations can use EngHub in commercial products and services.
2. Modification freedom: Users can modify the source code and maintain independent derivatives.
3. Redistribution freedom: Users can redistribute original or modified versions under the license's conditions.
4. Patent clarity: Apache-2.0 provides an express patent license from contributors, subject to its terms.
5. Downstream flexibility: Apache-2.0 does not generally require recipients to publish private modifications or license an entire derivative work under Apache-2.0.
6. Contributor protection: The license defines patent-litigation termination provisions and warranty disclaimers.
7. Ecosystem compatibility: The license supports commercial adoption, integrations, hosted deployments and independent development.
8. Contribution transparency: The contribution process should establish contributor certification without requiring an automatic copyright assignment.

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

This decision does not automatically apply Apache-2.0 to:

- Educational courses and learning materials.
- Instructor resources and teaching materials.
- Assessment questions, examination materials and answer keys.
- Learner submissions and portfolios.
- Institutional resources and restricted learning content.
- Third-party datasets and external resources.
- Personal information and user-generated content.
- HETFS LTD or EngHub trademarks, logos and brand assets.

These materials require separate ownership, licensing, access and usage policies. They remain subject to applicable legal, privacy, contractual and institutional obligations.

4.3. Third-Party Materials

Third-party software and resources retain their respective licenses.

Their inclusion in EngHub does not automatically relicense them under Apache-2.0.

The project must preserve applicable third-party attribution, license notices and distribution obligations.

5. Rights Granted

Subject to Apache-2.0's terms, recipients may:

- Use EngHub software for personal, educational, research and commercial purposes.
- Modify the source code.
- Create derivative works.
- Distribute original or modified versions.
- Integrate EngHub components into commercial products and services.
- Operate independently hosted or managed deployments.
- Distribute software in source or object form.
- Apply additional terms to their own modifications or derivative works while complying with the applicable Apache-2.0 requirements for the original licensed material.

Apache-2.0 does not generally require recipients to publish private modifications or disclose independently developed source code.

6. Redistribution Requirements

Recipients redistributing EngHub software or derivative works must comply with the applicable Apache-2.0 conditions.

These include:

1. Providing a copy of the Apache-2.0 license.
2. Clearly identifying modified files.
3. Retaining applicable copyright, patent, trademark and attribution notices.
4. Preserving applicable attribution notices from a "NOTICE" file when one is included in the distribution.
5. Complying with the license's other applicable terms and conditions.

These obligations apply as specified by Apache-2.0. They do not create a general requirement to publish modified source code.

7. Copyright and Ownership

HETFS LTD retains copyright in software it owns and licenses under Apache-2.0.

Adopting Apache-2.0 does not transfer copyright ownership to recipients.

Contributors generally retain copyright in their original contributions unless a separate written agreement establishes otherwise.

A contribution must not be assumed to belong exclusively to HETFS LTD merely because it was submitted to the repository or incorporated into EngHub.

Copyright notices must accurately identify the relevant copyright holders. Contributor-owned copyright notices must not be replaced with HETFS LTD notices without an appropriate legal basis.

Third-party and generated materials must retain their applicable ownership and licensing information.

8. Contribution Certification

EngHub adopts the Developer Certificate of Origin (DCO), version 1.1, as its contribution certification mechanism.

The project does not require a Contributor License Agreement (CLA) at this stage.

Contributors must certify that they have the right to submit their contributions under the project's licensing terms.

Every non-merge commit submitted through a pull request must contain a valid "Signed-off-by" trailer matching the commit author's or committer's identity, as documented in the project's contribution guidelines.

A DCO sign-off:

- Certifies the contributor's authority to submit the contribution under the DCO terms.
- Does not transfer copyright ownership to HETFS LTD.
- Does not replace an employer's or organization's intellectual property authorization requirements.
- Does not automatically establish that a contribution is free of third-party licensing obligations.

Contributions made on behalf of an employer or another organization require appropriate authorization. Contributors remain responsible for complying with their employment agreements, contractual obligations and organizational policies.

The implementation and verification of contribution requirements are governed by "CONTRIBUTING.md" (../../CONTRIBUTING.md).

A future decision to introduce a CLA or change the contribution certification mechanism requires a separate governance decision.

9. Trademark and Brand Governance

Apache-2.0 does not grant general permission to use HETFS LTD or EngHub trademarks, logos or branding.

The following remain subject to separate brand governance:

- HETFS LTD name and identity.
- EngHub name and identity.
- Official project logos.
- Product marks and visual identity.
- Other registered or unregistered brand assets.

Redistribution rights under Apache-2.0 must not be interpreted as permission to imply official endorsement, affiliation or sponsorship.

A separate trademark and brand usage policy should define permitted uses.

10. Alternatives Considered

10.1. MIT License

Status: Not selected.

MIT provides permissive usage, modification and redistribution rights. However, Apache-2.0 provides an express patent license and a more detailed redistribution framework.

10.2. GNU General Public License v3.0

Status: Rejected.

GPL-3.0 introduces reciprocal distribution requirements that do not align with EngHub's intended permissive downstream modification policy.

10.3. GNU Affero General Public License v3.0

Status: Rejected.

AGPL-3.0 introduces source-code disclosure obligations for certain modified versions operated as network services. This does not align with EngHub's intended commercial flexibility and permissive modification policy.

10.4. Proprietary License

Status: Rejected.

A proprietary license would restrict the open-commercial model and the intended freedom to modify and redistribute EngHub.

10.5. Contributor License Agreement

Status: Not selected.

A CLA can establish additional rights and permissions through a separate agreement. However, EngHub does not currently require a copyright assignment or additional licensing grant beyond the contribution certification established by DCO 1.1.

The DCO is the selected mechanism because it provides contributor certification while allowing contributors to retain copyright in their original work.

A CLA may be reconsidered through a separate governance decision if future project requirements justify it.

11. Consequences

11.1. Positive Consequences

- EngHub can be adopted by individuals, educational institutions, startups and enterprises.
- Commercial organizations can integrate and operate EngHub.
- Independent developers can create and distribute modified versions.
- The project has explicit patent licensing terms.
- Downstream organizations can maintain private modifications.
- The license supports a broad contributor and integration ecosystem.
- Contributors retain copyright in their original work unless separately agreed otherwise.
- DCO provides a documented contribution certification mechanism.
- The project has a clear distinction between software licensing and separately governed materials.

11.2. Trade-offs

- HETFS LTD cannot prevent compliant redistribution of the software merely because it is commercial.
- Competitors may independently host or modify EngHub.
- Copyright and attribution notices must be preserved as required.
- The organization must maintain clear contribution ownership and licensing processes.
- Trademark protection and educational content governance require separate policies.
- Apache-2.0 does not guarantee that all third-party dependencies are compatible.
- License identification and dependency analysis can produce incomplete or incorrect results and require human review.
- A permissive license does not prevent third parties from maintaining private modifications.

12. Implementation and Governance

This ADR establishes the licensing decision. It does not claim that every operational control, verification process or automation requirement has been implemented.

The "Software Licensing and Dependency Policy" (../architecture/software-licensing-and-dependency-policy.md) defines the operational requirements, including:

- Copyright and source-file notices.
- Dependency license classification and review.
- Third-party attribution and redistribution obligations.
- Dependency review records and exceptions.
- Software Bill of Materials (SBOM) expectations.
- Pull request and release review requirements.
- Compliance tooling and implementation status.

The repository's actual implementation status must be reported accurately. Proposed, deferred or unvalidated controls must not be described as operational.

HETFS LTD maintainers are responsible for applying this decision and maintaining its supporting policy.

Changes to the default software license or contribution certification mechanism require a new or superseding ADR.

Changes to operational requirements must be reflected in the supporting policy and reviewed by the responsible maintainers.

13. References

- "Apache License, Version 2.0" (https://www.apache.org/licenses/LICENSE-2.0)
- "Applying the Apache License, Version 2.0" (https://www.apache.org/legal/apply-license)
- "Apache Licensing and Distribution FAQ" (https://www.apache.org/foundation/license-faq)
- "SPDX License List" (https://spdx.org/licenses/)
- "SPDX Specifications" (https://spdx.github.io/spdx-spec/)
- "Developer Certificate of Origin 1.1" (https://developercertificate.org/)
- "EngHub Software Licensing and Dependency Policy" (../architecture/software-licensing-and-dependency-policy.md)
- "Contributing to EngHub" (../../CONTRIBUTING.md)

---

14. Approval Record

Attribute| Value
Decision| Approved
Approved by| HETFS LTD
Approval date| 2026-12-26
Decision status| Accepted
Selected license| Apache License 2.0 ("Apache-2.0")
Copyright holder| HETFS LTD, for organization-owned software
Contribution mechanism| DCO 1.1
CLA requirement| Not required at this stage
Project model| Open-commercial
Modification policy| Permissive

This ADR is the authoritative record of EngHub's software licensing decision. Any future change to the default software license or contribution licensing mechanism requires a new decision or a formally recorded superseding ADR.
