EngHub Repository Structure and Development Tooling

Document version: 1.1.0
Document status: Draft for review
Approval status: Pending
Document owner: EngHub Engineering Team
Document type: Repository and development environment specification
Repository: "hetfs/enghub"
Target path: "docs/engineering/repository-structure-and-tooling.md"
Last updated: 2026-12-27

---

1. Purpose

1.1 Objective

This document defines the repository organization, directory ownership, development tooling strategy, and repository-level automation requirements for EngHub.

It establishes a maintainable foundation for the approved monorepo strategy while preserving the modular monolith architecture and the project's milestone-based implementation process.

It defines:

- Repository organization and directory responsibilities.
- Application and shared-package boundaries.
- Documentation organization.
- Test organization principles.
- Repository configuration ownership.
- Local development environment expectations.
- Development and documentation tooling requirements.
- Continuous integration responsibilities.
- Repository security and maintenance expectations.

1.2 Scope

This document governs repository organization and development tooling.

It does not:

- Select or approve application technologies.
- Replace the Technology Stack decision register.
- Define application domain ownership.
- Replace Engineering Standards.
- Approve production infrastructure or deployment.
- Authorize implementation of future application capabilities.
- Approve a CI provider or documentation publishing platform.

Technology selections remain governed by "technology-stack.md". Engineering practices remain governed by "engineering-standards.md".

1.3 Current repository state

The repository is currently documentation-oriented.

The reviewed "main" branch does not contain an application source tree or GitHub Actions workflow directory. The proposed target structure in this document must not be interpreted as an assertion that those components already exist.

Repository changes must follow the approved milestone sequence.

2. Repository Design Principles

2.1 Monorepo

EngHub adopts a monorepo as its initial repository strategy.

The monorepo provides:

- One authoritative project history.
- Coordinated changes across application boundaries.
- Consistent repository governance.
- Centralized documentation and engineering standards.
- Shared quality gates.
- Traceability across architecture, implementation, and delivery.

A monorepo does not imply unrestricted dependencies or shared ownership of domain logic.

2.2 Architecture alignment

Repository organization must reflect the approved system architecture.

The backend must preserve modular domain ownership. The frontend must organize user-facing functionality around product capabilities.

Repository boundaries must not create artificial service boundaries or imply that every module requires independent deployment.

2.3 Explicit ownership

Every maintained directory must have a defined responsibility.

Avoid:

- Duplicate locations for the same resource type.
- Unrestricted shared directories.
- Unnecessary abstraction layers.
- Empty directories created for hypothetical future capabilities.
- Configuration files with overlapping ownership.

2.4 Progressive structure

Introduce directories when an approved implementation requirement needs them.

The repository should remain as small as practical during its foundational phase.

Future structure must be introduced through reviewed changes rather than speculative directory creation.

2.5 Reproducibility

Development and validation workflows must be documented and reproducible.

Required configuration should be version-controlled where appropriate. Local machine assumptions must not silently determine repository behavior.

3. Repository Organization

3.1 Current foundation

The current repository foundation includes project documentation and contribution guidance.

The existing documentation structure separates:

- Product documentation.
- Architecture documentation.
- Engineering documentation.
- Architecture Decision Records.
- Roadmap and milestone documentation.

The current foundation must remain usable without requiring application runtimes, database services, or production infrastructure.

3.2 Target repository structure

The following structure describes the intended direction as implementation progresses.

enghub/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
│
├── apps/
│   ├── web/
│   └── api/
│
├── packages/
│   └── contracts/
│
├── docs/
│   ├── product/
│   ├── architecture/
│   ├── engineering/
│   ├── decisions/
│   ├── roadmap/
│   └── README.md
│
├── infra/
├── scripts/
├── tools/
│
├── .editorconfig
├── .gitattributes
├── .gitignore
├── LICENSE
├── README.md
└── CONTRIBUTING.md

This is a target structure, not a requirement to create every directory immediately.

Only introduce a directory when its responsibility and implementation need are established.

3.3 Root directory responsibilities

