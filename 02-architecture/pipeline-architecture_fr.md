[🇬🇧 Read in English](pipeline-architecture_en.md) | 🇫🇷 Version Française

# Architecture du Pipeline

## Le Workflow DevSecOps
Au lieu que la sécurité soit une barrière finale, elle est intégrée à chaque étape du pipeline GitHub Actions.

### 1. Pré-Commit (Local)
Les développeurs sont encouragés à utiliser des hooks de pré-commit pour scanner les secrets avant même de pousser le code.

### 2. Intégration Continue (Sur Pull Request)
Lorsqu'un développeur ouvre une Pull Request, les étapes automatisées suivantes s'exécutent :
- **Scan de Secrets (Gitleaks)** : Scanne tout l'historique des commits pour détecter les mots de passe ou clés API accidentellement commités.
- **SAST (Semgrep)** : Scanne le code source Python pour les failles de sécurité comme l'injection SQL ou le Cross Site Scripting (XSS).
- **Scan des Dépendances (Trivy)** : Scanne le fichier `requirements.txt` pour les vulnérabilités connues dans les bibliothèques tierces.
- **Scan des Conteneurs (Trivy)** : Construit l'image Docker et scanne le système d'exploitation de base et les couches applicatives pour les vulnérabilités.

### 3. Politique de Merge
Le pipeline applique les règles suivantes :
- **Bloquer le Merge** : Vulnérabilités critiques et élevées trouvées par SAST ou le scan de secrets.
- **Avertissement Seulement** : Vulnérabilités moyennes et faibles. Un ticket est automatiquement créé dans Jira pour le suivi.

### 4. Déploiement Continu (Sur Merge vers Main)
Si la Pull Request est fusionnée, le pipeline construit l'image Docker finale et la pousse vers le registre. Le pipeline signe également l'image en utilisant Cosign pour garantir son intégrité.

