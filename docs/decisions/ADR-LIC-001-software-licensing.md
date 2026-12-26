
ADR-LIC-001: EngHub Software Licensing

- Status: Accepted
- Decision date: 2026-12-26
- Decision owner: HETFS LTD
- Project: EngHub
- Target path: "decisions/ADR-LIC-001-software-licensing.md"

---

1. Context

EngHub is an open engineering and applied-skills platform developed under HETFS LTD. Its intended ecosystem supports collaboration, extensibility, commercial participation, and independent development.

The project needs an explicit software licensing policy that:

- Allows individuals and organizations to use EngHub commercially.
- Permits modification, redistribution, and derivative works.
- Supports private modifications and independently operated deployments.
- Provides clear copyright and patent licensing terms.
- Establishes predictable obligations for contributors and downstream users.
- Preserves HETFS LTD's ownership of its trademarks and other separately governed assets.

The licensing decision must also distinguish software from educational content, assessment materials, user submissions, and third-party resources.

2. Decision

EngHub adopts the Apache License, Version 2.0 (Apache-2.0) as its default software license.

The licensing model is open-commercial, with a permissive modification policy.

The copyright holder for software owned by the organization is:

HETFS LTD

The standard SPDX license identifier is:

"Apache-2.0"

The license applies to EngHub software components for which HETFS LTD has the necessary licensing rights. Contributions from other copyright holders must be handled according to their applicable contribution and licensing terms.

3. Decision Drivers

The decision is based on the following requirements:

1. Commercial freedom: Organizations and individuals can use EngHub in commercial products and services.
2. Modification freedom: Users can modify the software and maintain independent derivatives.
3. Redistribution freedom: Users can redistribute original or modified versions under the license's conditions.
4. Patent clarity: Contributors provide the patent license described by Apache-2.0.
5. Downstream flexibility: Users are not required by Apache-2.0 to publish their modifications or license their entire derivative work under Apache-2.0.
6. Contributor protection: The license includes defined patent-litigation termination provisions and warranty disclaimers.
7. Ecosystem compatibility: The license supports commercial adoption, integrations, hosted deployments, and independent development.

4. License Scope

4.1 Covered materials

Apache-2.0 is the default license for eligible EngHub software, including:

- Application source code.
- Backend services and APIs.
- Frontend application code.
- Internal software libraries and reusable modules.
- Software tooling and automation maintained as part of the project.
- Software configuration and deployment code where HETFS LTD has the authority to license it.
- Technical documentation specifically designated as part of the software distribution.

Each component must have clear ownership and licensing provenance.

4.2 Excluded materials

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

4.3 Third-party materials

Third-party software and resources retain their respective licenses.

Their inclusion in EngHub does not automatically relicense them under Apache-2.0.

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
- License their own modifications under additional or different terms, provided the applicable Apache-2.0 requirements are met.

The license does not require recipients to publish private modifications or disclose their independently developed source code.

6. Redistribution Requirements

Recipients redistributing EngHub software or derivative works must comply with the applicable Apache-2.0 conditions.

These include:

1. Providing a copy of the Apache-2.0 license.
2. Clearly identifying modified files.
3. Retaining applicable copyright, patent, trademark, and attribution notices.
4. Preserving applicable attribution notices from a "NOTICE" file when one is included in the distribution.
5. Respecting the license's other terms and conditions.

These obligations apply as specified by the license. They do not create a general requirement to publish modified source code.

7. Copyright and Ownership

HETFS LTD retains copyright in software it owns and licenses under Apache-2.0.

The adoption of Apache-2.0 does not transfer copyright ownership to recipients.

Contributors generally retain copyright in their original contributions unless a separate agreement establishes otherwise.

A contribution must not be assumed to belong exclusively to HETFS LTD merely because it was submitted to the repository or incorporated into EngHub.

The project must establish a contribution policy that confirms contributors have the authority to submit their work under the project's licensing terms.

8. Contributor Policy

Before accepting external contributions into the project, EngHub must establish a documented contribution policy.

The policy must address:

- Contributor identity and authorization.
- Confirmation that submitted work may be contributed under Apache-2.0.
- Third-party code and dependency restrictions.
- Copyright and attribution preservation.
- Contributions submitted by employees or contractors.
- Contributions submitted on behalf of organizations.

The project must select and document an appropriate contribution mechanism.

The following options remain available for a separate governance decision:

- Developer Certificate of Origin (DCO): Contributors certify their right to submit contributions under the project's terms.
- Contributor License Agreement (CLA): Contributors grant specified rights through a separate agreement.

Neither mechanism should be treated as automatically transferring copyright ownership.

The selection of a DCO or CLA is deferred to a separate project governance decision.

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

