[Lire en Français](pipeline-architecture_fr.md) | English Version

# Pipeline Architecture

## DevSecOps operating model
Security and quality checks run through GitHub Actions on pull requests and pushes to the protected development branches. This repository demonstrates validation and security testing; it does not publish an image to a production registry or deploy an application.

### 1. Source and change controls
- Use pull requests and review before merging changes to main.
- Developers may use local pre-commit hooks for earlier feedback. Local hooks are advisory unless separately enforced by repository policy.
- Gitleaks runs with full Git history available and checks for exposed secrets. Any detected credential must be treated as compromised, revoked or rotated, and removed from the relevant history where appropriate.

### 2. Security and quality validation
The repository has two distinct workflows:

**Secure DevSecOps Pipeline**
- **SAST (Semgrep):** Scans the intentionally vulnerable training fixture, app.py. The blocking scan is allowed to return findings by design; a separate verification step asserts that the seeded rule families are still detected. This is a negative security test, not a clean SAST result for the vulnerable fixture.
- **Container build:** Builds the separate secure runtime application from the implementation directory.
- **Runtime smoke test:** Starts the built image and checks its health endpoint.
- **Image inspection:** Checks that build tooling is absent from the final runtime image.
- **Container scanning (Trivy):** Scans the built image for configured OS and library vulnerabilities at the selected severity levels. Results apply only to that image digest/tag and scan run.

**Repository Quality Workflow**
- Compiles Python sources and runs selected Ruff checks.
- Runs Bandit security analysis and pip-audit against declared dependencies.
- Validates YAML and shell syntax.
- Runs the repository's automated tests.
- Checks Markdown content, local links, heading anchors and EN/FR document pairs.

### 3. Merge and release interpretation
A successful quality workflow indicates that its configured checks passed for the commit. It is not a certification, penetration test or guarantee that the application is secure. The intentionally vulnerable fixture is excluded from the deployable runtime image and must never be exposed or packaged for production.

The current workflows do not create Jira tickets, implement a severity-based merge policy for all findings, sign container images with Cosign or push images to a registry. Those capabilities must not be claimed unless separately implemented and verified.

### 4. Operational requirements
Review findings, approve exceptions with an owner and expiry, protect CI permissions and secrets, and retain scan evidence with the commit SHA, image digest, tool versions and timestamps. Reassess the pipeline when dependencies, scanners or application architecture change.
