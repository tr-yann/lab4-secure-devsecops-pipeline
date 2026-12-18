[Read in English](threat-model_en.md) | Version Française

# Modèle de menace de l'application (STRIDE)

Le modèle STRIDE structure l'analyse des menaces avant l'implémentation. Il aide à identifier les propriétés de sécurité exposées, mais ne remplace ni les tests ni la revue de conception.

## Présentation de l'application
L'application d'exemple est une API Python Flask qui gère l'authentification des utilisateurs et stocke des données dans une base de données. Elle est déployée avec Docker.

## Analyse STRIDE

### 1. Usurpation d'identité (Spoofing)
- **Menace :** un attaquant utilise des identifiants volés pour usurper l'identité d'un utilisateur légitime.
- **Atténuation :** utiliser une fonction robuste de hachage des mots de passe (telle que bcrypt ou Argon2id), protéger les flux d'authentification et imposer le MFA lorsque l'application et son fournisseur d'identité le permettent.

### 2. Altération (Tampering)
- **Menace :** un attaquant modifie les données en transit entre le client et l'API.
- **Atténuation :** imposer HTTPS avec des configurations TLS actuelles et prises en charge, et valider les données aux frontières de confiance.

### 3. Répudiation (Accountability)
- **Menace :** un utilisateur nie avoir effectué une action parce que le système ne dispose pas d'une piste d'audit fiable.
- **Atténuation :** implémenter une journalisation JSON structurée pour les événements d'authentification et de modification des données ; protéger les journaux contre les modifications non autorisées et en restreindre l'accès.

### 4. Divulgation d'informations (Confidentialité)
- **Menace :** l'application expose des données sensibles dans les messages d'erreur ou les journaux.
- **Atténuation :** désactiver le mode debug en dehors du développement. Retourner des messages d'erreur génériques aux utilisateurs et stocker de manière sécurisée les détails de diagnostic nécessaires, en masquant les valeurs sensibles.

### 5. Déni de service (Disponibilité)
- **Menace :** un attaquant inonde l'API de requêtes et épuise les ressources disponibles.
- **Atténuation :** implémenter des limites de débit, des limites de taille des requêtes et des contrôles de ressources adaptés sur les points de terminaison de l'API.

### 6. Élévation de privilèges (Autorisation)
- **Menace :** un utilisateur standard obtient des droits administratifs parce que les contrôles d'accès sont absents ou mal appliqués.
- **Atténuation :** implémenter et tester des contrôles d'accès basés sur les rôles (RBAC) côté serveur sur chaque point de terminaison protégé.
