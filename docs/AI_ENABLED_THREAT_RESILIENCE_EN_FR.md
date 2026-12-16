## English
Treat autonomous testing systems as high-speed security testers, not trusted authorities. Define authorised scope, rate limits, test accounts, data handling, safe windows and stop conditions. Never permit unscoped testing against third-party or production systems.

Add a threat-model checkpoint, security requirements, SAST/DAST/SCA, secret scanning, container/IaC scanning, SBOM generation, provenance/signature verification and release approval evidence. Track findings through owner, severity, exploitability, business impact, remediation and retest.

Preserve the intentionally vulnerable fixture used to demonstrate expected Semgrep detection. Keep vulnerable demonstration code out of the production runtime image; document that the expected-finding pipeline status is intentionally distinct from the repository quality workflow.

## Français
Considérer les outils de test autonomes comme des accélérateurs de tests, et non comme des autorités fiables. Définir le périmètre autorisé, les limites de débit, les comptes de test, le traitement des données, les fenêtres d'intervention et les conditions d'arrêt. Aucun test hors périmètre sur des systèmes tiers ou de production.

Ajouter une revue de modélisation des menaces, des exigences de sécurité, SAST/DAST/SCA, l'analyse des secrets, des conteneurs et de l'IaC, la génération du SBOM, la vérification de provenance et de signature, ainsi que les preuves d'approbation de mise en production.

Conserver le code volontairement vulnérable utilisé comme fixture Semgrep. Il ne doit pas entrer dans l'image d'exécution de production. Expliquer la différence entre le résultat attendu de détection et le workflow de qualité du dépôt.

## Secure release evidence | EN / FR

### English
Retain threat-model approval, scan versions, finding disposition, SBOM, build identity, artefact digest, provenance/signature verification and release approval. A finding may be waived only with documented owner, rationale, compensating control, expiry and retest. Keep the intentionally vulnerable Semgrep fixture isolated from the secure runtime artefact.

### Français
Conserver l'approbation du modèle de menace, les versions des scanners, le traitement des constats, le SBOM, l'identité du build, le digest de l'artefact, la vérification de provenance/signature et l'approbation de livraison. Toute dérogation doit avoir un responsable, une justification, une mesure compensatoire, une échéance et un contre-test. Isoler la fixture Semgrep volontairement vulnérable de l'artefact d'exécution sécurisé.

## Practical learning and validation | EN / FR

### English
Use [pwn.college](https://pwn.college/) as an optional hands-on learning resource for Linux, program security, system security, software exploitation and web security. Relevant practice can reinforce this lab's secure coding and testing objectives and complement Labs 8, 11 and 17. Keep practice within the platform's authorised environment. Do not copy challenge solutions into this repository or claim completion without personal completion evidence. This lab's CI tests remain the authoritative evidence for the implementation contained here.

### Français
Utiliser [pwn.college](https://pwn.college/) comme ressource facultative de formation pratique sur Linux, la sécurité des programmes et des systèmes, l'exploitation logicielle et la sécurité web. Ces exercices peuvent renforcer les objectifs de développement sécurisé et de test de ce laboratoire, ainsi que compléter les Labs 8, 11 et 17. Réaliser les exercices uniquement dans l'environnement autorisé de la plateforme. Ne pas copier les solutions dans ce dépôt ni déclarer un exercice terminé sans preuve de réalisation personnelle. Les tests CI de ce laboratoire restent les preuves de référence pour l'implémentation du dépôt.
