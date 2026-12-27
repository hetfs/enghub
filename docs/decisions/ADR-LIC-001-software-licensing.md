# ADR-LIC-001: EngHub Software Licensing

| Field | Value |
|---|---|
| Status | Accepted |
| Decision date | 2026-12-27 |
| Decision owner | HETFS LTD |

## 1. Context

EngHub needs a default license for original software, a way for contributors to certify their right to submit work, and separate treatment of third-party material.

## 2. Decision

| Subject | Outcome |
|---|---|
| Default license for eligible original software | Apache-2.0, unless a file or component carries an explicit approved notice |
| Contribution certification | Developer Certificate of Origin (DCO) 1.1 |
| Contributor License Agreement (CLA) | Not required |
| Contributor copyright | Retained unless a separate written agreement states otherwise |
| Third-party material | Keeps its own license, notices and obligations |
| Exceptions | Documented HETFS LTD approval before adoption |

Contributions are submitted under the applicable project license and DCO certification.

## 3. Scope

Applies to original software authored for and distributed as part of EngHub. It does not relicense:

- Third-party dependencies and vendored components.
- External documentation, datasets, fonts, images, icons and other assets.
- Generated material whose terms come from its inputs or tools.
- Components with an explicit approved license notice.
- Contributions under a separate written agreement.

Each item's license and notices must remain identifiable.

## 4. Requirements

### Contributions

- Every non-merge commit in a pull request has a `Signed-off-by` trailer matching the contributor, as defined in [CONTRIBUTING.md](../../CONTRIBUTING.md).
- A sign-off transfers no copyright, replaces no employment or confidentiality agreement, and grants no right to submit material the contributor lacks.

### Third-party material

- Review before adoption under the [Licensing and Dependency Policy](../architecture/software-licensing-and-dependency-policy.md).
- Missing, ambiguous, conflicting or incompatible license evidence blocks adoption.
- Restricted or copyleft dependencies needing legal review also need explicit approval first.

### Exceptions

Record the material and exact version, license evidence, use, reason, scope, obligations, safeguards, approver and approval date.

### Repository

- Root `LICENSE` contains the Apache License 2.0 text.
- `CONTRIBUTING.md` covers DCO sign-off, no CLA, contributor responsibilities and third-party material.

## 5. Consequences

- Contributors have a lightweight process with no CLA or copyright transfer.
- Maintainers must check provenance, licenses and DCO sign-offs manually until automation is approved.
- License scanning, policy enforcement, REUSE validation and SBOM generation are not implemented.

## 6. Alternatives

| Alternative | Outcome |
|---|---|
| Require a CLA | Not selected; adds an agreement and administration |
| Different default license | Not selected |
| Apply Apache-2.0 to all repository material | Rejected; would misstate third-party terms |

## 7. Change Control

A new or superseding ADR is required to change the default license, contribution certification, CLA requirement, copyright approach or exception authority.

This ADR appoints no maintainer or reviewer; appointments need a separate governance record.

## 8. References

- [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [Developer Certificate of Origin 1.1](https://developercertificate.org/)
