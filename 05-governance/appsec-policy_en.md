# Application Security Policy

## Purpose

This policy establishes the minimum security requirements for software changes built and released through the repository's CI/CD workflow. It is a training reference and must be adapted, approved and owned by the organisation using it.

## Scope

The policy applies to application source code, dependencies, container images, build workflows, release evidence and security exceptions maintained in this repository.

## Principles

1. Security checks run as part of the normal change and release process.
2. The secure application is the only application intended for the runtime image.
3. The deliberately vulnerable `app.py` file is a SAST training fixture. It must not be deployed, packaged into the runtime image or used with real data.
4. Findings are assessed according to severity, exploitability, exposure and business impact.
5. Exceptions are documented, time-limited, approved by an accountable owner and reviewed before expiry.
6. Build and scan evidence is retained with enough context to reproduce the result.

## Minimum release controls

- Peer review is required for application and workflow changes.
- Static analysis, dependency review and container scanning run in CI.
- High-risk findings block release unless a documented exception is approved under the organisation's risk process.
- The secure runtime image is built from the reviewed secure application and is smoke-tested before release.
- Secrets must be supplied through an approved secret-management mechanism; they must not be committed to source control or printed in workflow logs.
- The release record identifies the source commit, image reference, scan results and approver.

## Roles and accountability

| Role | Responsibility |
|---|---|
| Developer | Resolve findings and provide change evidence. |
| Application or service owner | Accept residual business risk and approve release decisions within delegated authority. |
| Security reviewer | Review security findings, exceptions and control effectiveness. |
| Platform or DevOps owner | Maintain workflow integrity, build provenance and access controls. |

## Exceptions

Each exception records the affected asset, finding, rationale, compensating controls, accountable approver, creation date and expiry date. An exception does not convert an unresolved finding into a successful security test.

## Review

Review this policy at least annually and after material changes to the application, delivery architecture, threat environment or regulatory obligations. The organisation's approved policies and contractual requirements take precedence over this training reference.
