# Audit des profils de tâches CE1D — V17.10.0

Date : 10 décembre 2026  
Base : V17.9.0

## Résultat

Les 183 questions officielles de mathématiques sans profil explicite ont reçu une classification structurée. Les points attribués à ces 183 questions sont :

| Profil | Points attribués |
|---|---:|
| Ressources | 32 |
| Tâches simples | 165 |
| Tâches complexes | 58 |
| Justification | 28 |
| **Total** | **283** |

La somme des quatre composantes est égale au barème de chaque question.

## Méthode et prudence

La classification initiale repose sur les consignes et les verbes d'action :
- justification explicite (« justifie », « démontre », « explique pourquoi ») : justification ;
- situation contextualisée nécessitant une mise en relation ou plusieurs étapes : complexe ;
- calcul, résolution ou détermination procédurale : simple ;
- reconnaissance, lecture ou mobilisation directe : ressources.

La méthode est enregistrée dans `taxonomy.ce1dTaskProfileMethod` sous `audit-rule-v1`. Il s'agit d'une première classification traçable, **pas d'une validation pédagogique humaine question par question**. Les cas limites, notamment les sous-questions et les supports visuels, devront être relus avec les livrets et guides officiels.

## Contrôle des profils préexistants

L'audit arithmétique a également repéré 11 profils antérieurs dont la somme des composantes était inférieure au barème. Le moteur les traitait comme non valides et les reclassait intégralement en « ressources ». Le reliquat a donc été ajouté à la composante ressources, afin que le profil explicite reflète exactement le comportement antérieur du moteur. Ces cas portent la méthode `legacy-profile-normalized-v1`.

## Répartition actuelle de l'ensemble de la banque

La banque de mathématiques totalise 869 points classés :
- Ressources : 365 (42.0 %)
- Tâches simples : 270 (31.1 %)
- Tâches complexes : 155 (17.8 %)
- Justification : 79 (9.1 %)

Cette distribution décrit la banque entière, pas les examens blancs. Elle ne doit pas être comparée directement aux proportions du guide de passation comme si la banque devait les reproduire à l'identique. La prochaine étape est de mesurer les tirages simulés et d'ajuster le générateur sans déformer la classification des questions.

## Contrôles techniques

- 489 questions de mathématiques parcourues.
- 183 profils manquants complétés.
- 11 profils préexistants normalisés au barème.
- Contrôle arithmétique : 0 profil incohérent sur 489.
- Les exclusions du livret 1 introduites en V17.9.0 sont conservées.
- Aucun changement au login, aux comptes, à Supabase, aux badges ou aux progressions.
- Scripts JavaScript vérifiés syntaxiquement ; aucun test navigateur ou Supabase réel n'a été exécuté.
