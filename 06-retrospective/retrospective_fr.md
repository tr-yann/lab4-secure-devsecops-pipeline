[Read in English](retrospective_en.md) | Version Française

# Retour d'Expérience : Lab 4

## Ce qui a bien fonctionné
- **Conception des contrôles Shift Left :** Le workflow place certains contrôles de secrets, d'analyse statique et d'images de conteneurs dans le pipeline CI. Il illustre l'emplacement possible de contrôles automatisés ; aucun résultat mesuré sur la surcharge du pipeline ou la vélocité des développeurs n'est revendiqué.
- **Comportement du test négatif :** La fixture volontairement vulnérable doit déclencher les constats Semgrep configurés. Le workflow vérifie les identifiants de règles attendus, puis construit, teste et analyse l'image sécurisée. Il s'agit d'un contrôle pédagogique au périmètre défini, et non d'une politique universelle bloquant uniquement les vulnérabilités critiques et élevées dans tous les scanners.
- **Modélisation des Menaces :** Rédiger le modèle de menace STRIDE avant de coder l'application m'a forcé à penser comme un architecte et à identifier les risques tôt.

## Ce que je ferais différemment
- **Gestion des Dépendances :** Bien que Trivy scanne le conteneur Docker, j'ajouterais également Dependabot pour créer automatiquement des pull requests pour les dépendances Python obsolètes dans `requirements.txt`.
- **Tests Dynamiques :** Le SAST est excellent, mais il manque les vulnérabilités d'exécution. J'ajouterais un outil DAST comme OWASP ZAP pour scanner l'application en cours d'exécution dans un environnement de staging.

## Risques Résiduels
- Le pipeline s'appuie actuellement sur des runners hébergés par GitHub. Pour les environnements hautement réglementés, des runners auto-hébergés avec des contrôles réseau stricts seraient nécessaires.
- L'application d'exemple est intentionnellement vulnérable. Dans un vrai projet, les développeurs doivent être formés aux pratiques de codage sécurisé pour éviter d'écrire ces failles en premier lieu.

## Note sur les preuves et l'interprétation

Les workflows configurés démontrent certains contrôles automatisés. La fixture volontairement vulnérable doit produire des constats SAST ; il s'agit d'un test négatif et non d'un résultat SAST sans vulnérabilité. Ne pas affirmer que le pipeline bloque uniquement les constats critiques et élevés pour tous les scanners sans politique de gravité implémentée et vérifiée.
