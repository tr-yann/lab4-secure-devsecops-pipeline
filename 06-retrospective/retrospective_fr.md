[Read in English](retrospective_en.md) | Version Française

# Retour d'Expérience : Lab 4

## Ce qui a bien fonctionné
- **Sécurité Shift Left :** L'intégration de Gitleaks, Semgrep et Trivy directement dans le pipeline GitHub Actions a prouvé que la sécurité peut être automatisée sans ralentir le workflow des développeurs.
- **Empathie pour les Développeurs :** En configurant le pipeline pour ne bloquer que les vulnérabilités critiques et élevées, nous nous assurons que les développeurs ne sont pas frustrés par des avertissements de faible priorité.
- **Modélisation des Menaces :** Rédiger le modèle de menace STRIDE avant de coder l'application m'a forcé à penser comme un architecte et à identifier les risques tôt.

## Ce que je ferais différemment
- **Gestion des Dépendances :** Bien que Trivy scanne le conteneur Docker, j'ajouterais également Dependabot pour créer automatiquement des pull requests pour les dépendances Python obsolètes dans `requirements.txt`.
- **Tests Dynamiques :** Le SAST est excellent, mais il manque les vulnérabilités d'exécution. J'ajouterais un outil DAST comme OWASP ZAP pour scanner l'application en cours d'exécution dans un environnement de staging.

## Risques Résiduels
- Le pipeline s'appuie actuellement sur des runners hébergés par GitHub. Pour les environnements hautement réglementés, des runners auto-hébergés avec des contrôles réseau stricts seraient nécessaires.
- L'application d'exemple est intentionnellement vulnérable. Dans un vrai projet, les développeurs doivent être formés aux pratiques de codage sécurisé pour éviter d'écrire ces failles en premier lieu.

## Note sur les preuves et l'interprétation

Les workflows configurés démontrent certains contrôles automatisés. La fixture volontairement vulnérable doit produire des constats SAST ; il s'agit d'un test négatif et non d'un résultat SAST sans vulnérabilité. Ne pas affirmer que le pipeline bloque uniquement les constats critiques et élevés pour tous les scanners sans politique de gravité implémentée et vérifiée.
