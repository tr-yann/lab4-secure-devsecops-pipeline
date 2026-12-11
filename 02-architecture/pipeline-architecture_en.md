[🇫🇷 Lire en Français](pipeline-architecture_fr.md) | 🇬🇧 English Version

# Pipeline Architecture

## The DevSecOps Workflow
Instead of security being a final gate, it is integrated into every step of the GitHub Actions pipeline.

### 1. Pre-Commit (Local)
Developers are encouraged to use pre-commit hooks to scan for secrets before they even push code.

### 2. Continuous Integration (On Pull Request)
When a developer opens a Pull Request, the following automated steps run:
- **Secret Scanning (Gitleaks)**: Scans the entire commit history for accidentally committed passwords or API keys.
- **SAST (Semgrep)**: Scans the Python source code for security flaws like SQL injection or Cross Site Scripting (XSS).
- **Dependency Scanning (Trivy)**: Scans the `requirements.txt` file for known vulnerabilities in third party libraries.
- **Container Scanning (Trivy)**: Builds the Docker image and scans the base OS and application layers for vulnerabilities.

### 3. Merge Policy
The pipeline enforces the following rules:
- **Block Merge**: Critical and High vulnerabilities found by SAST or Secret Scanning.
- **Warn Only**: Medium and Low vulnerabilities. A ticket is automatically created in Jira for tracking.

### 4. Continuous Deployment (On Merge to Main)
If the Pull Request is merged, the pipeline builds the final Docker image and pushes it to the registry. The pipeline also signs the image using Cosign to guarantee its integrity.

