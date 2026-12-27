# Contributing to EngHub

EngHub is developed by HETFS LTD. Software is licensed under [Apache-2.0](LICENSE) unless a file or component states otherwise ([ADR-LIC-001](docs/decisions/ADR-LIC-001-software-licensing.md)).

The repository is documentation-focused. Application implementation is not yet approved.

## Your Responsibilities

- Submit only work you have the right to contribute under the applicable license.
- Get authorization first for work owned or restricted by an employer or another organization.
- Do not breach confidentiality, intellectual property, employment or contractual obligations.
- Identify all third-party material.

You keep copyright unless a separate written agreement says otherwise. No Contributor License Agreement is required.

## Sign Your Commits

Every non-merge commit in a pull request needs a `Signed-off-by` trailer matching the author or committer. It certifies the [Developer Certificate of Origin 1.1](https://developercertificate.org/).

```sh
git config user.name "Your Name"
git config user.email "you@example.com"
git commit -s -m "docs: clarify contribution rules"
```

For your own unpublished commits:

```sh
git commit --amend -s          # latest commit
git rebase --signoff main      # all commits since main
```

Never sign off for another person. Sign-offs are checked manually.

## Third-Party Material

- Verify origin and permitted use before adding code, documentation, assets or dependencies.
- Record the details listed in the [Review Record](docs/architecture/software-licensing-and-dependency-policy.md#4-review-record).
- Keep original licenses and notices.
- Do not add material with missing, ambiguous or conflicting license information.

Exceptions need documented approval before adoption. See [Exceptions](docs/architecture/software-licensing-and-dependency-policy.md#5-exceptions) and [Responsibilities](docs/architecture/software-licensing-and-dependency-policy.md#6-responsibilities). Until reviewers are appointed, no one should be assumed to have approval authority.

## Source-File Notices

Add an SPDX identifier to new original source files, using the file's comment syntax:

`SPDX-License-Identifier: Apache-2.0`

See [Notices](docs/architecture/software-licensing-and-dependency-policy.md#7-notices).

## Before You Start

- Identify the requirement or documented issue.
- Check it belongs to the current milestone in the [Roadmap](docs/roadmap/README.md).
- Check that the related design and technology decisions are approved.
- Follow [Engineering Standards](docs/engineering/engineering-standards.md) and [Repository Structure and Tooling](docs/engineering/repository-structure-and-tooling.md).

## Pull Requests

Describe the purpose, changes, architecture impact, validation, risks and documentation updates.

- [ ] Addresses an approved requirement or documented issue
- [ ] Stays within milestone scope
- [ ] Applicable tests added and run
- [ ] Commits signed off
- [ ] Source notices added
- [ ] Third-party material and dependencies reviewed
- [ ] Documentation updated
- [ ] No secrets, private data or unrelated generated files

Maintainers review correctness, maintainability, security, privacy, licensing, architecture, tests, documentation and scope. Automated checks do not replace review, and documented checks may not be implemented yet.

## Questions

Raise an issue on [GitHub](https://github.com/hetfs/enghub). Start from the [Documentation Index](docs/README.md).