Path| Responsibility
".github/"| Repository collaboration configuration and automation.
"apps/"| Deployable application components.
"packages/"| Intentionally shared packages and contracts.
"docs/"| Maintained project documentation.
"infra/"| Infrastructure definitions and deployment resources.
"scripts/"| Repository development and maintenance automation.
"tools/"| Repository-specific tooling and supporting configuration.
".editorconfig"| Cross-editor formatting defaults.
".gitattributes"| Git text and file-handling policies.
".gitignore"| Exclusion rules for local and generated files.
"README.md"| Project overview and contributor entry point.
"CONTRIBUTING.md"| Contribution requirements and workflow.

3.4 Directory introduction policy

A directory may be introduced when:

1. An approved requirement needs it.
2. Its ownership and purpose are documented.
3. Its contents have a clear lifecycle.
4. It does not duplicate an existing responsibility.
5. Its introduction does not violate the current milestone scope.

4. Application Boundaries

Application directories are part of the future implementation structure. Their introduction is governed by the approved technology stack, system architecture, and implementation milestones.

4.1 Frontend application

"apps/web/" owns the user-facing web application.

Its responsibilities include:

- Application routing.
- User interface composition.
- Responsive layouts.
- Shared interface components.
- Frontend application state.
- API communication.
- Accessibility and user interaction.
- User-facing loading and error states.

The frontend must not become the authoritative owner of business rules, domain data, or access-control decisions.

4.2 Frontend feature organization

Frontend functionality should be organized around product capabilities.

Potential feature areas include:

- Identity and account management.
- Organizations.
- Learning.
- Assessment.
- Credentials.
- Professional development.
- Community.
- Economic opportunities.
- Administration.

Only approved and actively implemented capabilities should be introduced.

Domain-specific behavior belongs within its owning feature. Shared components should contain reusable interface responsibilities rather than unrestricted business logic.

4.3 Backend application

"apps/api/" owns the backend application.

The backend must preserve the modular monolith architecture and domain ownership defined in the system architecture and domain model.

Potential logical module areas include:

- Identity.
- Organizations.
- Taxonomy.
- Education.
- Learning.
- Assessment.
- Credentials.
- Professional development.
- Economic participation.
- Community.
- Discovery.
- Notifications.
- Governance.
- Audit.
- Media.

These names describe architectural responsibilities. They do not require every domain to become a separate deployable service.

4.4 Backend module organization

A module may adopt an internal structure appropriate to its complexity.

For example:

modules/
└── learning/
    ├── domain/
    ├── application/
    ├── infrastructure/
    ├── api/
    ├── tests/
    └── apps.py

The structure is illustrative, not mandatory for every module.

Each module must preserve ownership of its:

- Domain concepts and invariants.
- Application use cases.
- Domain-specific validation.
- Persistence responsibilities.
- Public interfaces.
- Relevant tests.

4.5 Shared backend capabilities

Shared backend code must remain narrowly scoped.

It may contain technical capabilities that genuinely serve multiple modules, such as correlation identifiers, common error structures, and shared infrastructure adapters.

It must not become a central location for unrelated business rules or domain models.

5. Shared Packages and Contracts

5.1 Package responsibility

"packages/" contains resources intentionally shared across application boundaries.

Each shared package must have:

- A defined purpose.
- An identifiable owner.
- A documented public interface.
- An explicit dependency policy.
- Tests where applicable.
- A compatibility strategy appropriate to its consumers.

5.2 API contracts

"packages/contracts/" is the proposed location for shared API contract artifacts where cross-application reuse requires it.

Potential contents include:

packages/contracts/
├── openapi/
├── schemas/
└── README.md

The authoritative contract source must be explicitly identified.

Generated client types and SDKs must not become competing sources of truth.

5.3 Sharing policy

Do not create shared packages solely to eliminate small amounts of code duplication.

Shared packages should represent stable and meaningful reuse.

Each domain retains ownership of its business concepts and invariants. Cross-domain contracts expose only the information and operations required by their consumers.

6. Documentation Organization

6.1 Documentation authority

"docs/" is the authoritative location for maintained project documentation.

Its organization must remain consistent with the root README and documentation index.

6.2 Documentation responsibilities

Directory| Responsibility
"docs/product/"| Product vision, requirements, scope, user journeys, and success measures.
"docs/architecture/"| System architecture, domain model, integration boundaries, and architecture specifications.
"docs/engineering/"| Technology stack, engineering standards, repository structure, and engineering guidance.
"docs/decisions/"| Architecture Decision Records.
"docs/roadmap/"| Milestones, acceptance criteria, and delivery sequencing.

6.3 Architecture Decision Records

