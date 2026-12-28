[Lire en Français](context_fr.md) | English Version

# Context: Secure DevSecOps Pipeline

## Business Problem
A growing SaaS provider releases software several times a day. Security is still treated as a final gate, creating friction between security and engineering teams. A recent exposure of a sensitive secret in a public repository has made the need for repeatable controls clear.

## Regulatory and Compliance Context
- **ISO/IEC 27001:2022 Annex A.8.25-A.8.28:** Secure development life cycle, application security requirements, secure system architecture and engineering, and secure coding.
- **NIS2 Article 21:** Where the provider is in scope, the risk-management measures include supply-chain security and secure acquisition, development and maintenance, including vulnerability handling and disclosure.
- **DORA:** Applies directly to financial entities within its scope, not automatically to every SaaS provider. Where this company supplies ICT services to DORA-regulated customers, relevant DORA third-party risk, contractual, audit and assurance requirements may flow through customer relationships. DORA Article 9 is relevant to the financial entity's own protection and prevention controls.

## Success Criteria
1. **Continuous Scanning:** Every pull request is scanned for SAST findings, dependency vulnerabilities and exposed secrets.
2. **Container Security:** The Docker image is scanned before publication to a registry.
3. **Risk-Based Gates:** The pipeline blocks merges according to explicit severity thresholds and verified policy rules; lower-severity findings remain visible for triage and remediation.
4. **Performance:** Measure pipeline duration and document the observed overhead against the target of less than three minutes.

The lab demonstrates a training pipeline. It does not claim that a real SaaS provider is automatically subject to DORA or that every finding is safe to defer.
