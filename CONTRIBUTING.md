# Contributing to EngHub

Thank you for your interest in contributing to EngHub.

EngHub is developed by HETFS LTD and is distributed under the Apache License, Version 2.0, unless a component or file explicitly states otherwise.

Before contributing, review:

- [LICENSE](LICENSE)
- [DCO](DCO)
- [Software Licensing and Dependency Policy](docs/engineering/software-licensing-and-dependency-policy.md)

## 1. Contribution requirements

By submitting a contribution, you confirm that:

- You have the legal right to submit the contribution.
- You have identified any third-party code, assets, or materials included in it.
- You have not knowingly introduced materials whose licensing terms conflict with the project.
- You agree to license your contribution under Apache-2.0, subject to the applicable ownership and licensing rights.
- You comply with the Developer Certificate of Origin (DCO).

Contributors retain copyright in their original contributions. Submission does not automatically transfer copyright ownership to HETFS LTD.

## 2. Developer Certificate of Origin

EngHub uses **DCO version 1.1**. It does not require a Contributor License Agreement (CLA).

Every non-merge commit submitted through a pull request must include a valid `Signed-off-by` trailer matching the commit author's or committer's identity.

Use Git's `-s` option when creating commits:

```bash
git commit -s -m "feat: add learning resource management"
```

This adds a trailer similar to:

```text
Signed-off-by: Contributor Name <contributor@example.com>
```

The sign-off is a certification under the DCO. It is not a cryptographic signature. Configure Git with the identity you intend to use:

```bash
git config user.name "Your Name"
git config user.email "you@example.com"
```

For existing commits that have not been pushed, amend the latest commit with:

```bash
git commit --amend -s
```

For multiple unpublished commits, amend or recreate each affected commit so every non-merge commit has its own sign-off.

Do not add a sign-off on behalf of another person.

## 3. Organization-sponsored contributions

If you contribute code or other material as part of your employment or under an agreement with another organization, ensure that you have authorization to submit it under the project's licensing terms.

A DCO sign-off does not override an employer's intellectual property rights or other contractual obligations.

## 4. Third-party code and assets

Do not copy third-party code, documentation, images, datasets, fonts, or other assets into EngHub without verifying their origin and permitted use.

When introducing third-party material, provide:

- The material's name and version, where applicable.
- Its original source.
- Its copyright holder, if known.
- Its license identifier or documented usage terms.
- Any required attribution, notices, or redistribution conditions.

Follow the [Software Licensing and Dependency Policy](docs/engineering/software-licensing-and-dependency-policy.md) when adding or updating dependencies.

## 5. Source-file notices

Original EngHub source files must include appropriate copyright and SPDX license notices.

Use the following identifiers for HETFS LTD-owned source files:

```text
SPDX-FileCopyrightText: 2026 HETFS LTD
SPDX-License-Identifier: Apache-2.0
```

Do not replace existing contributor copyright notices. Do not apply HETFS LTD copyright notices to third-party or generated files without establishing the relevant rights.

## 6. Pull request checklist

Before opening a pull request, confirm that:

- [ ] The change has been tested appropriately.
- [ ] Every non-merge commit includes a valid DCO sign-off.
- [ ] New original source files contain the required SPDX notices.
- [ ] Third-party code and assets have documented provenance and licensing.
- [ ] Dependency changes comply with the dependency licensing policy.
- [ ] Documentation reflects any relevant behavior or policy changes.
- [ ] No secrets, credentials, private data, or unrelated generated files are included.

## 7. Questions and exceptions

If ownership, licensing, attribution, or compatibility is unclear, do not merge the affected material until a maintainer has reviewed it.

Exceptions must be documented and approved by an authorized HETFS LTD maintainer. An exception for one dependency or contribution does not establish a general policy exception.
