# Software Licensing and Dependency Policy

## 1. Purpose

This document defines how EngHub identifies, licenses, reviews, and distributes software and third-party dependencies.

It implements the decisions recorded in [ADR-LIC-001: EngHub Software Licensing](../decisions/ADR-LIC-001-software-licensing.md).

The default license for eligible EngHub software is the Apache License, Version 2.0 (`Apache-2.0`).

## 2. Scope

This policy applies to:

- Original EngHub application source code.
- Backend and frontend software.
- Internal libraries and reusable modules.
- Build, test, deployment, and automation code.
- Direct and transitive software dependencies.
- Third-party software distributed with EngHub.

This policy does not establish licensing terms for educational content, assessments, learner submissions, personal information, third-party datasets, or HETFS LTD and EngHub trademarks. Those materials require separate governance.

## 3. Ownership and source-file notices

### 3.1. HETFS LTD-owned source files

Original source files owned by HETFS LTD must identify the copyright holder and license.

Use these SPDX identifiers:

```text
SPDX-FileCopyrightText: 2026 HETFS LTD
SPDX-License-Identifier: Apache-2.0
```

The copyright year must reflect the applicable year of creation or modification. Preserve valid historical copyright notices.

### 3.2. Contributor-owned files

Contributors retain copyright in their original contributions unless a separate written agreement establishes otherwise.

A contributor's copyright notice must not be replaced with a HETFS LTD notice merely because the contribution is included in EngHub.

The project may identify multiple copyright holders where appropriate.

### 3.3. Third-party and generated files

Do not apply HETFS LTD copyright or Apache-2.0 notices to:

- Third-party source files.
- Vendored dependencies.
- Generated code whose ownership or licensing is different.
- Files copied from external projects.
- Assets with separate licensing terms.

Preserve the original notices and required attribution for these materials.

### 3.4. File-header examples

Python:

```python
# SPDX-FileCopyrightText: 2026 HETFS LTD
# SPDX-License-Identifier: Apache-2.0
```

TypeScript and JavaScript:

```typescript
// SPDX-FileCopyrightText: 2026 HETFS LTD
// SPDX-License-Identifier: Apache-2.0
```

CSS:

```css
/* SPDX-FileCopyrightText: 2026 HETFS LTD */
/* SPDX-License-Identifier: Apache-2.0 */
```

Shell:

```bash
# SPDX-FileCopyrightText: 2026 HETFS LTD
# SPDX-License-Identifier: Apache-2.0
```

Use the comment syntax appropriate to the file format.

## 4. Dependency licensing policy

Every direct and transitive dependency must have an identifiable license or documented legal basis for use.

Review dependencies before adding, upgrading, replacing, or redistributing them.

### 4.1. License classifications

The following classifications define the project's default review requirements.

| Classification | Examples | Default decision |
| --- | --- | --- |
| Permissive | Apache-2.0, MIT, BSD-2-Clause, BSD-3-Clause, ISC, Zlib | Allowed after license and notice review |
| File-level or weak copyleft | MPL-2.0, EPL-2.0, LGPL variants | Requires compatibility and distribution review |
| Strong copyleft | GPL variants | Requires explicit legal and distribution review |
| Network copyleft | AGPL variants | Not approved by default; requires explicit approval |
| Source-available or restricted | SSPL, BSL variants | Not approved by default; requires explicit approval |
| Proprietary or commercial | Vendor-specific terms | Requires explicit approval and documented rights |
| Unknown or unlicensed | `NOASSERTION`, `NONE`, missing or conflicting metadata | Block pending investigation |

These classifications are review defaults, not a substitute for examining the actual license text, version, exceptions, linking model, distribution model, and applicable law.

A dependency must not be approved solely because a scanner reports a familiar SPDX identifier.

### 4.2. Permissive dependencies

Permissive dependencies may be accepted after maintainers verify:

- The declared license matches the distributed package.
- Required copyright and attribution notices are preserved.
- Required license text is included in distributions.
- The dependency does not introduce incompatible additional terms.

### 4.3. Copyleft dependencies

Dependencies under MPL, EPL, LGPL, GPL, or AGPL require a documented compatibility review.

The review must consider:

- The exact license version and any exceptions.
- Whether the dependency is modified.
- Whether it is linked, embedded, dynamically loaded, or distributed separately.
- Whether source code or notices must accompany distribution.
- Whether network-use obligations apply.
- Whether the planned deployment and distribution model is compatible.

Do not merge an unapproved copyleft dependency.

### 4.4. Restricted and proprietary dependencies

SSPL, BSL, proprietary, and other source-available or restricted licenses are not approved by default.

A maintainer must obtain the required approval and document the applicable commercial and distribution rights before adoption.

### 4.5. Unknown, missing, or conflicting licenses

A dependency with missing, unknown, ambiguous, or conflicting license information must be blocked pending investigation.

Do not infer permission from public availability, a package registry listing, or the absence of an explicit prohibition.

## 5. Dependency review records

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

## 6. Automated verification

EngHub uses automated checks to support licensing compliance.

### 6.1. Source-file verification

The repository checks tracked source files for:

- `SPDX-FileCopyrightText`.
- `SPDX-License-Identifier: Apache-2.0`.

Third-party and generated files must be excluded through an explicit, reviewable exception mechanism rather than silently misidentified as HETFS LTD-owned source.

### 6.2. Dependency analysis

EngHub uses the [OSS Review Toolkit (ORT)](https://oss-review-toolkit.org/) to:

- Identify supported package managers and dependencies.
- Analyze dependency metadata.
- Scan and identify license information.
- Evaluate configured policy rules.
- Generate software bills of materials (SBOMs) and reports.

ORT findings must be reviewed. A generated report is not, by itself, proof of legal compatibility.

The project must maintain an ORT configuration that implements the dependency classifications in this policy. Until that configuration is established and validated, maintainers must not interpret a successful default ORT run as proof that every dependency meets EngHub's policy.

### 6.3. Pull request enforcement

Pull requests must pass the source-file notice check and DCO verification.

When dependency manifests or lockfiles are present, dependency analysis must run. Policy violations must block the relevant check until resolved or covered by a documented and approved exception.

## 7. Software bills of materials

Before a release, maintainers must generate and review an SBOM for the distributed software.

The project should produce:

- SPDX SBOM.
- CycloneDX SBOM.

The release review must verify dependency identity, versions, license information, and required notices.

SBOMs and dependency reports should be retained as release artifacts.

## 8. License and notice distribution

The root `LICENSE` file must contain the complete, unmodified Apache License, Version 2.0 text.

Preserve third-party license texts, copyright notices, and attributions as required by their licenses.

A root `NOTICE` file must be added when required by Apache-2.0 or when project distributions need to preserve applicable attribution information.

Do not create a `NOTICE` file merely to restate the project's license or introduce restrictions inconsistent with Apache-2.0.

## 9. Contribution requirements

EngHub uses Developer Certificate of Origin version 1.1.

Every non-merge commit submitted through a pull request must include a valid `Signed-off-by` trailer.

The project does not require a CLA at this stage.

See:

- [DCO](../../DCO)
- [Contributing](../../CONTRIBUTING.md)

## 10. Governance and exceptions

HETFS LTD maintainers are responsible for reviewing dependency licensing and enforcing this policy.

An exception must be explicit, documented, scoped to the relevant package and version, and approved by an authorized maintainer.

A material change to the default license policy requires a new or superseding architecture decision record.

## 11. References

- [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [SPDX License List](https://spdx.org/licenses/)
- [SPDX specifications](https://spdx.github.io/spdx-spec/)
- [OSS Review Toolkit](https://oss-review-toolkit.org/)
- [Developer Certificate of Origin](https://developercertificate.org/)
