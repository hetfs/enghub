# Software Licensing and Dependency Policy

This policy defines how EngHub identifies, reviews, licenses and distributes software and third-party dependencies. It implements [ADR-LIC-001: EngHub Software Licensing](../decisions/ADR-LIC-001-software-licensing.md).

**Default license:** [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) (`Apache-2.0`) for eligible EngHub software.

## Implementation Status

| Control | Status |
|---|---|
| Manual licensing review in pull requests | Required |
| Manual DCO check | In place |
| Automated source-file verification (REUSE) | Deferred |
| Automated DCO enforcement | Not configured |
| Automated dependency analysis | Not active in CI |
| OSS Review Toolkit (ORT) | Candidate, not validated |
| Automated SBOM generation and retention | Not implemented |

## 1. Scope

This policy applies to:

- Original application, backend and frontend code
- Internal libraries and reusable modules
- Build, test, deployment and automation code
- Direct and transitive dependencies
- Third-party software distributed with EngHub

Educational content, assessments, learner submissions, user-generated content, personal or protected data, third-party datasets and HETFS LTD or EngHub brand assets need separate governance. Legal, privacy and contractual obligations still apply to them.

## 2. Copyright and Source-File Notices

### 2.1 Ownership

- **HETFS LTD files:** Eligible original source files must identify HETFS LTD and the license.
- **Contributions:** Contributors retain copyright unless a separate written agreement says otherwise. Preserve their notices, including where there are multiple copyright holders.
- **Third-party material:** It keeps its original ownership and license. Preserve its notices, identifiers and attribution.

Do not add HETFS LTD or Apache-2.0 notices to third-party or copied files, vendored dependencies, separately licensed assets, or generated code with different ownership or licensing.

### 2.2 File Headers

Use the year of creation or modification and preserve valid historical notices. Use the comment syntax of the file format.

**Python and shell**

```python
# SPDX-FileCopyrightText: 2026 HETFS LTD
# SPDX-License-Identifier: Apache-2.0
```

**TypeScript and JavaScript**

```ts
// SPDX-FileCopyrightText: 2026 HETFS LTD
// SPDX-License-Identifier: Apache-2.0
```

**CSS**

```css
/* SPDX-FileCopyrightText: 2026 HETFS LTD */
/* SPDX-License-Identifier: Apache-2.0 */
```

These headers are not required in documentation or unrelated file types.

## 3. Dependency Licensing

Every direct and transitive dependency must have an identifiable license or a documented legal basis for use. Review it before adding, upgrading, replacing or redistributing it.

Public availability, registry publication or the absence of a prohibition does not grant permission.

### 3.1 License Classifications

| Classification | Examples | Default decision |
|---|---|---|
| Permissive | Apache-2.0, MIT, BSD-2-Clause, BSD-3-Clause, ISC, Zlib | Allowed after license and notice review |
| File-level or weak copyleft | MPL-2.0, EPL-2.0, LGPL | Compatibility and distribution review |
| Strong copyleft | GPL | Explicit legal and distribution review |
| Network copyleft | AGPL | Explicit approval required |
| Source-available or restricted | SSPL, BSL | Explicit approval required |
| Proprietary or commercial | Vendor terms | Explicit approval and documented rights |
| Unknown or unlicensed | `NOASSERTION`, `NONE`, missing or conflicting | Blocked pending investigation |

These are review defaults. Check the actual license text, version, exceptions, linking model, distribution model and applicable law. A scanner result alone is not approval.

### 3.2 Review Requirements

**Permissive licenses.** Verify that:

- The declared license matches the distributed package.
- Required notices and license texts are included.
- No incompatible additional terms apply.

**Copyleft licenses (MPL, EPL, LGPL, GPL, AGPL).** Document a review covering:

- License version and exceptions
- Modifications to the dependency
- Linking, embedding, dynamic loading or separate distribution
- Source code, notice and network-use obligations
- Compatibility with the planned deployment and distribution model

Do not merge an unapproved copyleft dependency.

**Restricted and proprietary licenses.** Before adoption, an authorized maintainer must obtain approval and document the usage, commercial and distribution rights.

**Unknown or conflicting licenses.** Block the dependency until the licensing terms are established.

## 4. Review Records and Exceptions

### 4.1 Dependency Review Record

Retain each record with the dependency change or release evidence. Include:

- Package name and exact version
- Direct or transitive status
- Package source or registry
- Declared license, detected license and evidence where available
- Modification status
- Usage and distribution context
- Required notices and obligations
- Review outcome and reviewer

Record and resolve any conflict between package metadata, source files and license documents before approval.

### 4.2 Exceptions

An authorized HETFS LTD maintainer must approve each exception. Record:

- Affected dependency, version or material
- Justification, scope, conditions and obligations
- Approver, approval date and review date

An exception applies only to its stated scope.

## 5. Pull Request and Release Checks

### 5.1 Pull Request Review

Maintainers must manually check:

- [ ] Ownership and provenance of new source files and assets
- [ ] Required source-file notices
- [ ] New, upgraded or replaced dependencies
- [ ] License compatibility and redistribution obligations
- [ ] Third-party notices and attribution
- [ ] DCO sign-off on every non-merge commit

### 5.2 Release Review

Dependency analysis is required for release review. Maintainers should also generate and review an [SPDX](https://spdx.github.io/spdx-spec/) or [CycloneDX](https://cyclonedx.org/) SBOM, where the dependency inventory and release process support it.

Verify:

- Dependency names, exact versions and relationships
- Inventory completeness
- License information and unresolved findings
- Required notices and attribution
- Approved exceptions and their conditions

### 5.3 Tooling Adoption

Any verification or analysis tool, including [ORT](https://oss-review-toolkit.org/), requires:

- Defined scope, coverage, exclusions and exception handling
- Project-specific policy configuration
- Validation against actual manifests and lockfiles
- Documented handling of unsupported ecosystems
- Review of false positives and false negatives
- Tests showing that policy violations are detected
- Assigned maintenance responsibilities

A successful default scan does not prove compliance.

## 6. License and Notice Distribution

- The root `LICENSE` file must contain the complete, unmodified Apache-2.0 text.
- Distributions must preserve third-party license texts, copyright notices and attribution.
- Add a root `NOTICE` file only when required by Apache-2.0 or to preserve attribution.
- `NOTICE` must not merely restate the license or add inconsistent restrictions.

## 7. Contributions

Contributions require [Developer Certificate of Origin 1.1](https://developercertificate.org/) sign-off. No CLA is currently required. See [Contributing to EngHub](../../CONTRIBUTING.md).

## 8. Governance

- HETFS LTD maintainers review licensing, approve exceptions and apply this policy.
- Changing the default license or contribution licensing mechanism requires a new or superseding ADR.
- Changes to classifications, review requirements or compliance tooling must be reflected here and reviewed by the responsible maintainers.

## 9. Unresolved

- Who qualifies as an authorized maintainer
- Who performs legal review for GPL dependencies

## References

- [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [Applying the Apache License](https://www.apache.org/legal/apply-license)
- [SPDX License List](https://spdx.org/licenses/)
- [SPDX Specifications](https://spdx.github.io/spdx-spec/)
- [CycloneDX](https://cyclonedx.org/)
- [Developer Certificate of Origin 1.1](https://developercertificate.org/)
- [OSS Review Toolkit](https://oss-review-toolkit.org/)
