# Métriques du pipeline

## Objectif

Ces indicateurs permettent d'évaluer si les contrôles de sécurité du pipeline CI/CD apportent une assurance utile sans créer de friction évitable dans les livraisons. Tout résultat publié doit préciser la période de mesure, la version du pipeline, le périmètre du dépôt et la source des données.

## Indicateurs principaux

| Indicateur | Définition | Source de preuve |
|---|---|---|
| Durée du pipeline | Temps écoulé entre le début et la fin du workflow ; présenter la médiane et le 95e percentile sur une période définie. | Métadonnées des exécutions GitHub Actions |
| Résultat des barrières de sécurité | Nombre d'exécutions réussies, échouées ou bloquées par un contrôle de sécurité, avec le motif associé. | Conclusions des workflows et journaux des jobs |
| Résultats par gravité | Résultats détectés par scanner, regroupés par gravité et par outil ; supprimer les doublons avant agrégation. | Rapports Semgrep, dépendances et conteneurs |
| Délai de remédiation | Temps entre l'acceptation d'un constat et sa clôture vérifiée. | Issue ou registre de remédiation |
| Constats réouverts | Constats précédemment déclarés résolus qui réapparaissent lors d'une analyse ultérieure. | Rapports d'analyses successives |
| Ancienneté des dérogations | Durée pendant laquelle une dérogation de sécurité approuvée reste active, avec son responsable et sa date d'expiration. | Registre des dérogations |

## Interprétation

- Établir une situation de référence avant de fixer des objectifs de performance.
- Comparer des versions de workflow et des périmètres d'analyse équivalents.
- Distinguer les constats volontairement introduits dans la fixture de formation des constats portant sur l'application sécurisée destinée à l'exécution.
- Ne pas considérer la réussite d'un workflow comme une preuve de sécurité ou de conformité du service déployé.
- Ne publier un taux de faux positifs que lorsque les constats ont été examinés et qualifiés par une personne responsable.

## Fréquence de reporting

Examiner au moins chaque mois la performance du pipeline et les dérogations ouvertes, ainsi qu'après toute modification importante des scanners, des images de build ou des contrôles de mise en production. Conserver les identifiants des exécutions sources et la date du rapport afin de permettre sa reproduction.

## État actuel des preuves

Ce dépôt définit les indicateurs et leurs sources de preuve. Il ne publie pas de références chiffrées issues d'un environnement de production et ne revendique aucune réduction vérifiée des vulnérabilités ou du délai de livraison. Les résultats ne doivent être renseignés qu'à partir de preuves d'exécution conservées.
