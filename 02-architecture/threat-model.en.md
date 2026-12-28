[Lire en Français](threat-model_fr.md) | English Version

# Application Threat Model (STRIDE)

The STRIDE model is used to structure threat analysis before implementation. The model helps identify security properties at risk; it does not replace testing or design review.

## Application Overview
The sample application is a Python Flask API that handles user authentication and stores data in a database. It is deployed with Docker.

## STRIDE Analysis

### 1. Spoofing (Identity)
- **Threat:** An attacker uses stolen credentials to impersonate a legitimate user.
- **Mitigation:** Use an appropriate password-hashing function (such as bcrypt or Argon2id), protect authentication flows and require MFA where supported by the application and its identity provider.

### 2. Tampering (Data Integrity)
- **Threat:** An attacker modifies data in transit between the client and the API.
- **Mitigation:** Enforce HTTPS with current, supported TLS configurations and validate data at trust boundaries.

### 3. Repudiation (Accountability)
- **Threat:** A user denies performing an action because the system has no reliable audit trail.
- **Mitigation:** Implement structured JSON logging for authentication and data-modification events; protect logs against unauthorised alteration and restrict access.

### 4. Information Disclosure (Confidentiality)
- **Threat:** The application exposes sensitive data through error messages or logs.
- **Mitigation:** Disable debug mode outside development. Return generic error messages to users and store necessary diagnostic detail securely, with sensitive values redacted.

### 5. Denial of Service (Availability)
- **Threat:** An attacker floods the API with requests and exhausts available resources.
- **Mitigation:** Implement rate limits, request-size limits and appropriate resource controls on API endpoints.

### 6. Elevation of Privilege (Authorisation)
- **Threat:** A standard user gains administrative access because access controls are missing or incorrectly enforced.
- **Mitigation:** Implement and test server-side role-based access control (RBAC) on every protected endpoint.