"docs/decisions/" contains individual Architecture Decision Records.

Use a consistent naming convention:

docs/decisions/
├── ADR-LIC-001-software-licensing.md
└── ADR-TECH-001-language-architecture.md

The examples illustrate the existing naming convention and known decision records. They do not authorize additional decisions or imply that a proposed record has been accepted.

An ADR must accurately represent its approval status.

6.4 Documentation navigation

"docs/README.md" provides the documentation index.

The root README should remain concise and direct contributors to the appropriate documentation.

Navigation pages must not become alternative sources of truth for requirements, architecture, or technology decisions.

6.5 Documentation platform

A dedicated documentation site may be introduced when it provides meaningful improvements to navigation, discoverability, and maintenance.

The publishing platform, hosting strategy, and build configuration remain subject to the Technology Stack decision process.

Docusaurus must not be treated as selected until its adoption is explicitly approved.

7. Test Organization

7.1 Test ownership

Tests should remain close to the implementation they protect while supporting application-level and cross-domain validation.

Each module is responsible for protecting its own domain invariants.

Cross-domain tests must validate public contracts and important workflows without depending unnecessarily on private implementation details.

7.2 Frontend tests

Frontend tests should distinguish between:

- Feature-level behavior.
- Shared component behavior.
- Application integration.
- End-to-end user workflows.

A possible future structure is:

apps/web/
├── src/
│   └── features/
│       └── learning/
│           └── tests/
└── tests/
    ├── integration/
    └── e2e/

7.3 Backend tests

Backend tests should distinguish between:

- Domain behavior.
- Application use cases.
- API behavior.
- Module integration.
- Cross-domain workflows.

A possible future structure is:

apps/api/
├── modules/
│   └── learning/
│       └── tests/
└── tests/
    ├── integration/
    ├── contracts/
    └── e2e/

Exact test naming and discovery conventions depend on the approved testing tools.

7.4 Test data

Test data must be:

- Reproducible.
- Explicit.
- Isolated.
- Safe to distribute.
- Independent of production personal data.

Production data must not be copied into development or test environments without an approved sanitization and data-handling process.

7.5 Test execution

Each implemented application must document commands for running:

- Its complete test suite.
- Individual module tests.
- Integration tests.
- Contract tests where applicable.
- End-to-end tests where applicable.

The commands must match the actual approved tooling and repository implementation.

8. Infrastructure and Deployment Resources

8.1 Infrastructure directory

"infra/" is the proposed location for infrastructure definitions and deployment resources.

A future structure may include:

infra/
├── environments/
├── modules/
├── containers/
└── README.md

Only introduce these subdirectories when an approved infrastructure implementation requires them.

8.2 Infrastructure ownership

Infrastructure configuration must remain separate from application domain logic.

Its responsibilities may include:

- Runtime resources.
- Network boundaries.
- Ingress and TLS.
- Storage resources.
- Database services.
- Application deployment.
- Secret references.
- Monitoring integration.
- Backup and recovery resources.

8.3 Environment separation

Development, testing, staging, and production environments must have explicit configuration boundaries.

Production credentials and secrets must never be committed to the repository.

8.4 Infrastructure tooling

Infrastructure provisioning and deployment tools remain governed by the Technology Stack decision register.

This document does not approve a specific infrastructure-as-code tool, container platform, hosting provider, or deployment mechanism.

Infrastructure architecture and operational requirements must be considered early, while implementation and provisioning remain tied to approved milestones and actual requirements.

9. Scripts and Repository Automation

9.1 Scripts directory

"scripts/" contains repository-level automation for development, validation, maintenance, and release activities.

Potential responsibilities include:

- Environment validation.
- Documentation checks.
- Test orchestration.
- Development setup.
- Repository maintenance.
- Release preparation.

9.2 Script requirements

Repository scripts must:

- Have a clear purpose.
- Validate prerequisites.
- Report meaningful failures.
- Avoid hidden destructive behavior.
- Support reproducible execution.
- Document required environment variables.
- Avoid embedding secrets.
- Return appropriate process exit statuses.

9.3 Setup behavior

Setup commands must be explicit about their effects.

They must not silently modify global developer configuration or install unapproved system software.

Required dependencies and supported versions must be documented.

9.4 Idempotency

Setup and maintenance scripts should be idempotent where practical.