10.1 Root license file

Add a root-level "LICENSE" file containing the complete, unmodified Apache License, Version 2.0 text.

The copyright notice must identify HETFS LTD as the copyright holder for eligible organization-owned software.

10.2 Source file notices

Eligible original source files should include an appropriate license header.

The standard notice is:

Copyright 2026 HETFS LTD

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.

The year must reflect the applicable copyright year. The notice must not be applied to third-party files or contributions without verifying the relevant ownership and licensing rights.

10.3 SPDX identification

Where supported, source files and package metadata should identify the license using:

"SPDX-License-Identifier: Apache-2.0"

10.4 NOTICE file

A root-level "NOTICE" file should be added when required to preserve applicable attributions or when the project needs to provide additional attribution information.

The project must not use "NOTICE" to introduce restrictions that conflict with Apache-2.0.

10.5 Dependency compliance

The project must maintain a dependency licensing process that:

- Identifies direct and transitive dependencies.
- Records dependency license identifiers.
- Detects incompatible or restricted licenses.
- Preserves third-party notices.
- Reviews licenses before introducing new dependencies.
- Supports license verification during release preparation.

11. Alternatives Considered

MIT License

Status: Not selected.

MIT provides permissive usage, modification, and redistribution rights. However, Apache-2.0 provides a more explicit patent license and a more detailed redistribution framework.

GNU General Public License v3.0

Status: Rejected.

GPL-3.0 introduces reciprocal distribution requirements that do not align with EngHub's intended permissive downstream modification policy.

GNU Affero General Public License v3.0

Status: Rejected.

AGPL-3.0 introduces network-use source-disclosure obligations for modified versions operated as network services. This conflicts with the intended commercial flexibility and permissive modification policy.

Proprietary License

Status: Rejected.

A proprietary license would restrict the open-commercial model and the intended freedom to modify and redistribute EngHub.

12. Consequences

12.1 Positive consequences

- EngHub can be adopted by individuals, educational institutions, startups, and enterprises.
- Commercial organizations can integrate and operate EngHub.
- Independent developers can create and distribute modified versions.
- The project has explicit patent licensing terms.
- Downstream organizations can maintain private modifications.
- The license supports a broad contributor and integration ecosystem.

12.2 Trade-offs

- HETFS LTD cannot prevent compliant redistribution of the software merely because it is commercial.
- Competitors may independently host or modify EngHub.
- Copyright and attribution notices must be preserved as required.
- The organization must establish clear contribution ownership and licensing processes.
- Trademark protection and educational content governance require separate policies.
- Apache-2.0 does not guarantee that all third-party dependencies are compatible.

13. Implementation Checklist

The following work is required to implement this decision:

- [ ] Add "LICENSE" at the repository root.
- [ ] Include the complete, unmodified Apache-2.0 license text.
- [ ] Add appropriate copyright and SPDX notices to eligible original source files.
- [ ] Determine whether a "NOTICE" file is required.
- [ ] Document third-party dependency licensing requirements.
- [ ] Select and document DCO or CLA.
- [ ] Establish contribution ownership and authorization requirements.
- [ ] Define educational content licensing separately.
- [ ] Define assessment material access and licensing separately.
- [ ] Establish HETFS LTD and EngHub trademark usage rules.
- [ ] Add license verification to repository quality and release checks.
- [ ] Review existing files for ownership and licensing provenance before applying the license retrospectively.

14. Acceptance Criteria

This decision is considered implemented when:

1. The ADR is present in the repository and marked Accepted.
2. The root "LICENSE" contains the official Apache-2.0 text.
3. The copyright holder is correctly identified for organization-owned software.
4. Eligible original source files carry appropriate license identification.
5. Third-party dependencies have a documented license review process.
6. Contribution licensing requirements are documented.
7. Educational content, assessment materials, and trademarks have separate governance boundaries.
8. License verification is incorporated into the repository's release process.

The acceptance of this ADR establishes the licensing decision. It does not mean that all implementation requirements have already been completed.

15. References

- "Apache License, Version 2.0" (https://www.apache.org/licenses/LICENSE-2.0)
- "Applying the Apache License, Version 2.0" (https://www.apache.org/legal/apply-license)
- "Apache Licensing and Distribution FAQ" (https://www.apache.org/foundation/license-faq)
- "SPDX License List" (https://spdx.org/licenses/)

---

16. Approval Record

Decision: Approved

Approved by: HETFS LTD

Approval date: 2026-12-26

Decision status: Accepted

Selected license: Apache License 2.0 ("Apache-2.0")

Copyright holder: HETFS LTD

This ADR is the authoritative record of EngHub's software licensing decision. Any future change to the default software license requires a new decision or a formally recorded superseding ADR.
