# Politique de sécurité applicative

## Objectif

Cette politique définit les exigences minimales de sécurité applicables aux modifications logicielles construites et livrées au moyen du workflow CI/CD du dépôt. Il s'agit d'un document de référence pédagogique qui doit être adapté, approuvé et porté par l'organisation qui l'utilise.

## Périmètre

La politique couvre le code source applicatif, les dépendances, les images de conteneurs, les workflows de build, les preuves de livraison et les dérogations de sécurité gérés dans ce dépôt.

## Principes

1. Les contrôles de sécurité font partie du processus normal de modification et de livraison.
2. Seule l'application sécurisée est destinée à être intégrée à l'image d'exécution.
3. Le fichier `app.py`, volontairement vulnérable, est une fixture de formation SAST. Il ne doit pas être déployé, intégré à l'image d'exécution ni utilisé avec des données réelles.
4. Les constats sont évalués selon leur gravité, leur exploitabilité, leur exposition et leur impact métier.
5. Les dérogations sont documentées, limitées dans le temps, approuvées par un responsable identifié et réexaminées avant leur échéance.
6. Les preuves de build et d'analyse sont conservées avec un contexte suffisant pour reproduire les résultats.

## Contrôles minimaux avant livraison

- Une revue par les pairs est requise pour les modifications du code applicatif et des workflows.
- L'analyse statique, la revue des dépendances et l'analyse des conteneurs sont exécutées dans la CI.
- Les constats à risque élevé bloquent la livraison, sauf dérogation documentée et approuvée conformément au processus de gestion des risques de l'organisation.
- L'image d'exécution sécurisée est construite à partir de l'application sécurisée revue et fait l'objet d'un test de bon fonctionnement avant livraison.
- Les secrets doivent être fournis au moyen d'un mécanisme approuvé de gestion des secrets ; ils ne doivent pas être versionnés ni affichés dans les journaux des workflows.
- Le dossier de livraison identifie le commit source, la référence de l'image, les résultats des analyses et l'approbateur.

## Rôles et responsabilités

| Rôle | Responsabilité |
|---|---|
| Développeur | Corriger les constats et fournir les preuves relatives aux modifications. |
| Responsable applicatif ou de service | Accepter le risque métier résiduel et approuver les décisions de livraison dans les limites de sa délégation. |
| Référent sécurité | Examiner les constats, les dérogations et l'efficacité des contrôles. |
| Responsable plateforme ou DevOps | Maintenir l'intégrité des workflows, la provenance des builds et les contrôles d'accès. |

## Dérogations

Chaque dérogation précise l'actif concerné, le constat, la justification, les mesures compensatoires, l'approbateur responsable, la date de création et la date d'expiration. Une dérogation ne transforme pas un constat non résolu en test de sécurité réussi.

## Révision

Réexaminer cette politique au moins une fois par an et après toute modification importante de l'application, de l'architecture de livraison, du contexte de menace ou des obligations réglementaires. Les politiques approuvées et les exigences contractuelles de l'organisation prévalent sur ce document pédagogique.
