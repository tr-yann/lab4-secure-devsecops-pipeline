[🇬🇧 Read in English](context_en.md) | 🇫🇷 Version Française

# Contexte : Pipeline DevSecOps Sécurisé

## Le Problème Métier
Une entreprise SaaS de taille moyenne a connu une croissance rapide. L'équipe d'ingénierie déploie du code plusieurs fois par jour. Cependant, la sécurité est encore traitée comme une barrière finale avant la sortie. Cela crée des frictions entre l'équipe de sécurité et les développeurs, et récemment un secret critique a fuité dans un référentiel public.

## Contraintes Réglementaires et de Conformité
- **ISO 27001 Annexe A.8.25 à A.8.28** : Cycle de vie de développement sécurisé, exigences de sécurité des applications et principes de codage sécurisé.
- **NIS2 Article 21** : Exige la sécurité de la chaîne d'approvisionnement et la gestion des vulnérabilités.
- **DORA Article 9** : Exige la protection et la prévention dans les systèmes TIC, y compris le développement de logiciels.

## Critères de Succès
1. **Scan Continu :** Chaque pull request est automatiquement scannée pour les tests de sécurité statique des applications (SAST), les vulnérabilités des dépendances et les secrets codés en dur.
2. **Sécurité des Conteneurs :** L'image Docker construite est scannée pour les vulnérabilités connues avant d'être poussée vers le registre.
3. **Empathie pour les Développeurs :** Le pipeline ne bloque un merge que pour les problèmes de gravité critique ou élevée. Les problèmes moyens et faibles génèrent des avertissements.
4. **Vitesse :** Les étapes de sécurité ajoutent moins de 3 minutes au temps d'exécution total du pipeline.

