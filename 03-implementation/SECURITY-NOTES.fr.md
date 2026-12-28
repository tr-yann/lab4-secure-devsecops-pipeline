# Périmètre et limites de la démonstration de sécurité

Le fichier `app.py` est un support de formation volontairement vulnérable, utilisé pour démontrer la détection SAST de valeurs codées en dur, d'un hachage faible des mots de passe, d'une injection SQL et d'une configuration de débogage non sécurisée. Il ne s'agit pas d'une application déployable : elle ne doit jamais être exposée à un réseau ni utilisée avec des identifiants ou des données réels.

Pour découvrir une approche d'implémentation plus sûre, consulter `secure_app.py` et ses tests. Cette implémentation complémentaire montre l'utilisation de requêtes SQL paramétrées, du hachage de mots de passe Werkzeug, de la validation des entrées et l'absence volontaire d'un jeton bearer improvisé. Elle reste un exemple pédagogique et ne constitue pas un système d'identité de production.

Le pipeline CI doit traiter les constats du support vulnérable comme des résultats de formation attendus et ne doit ni empaqueter ni déployer ce support. Les contrôles de mise en production doivent analyser séparément l'application réellement déployable.

## Interprétation de la CI

Le workflow `secure-pipeline.yml` analyse volontairement `app.py` et doit produire un résultat d'échec du contrôle de sécurité lorsque Semgrep détecte les faiblesses introduites pour l'exercice. Il s'agit d'un test de sécurité négatif, et non d'une raison de supprimer ou d'ignorer le constat. Le workflow indépendant de qualité du dépôt doit rester vert. La construction du conteneur utilise uniquement `secure_app.py` via `wsgi.py` ; le support vulnérable n'est pas copié dans l'image. L'analyse du conteneur s'exécute même après l'échec SAST attendu afin que son résultat soit collecté.

## Preuves SAST attendues

L'exécution du 15 décembre 2026 a détecté sept constats dans le support de formation vulnérable, notamment les familles de règles suivantes :

- `python.django.security.injection.tainted-sql-string.tainted-sql-string`
- `python.flask.security.injection.tainted-sql-string.tainted-sql-string`
- `python.sqlalchemy.security.sqlalchemy-execute-raw-query.sqlalchemy-execute-raw-query`

Le workflow relance désormais l'analyse en mode JSON et vérifie la présence des trois identifiants de règles attendus. Cette étape de vérification doit réussir ; l'étape Semgrep bloquante initiale reste en échec par conception. Si les constats attendus disparaissent, l'étape de vérification échoue, car le test négatif ne sollicite plus les faiblesses prévues.

L'application complémentaire sécurisée est construite sous forme d'image multi-stage. Son étape finale d'exécution exclut les outils de build, fonctionne avec l'UID 10001, réussit un test HTTP de santé et est analysée par Trivy. Un résultat Trivy positif ne s'applique qu'au tag d'image et à l'exécution d'analyse concernés.

## Assurance complémentaire par tests de non-régression de l'authentification

La suite de tests de l'application sécurisée inclut désormais un test de non-régression contre le contournement de l'authentification par injection SQL, la vérification du stockage des mots de passe sous forme de hachages à sens unique, la confirmation que le point de terminaison pédagogique n'émet pas de jeton bearer improvisé et le contrôle de l'absence de divulgation d'informations d'environnement ou de base de données par le point de santé.

Ces tests renforcent les preuves de non-régression de la démonstration. Ils ne transforment pas l'application Flask/SQLite d'exemple en service d'identité de production. Une mise en production exige toujours un fournisseur d'identité géré, une limitation de débit, des contrôles du cycle de vie des sessions, une configuration de déploiement sécurisée, une supervision et une revue de sécurité indépendante.
