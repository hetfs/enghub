# Software Licensing and Dependency Policy

| Field | Value |
|---|---|
| Status | Draft for review; approval pending |
| Authority | HETFS LTD |
| Governing decision | [ADR-LIC-001](../decisions/ADR-LIC-001-software-licensing.md) |

## 1. Scope

Covers application, infrastructure, development, build, test and deployment dependencies, and third-party, vendored, modified or generated code. It does not replace license terms or legal requirements.

## 2. Rules

- Original contributions use Apache-2.0 unless an approved decision says otherwise.
- Review every dependency, including transitive ones, before adoption.
- Retain copyright notices, license texts and attribution.
- Record every approval and exception.
- Missing, ambiguous or conflicting license evidence, or unclear provenance, blocks adoption. No exception overrides this.

## 3. Classification and Approval

Classify using the license text of the exact version. Classification is not approval.

| Category | Examples | Required review | Approver |
|---|---|---|---|
| Permissive | Apache-2.0, MIT, BSD, ISC, Zlib, PostgreSQL, PSF-2.0 | Licensing | Authorized maintainer |
| File-level copyleft | MPL, EPL | Licensing, compatibility | Authorized maintainer |
| Copyleft | LGPL, GPL | Licensing and legal | HETFS LTD |
| Network copyleft | AGPL | Licensing and legal, including network obligations | HETFS LTD |
| Source-available | SSPL, Business Source License (BUSL) | Licensing and legal | HETFS LTD |
| Proprietary or commercial | Vendor terms | Licensing and legal | HETFS LTD |
| Unknown or conflicting | — | Blocked | None |

For dual-licensed dependencies, record the license chosen. Public source code is not necessarily open source.

## 4. Review Record

Record:

- Name, exact version, source and distribution channel.
- Direct or transitive.
- License identifier and evidence.
- Intended use, and whether modified or redistributed.
- Attribution, notice, source-disclosure and redistribution obligations.
- Outcome, reviewer, approver and date.

For copyleft, also record how it is linked or executed, which components it covers, and compatibility with the deployment model.

A version change requires checking that the license and obligations are unchanged.

## 5. Exceptions

Approved by HETFS LTD before adoption. Record the review fields plus reason, scope, safeguards and expiry or review date. An exception covers only its recorded version and scope.

## 6. Responsibilities

| Role | Responsibility | Appointee |
|---|---|---|
| Authorized maintainer | Enforce policy; approve within §3 | Unassigned |
| Licensing reviewer | Evidence, compatibility, obligations; escalate to legal | Unassigned |
| Legal reviewer (qualified) | Legal interpretation | Unassigned |
| HETFS LTD representative | Restricted approvals and exceptions | Unassigned |

Appointments record the person, authority and effective date. A maintainer cannot waive legal review or approve restricted licenses. Technical reviewers cannot substitute for legal review.

## 7. Notices

Original source files that support comments carry an SPDX identifier in the file's comment syntax:

`SPDX-License-Identifier: Apache-2.0`

Third-party files keep their original notices and license.

## 8. Contributions and Releases

- Contributors keep copyright and sign off under DCO 1.1. No CLA is required.
- A DCO sign-off is not a license review or a copyright transfer.
- Releases include license texts, copyright notices and third-party attribution.
- No release with unresolved obligations.

## 9. Verification

Review is manual, at dependency changes and before releases.

**Not implemented:** automated dependency analysis, REUSE validation and SBOM generation. Each needs a defined scope, configuration, validation cases, false-result handling, an owner and documented limits. Automation does not replace approval.

## 10. Open Decisions

- Whether tools that are never linked or distributed need a lighter review.
- How existing tooling is reviewed retrospectively.
- Licensing of educational content, data, fonts and media.
- Copyright notice wording in source files.

## 11. References

- [Contributing](../../CONTRIBUTING.md)
- [Engineering Standards](../engineering/engineering-standards.md)
- [Technology Stack](../engineering/technology-stack.md)