Repeated execution must not produce unnecessary changes or damage an existing development environment.

10. Repository Configuration

10.1 EditorConfig

The root ".editorconfig" establishes shared editor behavior.

It should define:

- Character encoding.
- Line endings.
- Indentation.
- Trailing whitespace behavior.
- Final newline requirements.

Language-specific exceptions may be introduced when justified.

10.2 Git attributes

".gitattributes" defines consistent handling of text files, line endings, and binary resources.

10.3 Git ignore policy

".gitignore" must exclude local and generated resources, including:

- Environment-specific files.
- Local secrets.
- Virtual environments.
- Dependency caches.
- Build artifacts.
- Test caches.
- Temporary files.
- Local IDE state where appropriate.

Required source files, configuration, and reproducibility-related lockfiles must not be excluded.

10.4 Environment configuration

Applications should use explicit environment configuration for environment-specific settings.

Example files may document required variables without containing real credentials.

For example:

.env.example

Actual environment files must remain excluded from source control.

10.5 Configuration ownership

Every configuration file must have an identifiable responsibility and owner.

Where multiple configuration sources are necessary, their precedence must be documented.

Avoid maintaining the same setting in multiple files without a defined reason.

11. Development Tooling

11.1 Selection authority

The Technology Stack document is the authoritative register for technology selections.

This document defines repository tooling requirements and responsibilities. It must not create a second technology-selection register.

Engineering Standards govern implementation practices, testing expectations, security requirements, and quality gates.

11.2 Tooling requirements

The repository tooling strategy must address the following categories:

Category| Repository requirement
Editor configuration| Consistent formatting defaults.
Frontend formatting| Consistent frontend source formatting.
Frontend linting| Frontend code-quality validation.
Backend formatting| Consistent backend source formatting.
Backend linting| Backend code-quality validation.
Static analysis| Detection of defects and unsafe patterns.
Type checking| Validation of supported static types.
Unit testing| Validation of isolated behavior.
Integration testing| Validation of component interactions.
End-to-end testing| Validation of important user workflows.
Documentation linting| Markdown and prose validation.
Link checking| Detection of broken documentation links.
Dependency analysis| Identification of dependency risks.
Secret scanning| Detection of accidentally committed credentials.
CI automation| Execution of required repository quality gates.

Specific tools and versions must be recorded in the Technology Stack decision register when they constitute technology selections.

11.3 Documentation validation

The proposed documentation validation tools are:

- Vale for prose and style validation.
- "markdownlint-cli2" for Markdown linting.
- Link checking for internal and external documentation references.
- Docusaurus build validation if Docusaurus is approved as the documentation platform.

Tool configuration must follow the project's documentation conventions.

The presence of a tool in this proposal does not mean it has already been installed or integrated into CI.

11.4 Frontend tooling

Frontend tooling must be selected after the frontend framework and runtime decisions are resolved.

The evaluation must cover:

- Package management.
- Formatting.
- Linting.
- Type checking.
- Unit and component testing.
- Browser testing.
- Accessibility validation.
- Build verification.

11.5 Backend tooling

Backend tooling must be selected after the backend runtime and framework decisions are resolved.

The evaluation must cover:

- Runtime management.
- Dependency management.
- Formatting.
- Linting.
- Static analysis.
- Type checking.
- Unit and integration testing.
- Database migration validation.
- Security analysis.

11.6 Configuration ownership

Tool configuration should be maintained in the repository where practical.

Required validation must not depend on undocumented local machine settings.

A contributor must be able to reproduce the documented validation workflow using its stated prerequisites.

12. Local Development Environment

12.1 Development requirements

The project must provide documented local development instructions for the capabilities introduced by each implementation milestone.

As application development progresses, the environment may need to support:

- Application execution.
- Database connectivity.
- Test execution.
- API inspection.
- Frontend development.
- Documentation validation.
- Debugging.
- Dependency management.

12.2 Environment consistency

Development environments should minimize differences that cause inconsistent behavior.

Container-based development may be introduced when approved and when it provides a measurable benefit.

Containers must not be introduced solely for convention or appearance.

12.3 Operating system support

Supported developer operating systems must be documented after the relevant runtime and tooling compatibility has been evaluated.

Cross-platform development scripts should be preferred where practical.

12.4 Prerequisite documentation

Development documentation must identify applicable:

- Supported operating systems.
- Required runtimes.
- Required tools.
- Dependency installation procedures.
- Environment configuration.
- Database setup.
- Application startup.
- Test execution.
- Troubleshooting guidance.

12.5 Development data

Local development data must be synthetic or appropriately sanitized.

Development environments must not connect to production data by default.

13. Continuous Integration

13.1 Purpose

Continuous integration must provide repeatable validation before changes are accepted into protected branches.

The CI platform remains an open technology decision. GitHub Actions may be evaluated, but this document does not approve it.

13.2 Workflow organization

Once a CI platform is approved, repository automation should be organized around actual validation responsibilities.

Potential workflow responsibilities include:

- Documentation validation.
- Frontend validation.
- Backend validation.
- Security validation.
- Repository configuration validation.

Workflow files must not be created as empty placeholders.

13.3 Required validation responsibilities

The CI implementation should support applicable checks for:

1. Repository configuration.
2. Documentation linting.
3. Documentation link validation.
4. Frontend formatting and linting.
5. Backend formatting and linting.
6. Static analysis and type checking.
7. Unit tests.
8. Integration tests.
9. Build verification.
10. Dependency and security checks.
11. Database migration validation where applicable.

Only relevant checks should run for a change.

Documentation-only changes must not require application services or a database unless the documentation build explicitly depends on them.

13.4 Workflow security

CI automation must follow least-privilege principles.

Requirements include:

- Restricting workflow token permissions.
- Protecting secrets from untrusted pull-request code.
- Pinning third-party actions according to an approved policy.
- Avoiding production credentials in untrusted execution contexts.
- Reviewing workflow permission changes.
- Preserving useful execution logs without exposing sensitive information.

13.5 Failure behavior

Required checks must fail clearly when validation fails.

A successful pipeline must not conceal skipped, disabled, or incorrectly configured mandatory checks.

Exceptions must follow the approval and documentation requirements in Engineering Standards.

14. Dependency and Package Management

14.1 Dependency ownership

Each application and shared package must declare and manage its own dependencies.

Unnecessary cross-application dependency sharing must be avoided.

14.2 Reproducibility

Applications and packages must use lockfiles or equivalent mechanisms where supported to make dependency installation reproducible.

Lockfiles must be maintained according to the selected package manager.

14.3 Dependency updates

Dependency updates must be reviewed and tested.

Security updates must receive priority according to their risk.

14.4 Version compatibility

Supported runtime and dependency versions must be documented.

Major version changes require compatibility assessment and appropriate regression testing.

14.5 Dependency boundaries

Shared packages must not introduce circular dependencies between applications.

The repository dependency graph must remain understandable and enforceable.

Dependency licensing and distribution requirements are governed by the Software Licensing and Dependency Policy and its governing ADR.

15. Repository Security

15.1 Secret protection

The repository must not contain:

- API keys.
- Database credentials.
- Private signing keys.
- Production tokens.
- Personal access tokens.
- Private certificates.
- Unredacted production data.

15.2 Access control

Repository permissions must follow least privilege.

Branch protection and review requirements must be configured through the approved repository governance process.

15.3 Security validation

The repository should introduce suitable controls for:

- Secret detection.
- Dependency vulnerabilities.
- Static application security testing.
- Workflow security.
- Container image vulnerabilities when containers are used.

Specific tools and enforcement levels remain subject to the Technology Stack and Engineering Standards.

15.4 Secret exposure response

If a secret is committed accidentally, removing it from the latest commit is insufficient.

The credential must be revoked or rotated, and the incident must be handled through the applicable security process.

16. Repository Maintenance

16.1 Ownership

Maintained directories and repository-level automation must have identifiable owners.

16.2 Obsolete resources

Remove obsolete scripts, unused dependencies, duplicate configuration, and abandoned generated artifacts.

16.3 Documentation maintenance

Changes to directory organization, development commands, and tooling must be reflected in the relevant documentation.

16.4 Repository health

Review repository health periodically, including:

- Dependency freshness.
- Security findings.
- CI reliability.
- Documentation accuracy.
- Build reproducibility.
- Test reliability.
- Directory ownership.
- Repository size and generated artifacts.

16.5 Repository growth

Large assets, generated datasets, and binary artifacts must be evaluated before they are committed.

Use appropriate external storage or artifact management when repository history would otherwise become unnecessarily large.

