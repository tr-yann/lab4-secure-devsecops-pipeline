[Read in English](context_en.md) | Version Française

# Contexte : Pipeline DevSecOps sécurisé

## Problématique métier
Un fournisseur SaaS en croissance publie des versions logicielles plusieurs fois par jour. La sécurité reste traitée comme une étape finale, ce qui crée des frictions entre les équipes sécurité et ingénierie. L'exposition récente d'un secret sensible dans un dépôt public a mis en évidence la nécessité de contrôles reproductibles.

## Contexte réglementaire et conformité
- **ISO/IEC 27001:2022, annexe A.8.25 à A.8.28 :** cycle de vie de développement sécurisé, exigences de sécurité des applications, architecture et ingénierie des systèmes sécurisés, codage sécurisé.
- **NIS2, article 21 :** lorsque le fournisseur entre dans le champ d'application, les mesures de gestion des risques couvrent la sécurité de la chaîne d'approvisionnement ainsi que l'acquisition, le développement et la maintenance sécurisés, y compris le traitement et la divulgation des vulnérabilités.
- **DORA :** s'applique directement aux entités financières relevant de son champ, et non automatiquement à tout fournisseur SaaS. Lorsqu'une entreprise fournit des services TIC à des clients soumis à DORA, certaines exigences relatives aux prestataires tiers, aux contrats, à l'audit et à l'assurance peuvent être répercutées dans la relation client. L'article 9 de DORA concerne les contrôles de protection et de prévention propres à l'entité financière.

## Critères de réussite
1. **Analyse continue :** chaque pull request fait l'objet d'une analyse SAST, d'un contrôle des vulnérabilités des dépendances et d'une détection des secrets exposés.
2. **Sécurité des conteneurs :** l'image Docker est analysée avant sa publication dans un registre.
3. **Blocages proportionnés au risque :** le pipeline bloque les fusions selon des seuils de gravité et des règles de politique explicites et vérifiés ; les constats de gravité inférieure restent visibles pour triage et remédiation.
4. **Performance :** mesurer la durée du pipeline et documenter le surcoût observé par rapport à l'objectif de moins de trois minutes.

Ce lab présente un pipeline de formation. Il ne prétend pas qu'un fournisseur SaaS réel relève automatiquement de DORA ni que tout constat de faible gravité peut être reporté sans analyse.
