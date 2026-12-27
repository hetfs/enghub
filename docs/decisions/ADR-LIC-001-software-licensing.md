ADR-LIC-001: EngHub Software Licensing

Attribute| Value
Status| Accepted
Decision date| 2026-12-27
Decision owner| HETFS LTD
Project| EngHub
Decision category| Software licensing and contribution governance

---

1. Context

EngHub is developed as a software platform by HETFS LTD. The project needs a clear default license for original project software, a contribution model that establishes contributors' rights to submit their work, and rules for handling third-party materials.

The project must distinguish its own licensing decision from the separate license terms that apply to third-party dependencies, assets, documentation, and other materials.

2. Decision

EngHub adopts Apache License 2.0 (Apache-2.0) as the default license for original project software, subject to any explicit license notice that applies to a particular file or component.

The project adopts Developer Certificate of Origin 1.1 (DCO 1.1) as its contribution certification mechanism. A Contributor License Agreement (CLA) is not required under this decision.

Contributors retain copyright in their original contributions unless a separate written agreement states otherwise. Contributions are submitted under the applicable project license and the contributor's DCO certification.

Decision| Outcome
Default license for eligible original project software| Apache-2.0
Contribution certification| DCO 1.1
Contributor License Agreement| Not required
Contributor copyright| Retained by the contributor unless a separate written agreement states otherwise
Third-party materials| Retain their applicable licenses, notices, and obligations
Licensing exceptions| Require documented approval by HETFS LTD before adoption

3. Scope

This decision applies to original software authored for and distributed as part of EngHub, including source code and project-owned software components.

It does not automatically relicense or override:

- Third-party dependencies and vendored components.
- External documentation, datasets, fonts, images, icons, or other assets.
- Generated materials whose licensing terms are determined by their source inputs or tools.
- Components carrying an explicit, approved license notice.
- Contributions governed by a separate written agreement.

The applicable license and required notices must remain identifiable for each such item.

4. Contribution Model

Contributors must certify their right to submit each contribution under DCO 1.1.

Every non-merge commit submitted in a pull request must include a "Signed-off-by" trailer matching the contributor's identity, as defined in "CONTRIBUTING.md".

A DCO sign-off records the contributor's certification. It does not transfer copyright, replace an applicable employment or confidentiality agreement, or authorize submission of material the contributor does not have the right to contribute.

A CLA is not required under this decision. Any future change to the contribution model requires a reviewed and recorded decision before it is applied.

5. Third-Party Materials and Dependencies

Third-party materials retain their original license terms and required notices. They must not be represented as Apache-2.0 merely because Apache-2.0 is EngHub's default project license.

Before adoption, dependencies and other third-party materials must undergo the review required by the Software Licensing and Dependency Policy.

Missing, ambiguous, conflicting, or incompatible licensing evidence blocks adoption until the issue is resolved. Restricted or copyleft dependencies requiring legal review must not be adopted before the required review and explicit approval.

6. Governance and Exceptions

HETFS LTD retains final authority over changes to this project-level licensing decision and approval of licensing exceptions.

An exception must be documented before the affected material is introduced. It must identify the material and exact version, license evidence, intended use, reason, scope, obligations, safeguards, approver, and approval date.

This ADR does not appoint an authorized maintainer, licensing reviewer, or legal reviewer. Those appointments must be made through a separate authoritative governance record.

7. Consequences

7.1 Positive Consequences

- Original EngHub software has a clear default license.
- Contributors have a defined certification process.
- The project does not require a CLA under the current contribution model.
- Contributor copyright is not transferred by the DCO sign-off.
- Third-party licensing obligations remain visible and independently reviewable.

7.2 Constraints and Trade-offs

- Maintainers must verify the provenance and license of third-party materials.
- Dependency and distribution reviews require ongoing maintenance.
- DCO sign-offs must be checked during contribution review until an approved verification mechanism is implemented.
- Exceptions and changes to the licensing model require explicit governance.

8. Implementation and Compliance

The root "LICENSE" file must contain the Apache License 2.0 text.

"CONTRIBUTING.md" must describe the DCO 1.1 sign-off requirement, the absence of a CLA requirement, contributor responsibilities, and third-party material expectations.

The Software Licensing and Dependency Policy defines the operational review requirements. That policy remains subject to its own approval process and must be consistent with this ADR.

The existence of this ADR does not establish that automated license scanning, dependency policy enforcement, REUSE validation, or Software Bill of Materials generation has been implemented.

9. Alternatives Considered

9.1 Require a Contributor License Agreement

Status: Not selected.

A CLA would add a separate agreement and administrative process. The project adopts DCO 1.1 for contribution certification and does not require a CLA under the current model.

9.2 Use a Different Default License

Status: Not selected.

Apache-2.0 is selected as the default license for eligible original project software. A change requires a new reviewed decision and assessment of its effect on existing contributions and distribution.

9.3 Apply the Project License to All Repository Materials

Status: Rejected.

Third-party code, assets, documentation, and dependencies may carry independent license terms. The project license must not overwrite or misrepresent those terms.

10. Change Control

Changes to the default project license, contribution certification model, CLA requirement, contributor copyright approach, or authority for licensing exceptions require a new or superseding ADR.

Operational dependency review procedures belong in the Software Licensing and Dependency Policy. Changes to that policy must remain consistent with this decision.

11. References

- "Apache License 2.0" (https://www.apache.org/licenses/LICENSE-2.0)
- "Developer Certificate of Origin 1.1" (https://developercertificate.org/)
- "Software Licensing and Dependency Policy" (../architecture/software-licensing-and-dependency-policy.md)
- "Contributing" (../../CONTRIBUTING.md)
- "Project README" (../../README.md)

---

12. Approval Record

Attribute| Value
Decision| Accepted
Decision owner| HETFS LTD
Decision date| 2026-12-27
Default license| Apache-2.0 for eligible original project software
Contribution certification| DCO 1.1
CLA| Not required
Third-party licensing| Governed by each material's applicable terms and the project policy

This ADR is the authoritative record of EngHub's project-level software licensing and contribution model.