17. Implementation Boundaries and Sequence

Repository implementation must follow the approved project milestones.

17.1 Milestone 04: Repository foundations

Milestone 04 covers repository-level foundations, including:

- Approved monorepo organization.
- Documentation organization.
- Root repository configuration.
- Contribution guidance.
- Repository ownership conventions.
- Development and maintenance expectations.

It does not authorize application scaffolding or production infrastructure implementation.

17.2 Milestone 05: Architecture validation

Milestone 05 validates architectural assumptions and foundational test requirements.

Repository tooling must support the approved validation approach without introducing unapproved application technologies.

17.3 Milestone 06: Application foundation

Application directories and their implementation tooling may be introduced when the relevant technology and architecture decisions are approved.

The initial implementation should establish a thin, testable end-to-end foundation rather than prematurely creating every planned capability.

17.4 Later milestones

Additional infrastructure, workflows, applications, packages, and automation must be introduced as approved requirements justify them.

Do not treat the target repository tree as permission to implement future milestone scope early.

18. Acceptance Criteria

This document supports Milestone 04 acceptance.

Repository organization

- [ ] The monorepo strategy is reflected in the repository.
- [ ] Root-level directory responsibilities are documented.
- [ ] Documentation ownership is consistent.
- [ ] Repository configuration ownership is clear.
- [ ] Future application and infrastructure boundaries are documented without premature implementation.
- [ ] No unnecessary empty directories are introduced.

Configuration and governance

- [ ] EditorConfig policy is established.
- [ ] Git attribute policy is established.
- [ ] Git ignore rules are reviewed.
- [ ] Contribution requirements are documented.
- [ ] Secret-handling expectations are defined.
- [ ] Repository changes follow the approved milestone boundaries.

Tooling and validation

- [ ] Tooling requirements are documented.
- [ ] Technology selections remain in the Technology Stack decision register.
- [ ] Documentation validation requirements are defined.
- [ ] Local development prerequisites are documented for the current milestone.
- [ ] Required validation commands are documented when implemented.
- [ ] CI responsibilities and security expectations are defined without assuming an unapproved provider.

Completion

- [ ] The approved repository foundation is implemented.
- [ ] Relevant documentation is consistent.
- [ ] Applicable repository checks pass.
- [ ] Outstanding decisions and risks are recorded.
- [ ] Implementation evidence is available for review.

19. Decision Ownership and Change Control

19.1 Technology decisions

The Technology Stack decision register is the sole authoritative register for technology selection status.

This document must not maintain a duplicate "REP-*" technology decision register.

19.2 Architecture decisions

Significant changes to application boundaries, module ownership, shared contracts, or integration architecture require review against the System Architecture and Domain Model.

Create or update an ADR when the change meets the project's architecture decision criteria.

19.3 Repository decisions

Repository layout and tooling changes must be reviewed for:

- Architecture alignment.
- Ownership clarity.
- Reproducibility.
- Security.
- Maintainability.
- Milestone compliance.

19.4 Open decisions

Open decisions must be recorded in their authoritative governing document.

Each decision requiring action must have an identified owner and a resolution path before approval.

This document does not create a second list of technology decisions.

20. References

- "Project README" (../../README.md)
- "Contribution Guidelines" (../../CONTRIBUTING.md)
- "Documentation Index" (../README.md)
- "System Architecture" (../architecture/system-architecture.md)
- "Domain Model" (../architecture/domain-model.md)
- "Technology Stack" (technology-stack.md)
- "Engineering Standards" (engineering-standards.md)
- "Architecture Validation and Foundational Tests" (architecture-validation-and-foundational-tests.md)
- "Software Licensing and Dependency Policy" (../architecture/software-licensing-and-dependency-policy.md)
- "Language Architecture ADR" (../decisions/ADR-TECH-001-language-architecture.md)

21. Document Control

Attribute| Value
Document owner| EngHub Engineering Team
Document status| Draft for review
Approval status| Pending
Document version| 1.1.0
Approval authority| Project owner
Last updated| 2026-12-27
Approval date| Pending

21.1 Change history

Version| Change
1.0.0| Initial repository structure and development tooling specification.
1.1.0| Narrowed scope to repository organization and tooling; clarified milestone boundaries; removed the duplicate repository technology decision register; aligned CI and tooling status with the Technology Stack.

---

End of document.
