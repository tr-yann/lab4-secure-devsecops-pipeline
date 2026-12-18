[Lire en Français](retrospective_fr.md) | English Version

# Retrospective: Lab 4

## What Worked Well
- **Shift Left Security:** Integrating Gitleaks, Semgrep, and Trivy directly into the GitHub Actions pipeline proved that security can be automated without slowing down the developer workflow.
- **Developer Empathy:** By setting the pipeline to only block on Critical and High vulnerabilities, we ensure that developers are not frustrated by low-priority warnings.
- **Threat Modeling:** Writing the STRIDE threat model before coding the application forced me to think like an architect and identify risks early.

## What I Would Do Differently
- **Dependency Management:** While Trivy scans the Docker container, I would also add Dependabot to automatically create pull requests for outdated Python dependencies in `requirements.txt`.
- **Dynamic Testing:** SAST is great, but it misses runtime vulnerabilities. I would add a DAST tool like OWASP ZAP to scan the running application in a staging environment.

## Residual Risks
- The pipeline currently relies on GitHub hosted runners. For highly regulated environments, self hosted runners with strict network controls would be required.
- The sample application is intentionally vulnerable. In a real project, developers must be trained on secure coding practices to avoid writing these flaws in the first place.

## Evidence and interpretation note

The configured workflows demonstrate selected automated checks. The intentionally vulnerable fixture is expected to produce SAST findings; this is a negative test, not a clean SAST result. Do not claim that the pipeline blocks only Critical and High findings across all scanners unless a corresponding severity policy is implemented and verified.
