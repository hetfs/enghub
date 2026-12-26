# Contributing to EngHub

EngHub is developed by HETFS LTD. Eligible software is licensed under [Apache-2.0](LICENSE) unless a file or component states otherwise.

Read the [Software Licensing and Dependency Policy](docs/architecture/software-licensing-and-dependency-policy.md) before contributing.

## 1. Contributor Responsibilities

By submitting a contribution, you certify that:

- You have the legal right to submit it under the applicable project license.
- You have identified all third-party material and verified that it may be used and distributed.
- You comply with the [Developer Certificate of Origin 1.1](https://developercertificate.org/) (DCO).

You retain copyright in your original contributions unless a separate written agreement says otherwise. No Contributor License Agreement (CLA) is required.

**Sponsored work:** Get authorization before submitting work owned or restricted by an employer or other organization. A DCO sign-off does not override employment, confidentiality, intellectual property or other contractual obligations.

## 2. Sign Your Commits

Every non-merge commit in a pull request needs a `Signed-off-by` trailer matching the author's or committer's identity.

```sh
git config user.name "Your Name"
git config user.email "you@example.com"
git commit -s -m "feat: add learning resource management"
```

To sign existing unpublished commits:

```sh
# Latest commit
git commit --amend -s

# All your commits since main
git rebase --signoff main
```

Do not sign off on behalf of another person. A sign-off is not a cryptographic signature. It is checked manually during review.

## 3. Third-Party Material

Verify the origin and permitted use of any third-party code, documentation or assets. Document:

- Name, version and source
- Copyright holder, if known
- License or usage terms
- Attribution, redistribution and other obligations

Third-party material keeps its original license. For dependencies, follow [Dependency Licensing](docs/architecture/software-licensing-and-dependency-policy.md#3-dependency-licensing).

## 4. Source-File Notices

Add copyright and SPDX notices to new original source files. See [Copyright and Source-File Notices](docs/architecture/software-licensing-and-dependency-policy.md#2-copyright-and-source-file-notices) for ownership rules and header examples.

## 5. Submit a Pull Request

Submit all contributions through GitHub pull requests. Before opening one:

- [ ] The change addresses the intended issue or requirement.
- [ ] The implementation is tested.
- [ ] Every non-merge commit is signed off.
- [ ] New source files have the correct notices.
- [ ] Third-party material and dependency changes are reviewed and documented.
- [ ] Relevant documentation is updated.
- [ ] Secrets, private information and unrelated generated files are removed.
- [ ] The description explains the changes and their impact.

Maintainers review correctness, maintainability, security, licensing and alignment with EngHub's architecture and standards. Automated checks do not replace this review.

## 6. Questions and Exceptions

If ownership, licensing, attribution or compatibility is unclear, the material must not be introduced or merged until an authorized HETFS LTD maintainer reviews it.

An exception must be documented with:

- The affected material or dependency
- Justification, scope and conditions
- The authorized maintainer's approval

An exception applies only to its stated scope. See [Exceptions](docs/architecture/software-licensing-and-dependency-policy.md#42-exceptions).

## Resources

- [EngHub Repository](https://github.com/hetfs/enghub)
- [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [SPDX License List](https://spdx.org/licenses/)
