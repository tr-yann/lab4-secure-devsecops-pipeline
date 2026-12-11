[🇬🇧 Read in English](threat-model_en.md) | 🇫🇷 Version Française

# Modèle de Menace de l'Application (STRIDE)

Avant d'écrire du code, nous devons comprendre les menaces qui pèsent sur l'application. Nous utilisons la méthodologie STRIDE de Microsoft pour catégoriser les menaces.

## Aperçu de l'Application
L'application d'exemple est une simple API Python Flask qui gère l'authentification des utilisateurs et stocke des données dans une base de données. Elle est déployée via Docker.

## Analyse STRIDE

### 1. Usurpation d'Identité (Spoofing)
- **Menace** : Un attaquant utilise des identifiants volés pour usurper l'identité d'un utilisateur légitime.
- **Atténuation** : Imposer un hachage de mot de passe fort (bcrypt) et l'authentification multifacteur (MFA) dans la logique de l'application.

### 2. Altération (Tampering)
- **Menace** : Un attaquant modifie les données en transit entre le client et l'API.
- **Atténuation** : Imposer HTTPS/TLS 1.3 pour toutes les communications.

### 3. Répudiation (Non-repudiation)
- **Menace** : Un utilisateur nie avoir effectué une action malveillante car il n'y a pas de piste d'audit.
- **Atténuation** : Implémenter une journalisation JSON structurée pour tous les événements d'authentification et de modification de données.

### 4. Divulgation d'Informations (Confidentialité)
- **Menace** : L'application divulgue des données sensibles dans les messages d'erreur ou les logs.
- **Atténuation** : Désactiver le mode debug en production. Utiliser des messages d'erreur génériques pour les utilisateurs et enregistrer la trace détaillée en interne.

### 5. Déni de Service (Disponibilité)
- **Menace** : Un attaquant inonde l'API de requêtes pour épuiser les ressources.
- **Atténuation** : Implémenter une limitation de débit (rate limiting) sur les points de terminaison de l'API.

### 6. Élévation de Privilèges (Autorisation)
- **Threat** : Un utilisateur standard obtient un accès administratif en raison de contrôles d'accès défaillants.
- **Atténuation** : Implémenter des contrôles stricts de contrôle d'accès basé sur les rôles (RBAC) sur chaque point de terminaison.

