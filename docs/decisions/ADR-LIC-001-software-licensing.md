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

The following require separate governance:

- Educational content and assessments
- Learner submissions and personal information
- Third-party datasets
- HETFS LTD and EngHub trademarks

## 2. Copyright and Source-File Notices

### 2.1 Ownership

- **HETFS LTD files:** Eligible original source files must identify HETFS LTD and the license.
- **Contributions:** Contributors retain copyright unless a separate written agreement says otherwise. Do not replace their notices. List multiple copyright holders where appropriate.
- **Third-party material:** Preserve original notices and attribution.

Do not add HETFS LTD or Apache-2.0 notices to:

- Third-party or copied source files
- Vendored dependencies
- Generated code with different ownership or licensing
- Separately licensed assets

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

Public availability, a registry listing or the absence of a prohibition does not grant permission.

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

**Copyleft licenses (MPL, EPL, LGPL, GPL, AGPL).** Document a compatibility review covering:

- License version and exceptions
- Modifications to the dependency
- Linking, embedding, dynamic loading or separate distribution
- Source code, notice and network-use obligations
- Compatibility with the planned deployment and distribution model

Do not merge an unapproved copyleft dependency.

**Restricted and proprietary licenses.** Before adoption, obtain approval and document the commercial and distribution rights.

**Unknown or conflicting licenses.** Block the dependency until resolved.

## 4. Review Records and Exceptions

### 4.1 Dependency Review Record

Retain each record with the dependency change or release evidence. Include:

- Package name and exact version
- Direct or transitive status
- Package source or registry
- Declared license, detected license and evidence where available
- Modification status
- Distribution and usage context
- Required notices and obligations
- Review outcome and reviewer

### 4.2 Exceptions

An authorized maintainer must approve each exception. Record:

- Package and version
- Rationale, scope and conditions
- Approval and review date

## 5. Pull Request and Release Checks

### 5.1 Pull Request Review

Maintainers must manually check:

- [ ] Ownership and provenance of new source files and assets
- [ ] Required source-file notices
- [ ] New, upgraded or replaced dependencies
- [ ] License compatibility and redistribution obligations
- [ ] Third-party notices and attribution
- [ ] DCO sign-off on every non-merge commit

### 5.2 Software Bill of Materials

Before a release, maintainers should generate and review an [SPDX](https://spdx.github.io/spdx-spec/) or [CycloneDX](https://cyclonedx.org/) SBOM, where the dependency inventory and release process support it.

Verify:

- Dependency names, versions and relationships
- License information and unresolved findings
- Required notices and attribution
- Documented exceptions

### 5.3 Future Tooling

Before enabling automated verification, agree on its scope, exclusions, exception format, maintenance burden and validation criteria.

Any tool, including [ORT](https://oss-review-toolkit.org/), must be:

- Validated against the project's manifests and lockfiles
- Configured with project-specific policy
- Reviewed for false positives, false negatives and unsupported ecosystems
- Shown to detect policy violations as intended

A successful default scan does not prove compliance.

## 6. License and Notice Distribution

- The root `LICENSE` file must contain the complete, unmodified Apache-2.0 text.
- Preserve third-party license texts, copyright notices and attribution.
- Add a root `NOTICE` file only when required by Apache-2.0 or to preserve attribution.
- `NOTICE` must not merely restate the license or add inconsistent restrictions.

## 7. Contributions

Every non-merge commit in a pull request must include a `Signed-off-by` trailer matching the author's or committer's identity, under [Developer Certificate of Origin 1.1](https://developercertificate.org/). No CLA is required at this stage.

See [Contributing to EngHub](../../CONTRIBUTING.md).

## 8. Governance

- HETFS LTD maintainers review dependency licensing and apply this policy.
- Changing the default license or contribution licensing mechanism requires a new or superseding ADR.
- Changes to classifications, review requirements or compliance tooling must be reflected here and reviewed by the responsible maintainers.

## References

- [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [Applying the Apache License](https://www.apache.org/legal/apply-license)
- [SPDX License List](https://spdx.org/licenses/)
- [SPDX Specifications](https://spdx.github.io/spdx-spec/)
- [CycloneDX](https://cyclonedx.org/)
- [Developer Certificate of Origin 1.1](https://developercertificate.org/)
- [OSS Review Toolkit](https://oss-review-toolkit.org/)
