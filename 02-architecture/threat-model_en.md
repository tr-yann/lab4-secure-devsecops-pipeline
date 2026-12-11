[🇫🇷 Lire en Français](threat-model_fr.md) | 🇬🇧 English Version

# Application Threat Model (STRIDE)

Before writing any code, we must understand the threats against the application. We use the STRIDE methodology from Microsoft to categorize threats.

## Application Overview
The sample application is a simple Python Flask API that handles user authentication and stores data in a database. It is deployed via Docker.

## STRIDE Analysis

### 1. Spoofing (Identity)
- **Threat**: An attacker uses stolen credentials to impersonate a legitimate user.
- **Mitigation**: Enforce strong password hashing (bcrypt) and multi-factor authentication (MFA) in the application logic.

### 2. Tampering (Data Integrity)
- **Threat**: An attacker modifies data in transit between the client and the API.
- **Mitigation**: Enforce HTTPS/TLS 1.3 for all communications.

### 3. Repudiation (Non-repudiation)
- **Threat**: A user denies performing a malicious action because there is no audit trail.
- **Mitigation**: put in place structured JSON logging for all authentication and data modification events.

### 4. Information Disclosure (Confidentiality)
- **Threat**: The application leaks sensitive data in error messages or logs.
- **Mitigation**: Disable debug mode in production. Use generic error messages for users and log the detailed stack trace internally.

### 5. Denial of Service (Availability)
- **Threat**: An attacker floods the API with requests to exhaust resources.
- **Mitigation**: put in place rate limiting on the API endpoints.

### 6. Elevation of Privilege (Authorization)
- **Threat**: A standard user gains administrative access due to broken access controls.
- **Mitigation**: put in place strict Role Based Access Control (RBAC) checks on every endpoint.

