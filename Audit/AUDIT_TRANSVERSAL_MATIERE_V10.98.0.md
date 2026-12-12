# Audit transversal du chapitre Matière – V10.98.0

## Périmètre et méthode

Audit des 23 activités du chapitre « Matière, mélanges et transformations » présentes dans la banque V10.97.0. Les 23 identifiants ont été parcourus : 15 questions courtes initiales (`matiere-q001` à `matiere-q015`) et 8 activités approfondies (`matiere-var01` à `matiere-var08`). Analyse des notions, formats, répétitions, progression et cohérence des réponses attendues.

## Inventaire des notions

- États et changements d’état : fusion, solidification, vaporisation, condensation, propriétés des solides/liquides/gaz.
- Mélanges : homogénéité/hétérogénéité, dissolution, miscibilité, densité relative.
- Séparation : filtration, aimantation, évaporation, décantation.
- Masse volumique : mesure par déplacement d’eau, calcul et comparaison à des références.
- Transformations chimiques : indices expérimentaux, distinction avec un changement physique.

## Analyse des répétitions et de la progression

### 1. Changements d’état – répétition réelle mais acceptable

`matiere-q001` (fusion), `q004` (condensation sur vitre), `q006` (solidification), `q009` (vaporisation) et `q012` (définition de la condensation) évaluent des transitions proches. `q004` et `q012` sont les plus redondantes : la première contextualise le phénomène, la seconde vérifie sa définition. `q001`, `q006` et `q009` couvrent des transitions distinctes.

**Décision :** conserver pour l’instant. Les items sont courts, de difficulté introductive, et la répétition de la condensation reste une réactivation utile. À terme, remplacer `q012` par une interprétation d’un cycle de l’eau ou d’un phénomène de condensation avec données, plutôt que d’ajouter un nouvel item de vocabulaire.

### 2. Mélanges – progression cohérente

`q002` (eau salée homogène), `q008` (eau boueuse hétérogène) et `matiere-var04` (classification de quatre mélanges à partir d’observations) construisent une progression allant de la reconnaissance à la classification argumentée. La tâche approfondie évite de confondre transparence et pureté et traite plusieurs cas observables.

**Décision :** pas de doublon à supprimer. Le niveau d’analyse de `var04` justifie sa présence après les QCM.

### 3. Séparation des mélanges – trois activités complémentaires

`q007` demande la méthode adaptée à l’eau et au sable ; `var05` demande d’expliquer une séparation par décantation puis filtration ; `var06` fait ordonner les gestes d’une filtration. Les situations se recoupent, mais les opérations cognitives sont différentes : choisir, expliquer, séquencer.

**Décision :** conserver les trois. La correction de séquence en V10.95 a supprimé l’ambiguïté d’ordre entre préparatifs indépendants. Une future amélioration pourrait proposer un choix de méthode parmi plusieurs mélanges, mais ce n’est pas prioritaire.

### 4. Aimantation – recouvrement limité

`q011` identifie le mélange sable/limaille de fer séparable par aimantation ; `var08` demande de proposer la méthode et d’en expliquer le principe. La seconde est une extension construite de la première.

**Décision :** conserver. Le format réponse construite et l’explication de la propriété magnétique apportent une réelle valeur supplémentaire.

### 5. Masse volumique et densité

`q013` vérifie qualitativement pourquoi l’huile flotte sur l’eau ; `matiere-var03` demande de mesurer un volume par déplacement d’eau, calculer une masse volumique et comparer le résultat à un tableau de référence. Ces activités ne sont pas redondantes : l’une porte sur la comparaison de densités et la non-miscibilité, l’autre sur un calcul expérimental.

### 6. Transformations physiques et chimiques

`q015` vérifie le critère central de formation de nouvelles substances ; `matiere-var02` demande d’interpréter trois expériences et de distinguer production de nouvelles substances et simple changement d’état. La tâche contextualisée développe nettement le QCM initial.

## Bilan des formats

- 15 QCM courts (1 point chacun).
- 1 association (`var01`).
- 1 activité d’ordonnancement (`var06`).
- 1 réponse construite courte (`var07`).
- 5 activités rédigées (`var02`, `var03`, `var04`, `var05`, `var08`).

Les formats variés sont désormais mieux répartis que dans la version examinée lors de l’audit V10.93. La rédaction libre est assortie de grilles d’autoévaluation pour les activités concernées ; elle n’est pas présentée comme une correction automatique.

## Points de vigilance scientifique et pédagogique

1. **Condensation :** éviter de multiplier les définitions isolées ; privilégier ensuite l’interprétation d’un phénomène observé.
2. **Dissolution :** le sucre ou le sel dissous ne disparaît pas ; la distinction entre dissolution et transformation chimique doit rester explicite.
3. **Filtration :** elle retient un solide non dissous ; elle ne permet pas de récupérer le sel dissous.
4. **Évaporation :** distinguer l’évaporation lente de la vaporisation/ébullition dans les formulations futures.
5. **Masse volumique :** conserver les unités cohérentes et préciser les conditions expérimentales (objet insoluble, immersion complète, absence de bulles).
6. **Transformation chimique :** un indice isolé (bulles, changement de couleur) ne suffit pas toujours ; l’interprétation doit reposer sur le contexte et la production de nouvelles substances.

## Décision de consolidation

**Aucun exercice n’est modifié en V10.98.0.** Les recouvrements identifiés correspondent majoritairement à une progression entre reconnaissance, choix de méthode, explication et analyse expérimentale. Une suppression immédiate réduirait la répétition utile sans résoudre un défaut avéré.

La priorité future est une activité d’interprétation contextualisée d’un changement d’état (idéalement données de température au cours du temps), plutôt qu’un nouvel exercice de vocabulaire. La banque reste à 23 activités dans ce chapitre et 152 activités en Sciences.

## Intégrité

- Aucun identifiant, corrigé, barème ou contenu d’exercice modifié.
- Aucune modification des autres matières ni des autres chapitres.
- Aucune modification Supabase ou donnée élève.
- Cet audit est une analyse statique des contenus ; aucun test navigateur n’est revendiqué.
