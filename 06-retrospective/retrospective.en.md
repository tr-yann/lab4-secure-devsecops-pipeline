[Lire en Français](retrospective_fr.md) | English Version

# Retrospective: Lab 4

## What Worked Well
- **Shift-left control design:** The workflow places selected secret, static-analysis and container checks in the CI pipeline. This demonstrates where automated checks can be placed; no pipeline-overhead or developer-velocity measurement is claimed.
- **Negative-test behaviour:** The intentionally vulnerable fixture is expected to trigger the configured Semgrep findings. The workflow verifies the expected rule identifiers and then builds, smoke-tests and scans the secure image. This is a deliberately scoped training gate, not a universal Critical/High severity policy across all scanners.
- **Threat Modeling:** Writing the STRIDE threat model before coding the application forced me to think like an architect and identify risks early.

## What I Would Do Differently
- **Dependency Management:** While Trivy scans the Docker container, I would also add Dependabot to automatically create pull requests for outdated Python dependencies in `requirements.txt`.
- **Dynamic Testing:** SAST is great, but it misses runtime vulnerabilities. I would add a DAST tool like OWASP ZAP to scan the running application in a staging environment.

## Residual Risks
- The pipeline currently relies on GitHub hosted runners. For highly regulated environments, self hosted runners with strict network controls would be required.
- The sample application is intentionally vulnerable. In a real project, developers must be trained on secure coding practices to avoid writing these flaws in the first place.

## Evidence and interpretation note

The configured workflows demonstrate selected automated checks. The intentionally vulnerable fixture is expected to produce SAST findings; this is a negative test, not a clean SAST result. Do not claim that the pipeline blocks only Critical and High findings across all scanners unless a corresponding severity policy is implemented and verified.
