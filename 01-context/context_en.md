[🇫🇷 Lire en Français](context_fr.md) | 🇬🇧 English Version

# Context: Secure DevSecOps Pipeline

## Business Problem
A mid sized SaaS company has experienced rapid growth. The engineering team deploys code multiple times a day. However, security is still treated as a final gate before release. This creates friction between the security team and the developers, and recently a critical secret was leaked to a public repository.

## Regulatory and Compliance Constraints
- **ISO 27001 Annex A.8.25 to A.8.28**: Secure development life cycle, application security requirements, and secure coding principles.
- **NIS2 Article 21**: Requires supply chain security and vulnerability handling.
- **DORA Article 9**: Requires protection and prevention in ICT systems, including software development.

## Success Criteria
1. **Continuous Scanning:** Every pull request is automatically scanned for Static Application Security Testing (SAST), dependency vulnerabilities, and hardcoded secrets.
2. **Container Security:** The built Docker image is scanned for known vulnerabilities before it is pushed to the registry.
3. **Developer Empathy:** The pipeline only blocks a merge for critical or high severity issues. Medium and low issues generate warnings.
4. **Speed:** The security steps add less than 3 minutes to the total pipeline execution time.

