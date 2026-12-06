# Audit pédagogique ciblé — Sciences V10.50.0

## Périmètre

La banque Sciences contient 151 activités dans 8 chapitres : démarche scientifique, vivant, corps humain et santé, énergie, matière, air/eau/sol, environnement, histoire de la vie et des sciences. La passe a porté sur la cohérence des énoncés, les réponses encodées, les explications et la variété des QCM, avec une attention particulière aux doublons.

## Corrections certaines

| Identifiant | Problème constaté | Correction |
|---|---|---|
| `energie-q005` | Doublon exact de `energie-q004` (même question et mêmes choix sur les sources renouvelables). | Nouvelle question sur l’énergie éolienne et le vent. |
| `energie-q007` | Redondance forte avec `energie-q001` : deux questions demandaient essentiellement les conditions d’allumage d’une lampe dans un circuit simple. | Nouvelle question sur le choix d’un matériau conducteur ; le cuivre est la seule réponse attendue. |
| `energie-q009` | Doublon exact de `energie-q003` sur le sens spontané du transfert thermique. | Nouvelle question sur la conduction thermique dans un solide. |

Les trois remplacements conservent les identifiants, le format QCM, le nombre de choix, le barème et la banque totale.

## Points examinés et limites

- Les questions numériques simples et leurs explications ont été contrôlées sur les exemples relevés (variations de température, vitesse, masse volumique, pourcentages, filtration et énergie).
- Les questions de démarche scientifique distinguent variable, hypothèse, observation, interprétation et conclusion.
- Les questions de sciences du vivant, matière, air/eau/sol et environnement présentent des réponses cohérentes avec leurs énoncés dans les items examinés.
- Les exercices d’association, de classement et de réponse construite dépendent aussi de leurs propositions ou grilles d’interface ; un contrôle visuel et une passation complète restent nécessaires pour certifier chaque interaction.
- Les contextes simplifiés ne remplacent pas une expérience réelle : les conclusions doivent rester liées aux conditions décrites dans l’énoncé.
- Cet audit ne prétend pas certifier scientifiquement les 151 activités par une expertise enseignante. Les points à interprétation ou les réponses ouvertes doivent être relus par un professeur.

## Contrôles techniques

- 8 chapitres et 151 activités conservés.
- Identifiants de questions uniques dans la banque Sciences.
- Les trois QCM modifiés conservent quatre choix et un index de réponse valide.
- Aucun changement des points, des tentatives, des progressions, des données élèves ou du schéma Supabase.
- Aucun script de migration SQL ajouté ou modifié.
