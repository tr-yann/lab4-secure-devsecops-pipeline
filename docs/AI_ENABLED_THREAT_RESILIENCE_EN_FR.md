## English
Treat autonomous testing systems as high-speed security testers, not trusted authorities. Define authorised scope, rate limits, test accounts, data handling, safe windows and stop conditions. Never permit unscoped testing against third-party or production systems.

Add a threat-model checkpoint, security requirements, SAST/DAST/SCA, secret scanning, container/IaC scanning, SBOM generation, provenance/signature verification and release approval evidence. Track findings through owner, severity, exploitability, business impact, remediation and retest.

Preserve the intentionally vulnerable fixture used to demonstrate expected Semgrep detection. Keep vulnerable demonstration code out of the production runtime image; document that the expected-finding pipeline status is intentionally distinct from the repository quality workflow.

## Français
Considérer les outils de test autonomes comme des accélérateurs de tests, et non comme des autorités fiables. Définir le périmètre autorisé, les limites de débit, les comptes de test, le traitement des données, les fenêtres d'intervention et les conditions d'arrêt. Aucun test hors périmètre sur des systèmes tiers ou de production.

Ajouter une revue de modélisation des menaces, des exigences de sécurité, SAST/DAST/SCA, l'analyse des secrets, des conteneurs et de l'IaC, la génération du SBOM, la vérification de provenance et de signature, ainsi que les preuves d'approbation de mise en production.

Conserver le code volontairement vulnérable utilisé comme fixture Semgrep. Il ne doit pas entrer dans l'image d'exécution de production. Expliquer la différence entre le résultat attendu de détection et le workflow de qualité du dépôt.