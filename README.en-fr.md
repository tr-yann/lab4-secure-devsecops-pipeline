# Lab 4: Secure DevSecOps Pipeline

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
A product engineering team ships software rapidly, but security reviews are manual and happen right before release. This causes delays and missed vulnerabilities. Leadership wants security integrated directly into the CI/CD pipeline without slowing down developer velocity.

## Key Features
- **Automated Security Gates:** GitHub Actions pipeline that automatically scans code, dependencies, and containers on every pull request.
- **Threat Modeling:** A STRIDE-based threat model for a sample application to identify risks before code is written.
- **Policy as Code:** Clear rules on which security findings block a merge and which only generate a warning.
- **Metrics:** Suggested measures include pipeline duration, finding disposition, remediation lead time and the proportion of findings resolved before release. These require repeatable measurement; this repository does not claim measured delivery-time or vulnerability-reduction outcomes.

## Deliberate negative security test

The vulnerable app.py is a seeded SAST training fixture and must never be deployed. The secure_app.py companion is the only application copied into the runtime container. The secure-pipeline workflow intentionally retains the blocking Semgrep finding, verifies the expected rule IDs, and then builds, smoke-tests and scans the secure image. See [English](03-implementation/SECURITY-NOTES.en.md) | [Français](03-implementation/SECURITY-NOTES.fr.md) for the distinction and evidence.

## Repository Structure
- `01-context/`: Business problem and scope.
- `02-architecture/`: Threat model and pipeline architecture diagrams.
- `03-implementation/`: GitHub Actions workflow, sample app, and Dockerfile.
- `04-operations/`: Metrics and developer guidance.
- `05-governance/`: Secure SDLC policy.

## Additional language resource / Ressource linguistique complémentaire

- [Security demonstration notes (EN)]([English](03-implementation/SECURITY-NOTES.en.md) | [Français](03-implementation/SECURITY-NOTES.fr.md))
- [Notes sur la démonstration de sécurité (FR)](03-implementation/SECURITY-NOTES.fr.md)

## Governance and operating documents / Documents de gouvernance et d'exploitation

- [Pipeline metrics (EN)](04-operations/metrics.en.md)
- [Métriques du pipeline (FR)](04-operations/metrics.fr.md)
- [Application security policy (EN)](05-governance/appsec-policy.en.md)
- [Politique de sécurité applicative (FR)](05-governance/appsec-policy.fr.md)


---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

<a id="french-version"></a>
# Lab 4 : Pipeline DevSecOps Sécurisé

## Le Problème Métier
Une équipe d'ingénierie produit livre des logiciels rapidement, mais les revues de sécurité sont manuelles et ont lieu juste avant la sortie. Cela provoque des retards et des vulnérabilités manquées. La direction veut intégrer la sécurité directement dans le pipeline CI/CD sans ralentir la vélocité des développeurs.

## Fonctionnalités Clés
- **Barrières de Sécurité Automatisées :** Pipeline GitHub Actions qui scanne automatiquement le code, les dépendances et les conteneurs à chaque pull request.
- **Modélisation des Menaces :** Un modèle de menace basé sur STRIDE pour une application d'exemple afin d'identifier les risques avant l'écriture du code.
- **Politique as Code :** Des règles claires sur les résultats de sécurité qui bloquent un merge et ceux qui ne génèrent qu'un avertissement.
- **Métriques :** Les mesures proposées comprennent la durée du pipeline, le traitement des constats, le délai de correction et la proportion de constats résolus avant livraison. Elles nécessitent des mesures reproductibles ; ce dépôt ne revendique aucun résultat mesuré sur les délais de livraison ou la réduction des vulnérabilités.

## Test de sécurité négatif intentionnel

Le fichier app.py contient volontairement des faiblesses destinées à l'exercice SAST et ne doit jamais être déployé. L'application secure_app.py est le seul code copié dans le conteneur d'exécution. Le workflow secure-pipeline conserve volontairement l'échec bloquant de Semgrep, vérifie les identifiants de règles attendus, puis construit, teste et analyse l'image sécurisée. Voir 03-implementation/SECURITY-NOTES.fr.md pour la distinction et les preuves.

## Structure du Répertoire
- `01-context/` : Problème métier et périmètre.
- `02-architecture/` : Modèle de menace et diagrammes d'architecture du pipeline.
- `03-implementation/` : Workflow GitHub Actions, application d'exemple et Dockerfile.
- `04-operations/` : Métriques et conseils aux développeurs.
- `05-governance/` : Politique de SDLC sécurisé.

</details>

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE.en-fr.md)


## Scenario status / Statut du scénario

The product team and delivery scenario are illustrative. The application and security findings are training fixtures; they do not represent a production service or a real organisation's development process.

L’équipe produit et le scénario de livraison sont illustratifs. L’application et les constats de sécurité sont des éléments pédagogiques ; ils ne représentent ni un service de production ni le processus de développement d’une organisation réelle.
