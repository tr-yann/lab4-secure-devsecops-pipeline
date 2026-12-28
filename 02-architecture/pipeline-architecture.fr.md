[Read in English](pipeline-architecture_en.md) | Version Française

# Architecture du pipeline

## Modèle opérationnel DevSecOps
Les contrôles de sécurité et de qualité s'exécutent dans GitHub Actions lors des pull requests et des pushes vers les branches de développement configurées. Ce dépôt démontre des validations et des tests de sécurité ; il ne publie pas d'image vers un registre de production et ne déploie pas d'application.

### 1. Contrôles du code source et des changements
- Utiliser les pull requests et la revue des changements avant leur fusion dans main.
- Les développeurs peuvent utiliser des hooks locaux de pré-commit pour obtenir un retour anticipé. Ces hooks restent indicatifs, sauf si une politique du dépôt les rend explicitement obligatoires.
- Gitleaks dispose de l'historique Git complet et recherche les secrets exposés. Tout identifiant détecté doit être considéré comme compromis, révoqué ou renouvelé, puis retiré de l'historique concerné lorsque cela est approprié.

### 2. Validations de sécurité et de qualité
Le dépôt dispose de deux workflows distincts :

**Pipeline DevSecOps sécurisé**
- **SAST (Semgrep) :** analyse le support de formation volontairement vulnérable, app.py. Le scan bloquant peut retourner des constats par conception ; une étape de vérification distincte confirme que les familles de règles introduites pour l'exercice sont toujours détectées. Il s'agit d'un test de sécurité négatif, et non d'un résultat SAST sans vulnérabilité sur le support.
- **Construction du conteneur :** construit l'application d'exécution sécurisée distincte depuis le répertoire d'implémentation.
- **Test de fonctionnement :** démarre l'image construite et vérifie son point de contrôle de santé.
- **Inspection de l'image :** vérifie l'absence des outils de build dans l'image finale.
- **Analyse du conteneur (Trivy) :** analyse l'image construite à la recherche de vulnérabilités configurées du système et des bibliothèques, selon les niveaux de gravité sélectionnés. Les résultats ne concernent que le tag ou digest de cette image et cette exécution d'analyse.

**Workflow de qualité du dépôt**
- Compile les sources Python et exécute les contrôles Ruff sélectionnés.
- Effectue une analyse de sécurité Bandit et pip-audit sur les dépendances déclarées.
- Valide les fichiers YAML et la syntaxe des scripts shell.
- Exécute les tests automatisés du dépôt.
- Vérifie le contenu Markdown, les liens locaux, les ancres de titres et les paires documentaires EN/FR.

### 3. Interprétation des fusions et des livraisons
Un workflow de qualité réussi indique que les contrôles configurés ont réussi pour le commit concerné. Il ne constitue ni une certification, ni un test d'intrusion, ni une garantie de sécurité de l'application. Le support volontairement vulnérable est exclu de l'image d'exécution déployable et ne doit jamais être exposé ni empaqueté pour la production.

Les workflows actuels ne créent pas de tickets Jira, n'appliquent pas une politique de fusion par niveau de gravité à tous les constats, ne signent pas les images conteneur avec Cosign et ne poussent pas les images vers un registre. Ces capacités ne doivent pas être revendiquées sans implémentation et vérification distinctes.

### 4. Exigences opérationnelles
Examiner les constats, approuver les dérogations avec un responsable et une date d'expiration, protéger les permissions CI et les secrets, et conserver les preuves d'analyse avec le SHA du commit, le digest de l'image, les versions des outils et les horodatages. Réévaluer le pipeline lorsque les dépendances, les scanners ou l'architecture applicative évoluent.
