# Audit transversal des sciences — V16.74.0

## Périmètre
Analyse statique de la banque Sciences intégrée à l’archive V16.73.0 : huit chapitres, 182 questions, métadonnées de difficulté, types d’exercices, explications, rubriques de correction et renvois entre notions. Les documents officiels sources (Socles et questionnaires CE1D) n’ont pas été joints à cette étape ; cet audit porte donc sur la cohérence interne de la banque, sans prétendre certifier une conformité exhaustive aux épreuves officielles.

## 1. Répartition des 182 questions

| Chapitre | Questions |
|---|---:|
| Démarche scientifique | 30 |
| Le vivant et les besoins des êtres vivants | 26 |
| Matière, mélanges et transformations | 23 |
| Énergie, chaleur et électricité | 29 |
| Corps humain et santé | 26 |
| L’air, l’eau et le sol | 12 |
| Les êtres humains et l’environnement | 15 |
| Histoire de la vie et des sciences | 21 |
| **Total** | **182** |

## 2. Difficulté et diversité

| Difficulté | Questions |
|---|---:|
| 1 — Découverte | 53 |
| 2 — Application | 73 |
| 3 — Approfondissement | 56 |

La banque propose donc un volume important de questions d’application et d’approfondissement. Les niveaux 1, 2 et 3 sont représentés dans les huit chapitres.

Répartition des formats relevés : 74 QCM, 57 réponses rédigées, 14 associations, 13 réponses textuelles, 10 choix multiples, 6 ordonnancements, 2 constructions, 2 tableaux et 1 réponse numérique. Trois questions de reproduction humaine avaient des choix et une taxonomie QCM, mais leur champ `type` manquait : elles pouvaient être mal interprétées par le moteur d’affichage ou de correction.

## 3. Correctif intégré : trois types d’exercice manquants

Dans le chapitre « Corps humain et santé », les trois questions sur :
- les cellules reproductrices ;
- l’association entre cellule et organe reproducteur ;
- la fécondation in vitro ;

étaient structurées avec quatre choix et une taxonomie `exerciseType: choice`, mais sans `type: choice`. Le champ manquant a été ajouté aux trois objets. Les énoncés, choix, réponses, explications, points et difficultés sont inchangés.

## 4. Prérequis transversaux

La démarche scientifique est une compétence transversale : formulation d’une question, hypothèse, identification des variables, protocole, observation et conclusion. Elle doit être mobilisée dans les chapitres expérimentaux et dans les exercices d’analyse de documents.

Les dépendances internes importantes sont :
- **Vivant → environnement :** besoins des organismes, relations alimentaires et dépendance au milieu avant d’interpréter un impact environnemental.
- **Air, eau et sol → environnement :** propriétés des milieux, ressources et pollution avant l’analyse des pressions humaines.
- **Matière → énergie :** états, transformations et transferts thermiques pour comprendre certains phénomènes liés à la chaleur.
- **Corps humain → démarche expérimentale :** distinguer observation, variable testée et conclusion dans les expériences portant sur la digestion ou les fonctions du corps.
- **Histoire des sciences → démarche scientifique :** comprendre que les modèles scientifiques évoluent avec les observations et les preuves.

Un rappel non bloquant a été ajouté à l’introduction du chapitre « Les êtres humains et l’environnement » pour signaler les renvois utiles vers Le vivant, L’air, l’eau et le sol et la démarche scientifique.

## 5. Qualité des réponses construites et correction

Toutes les 182 questions possèdent une explication. Certaines réponses textuelles courtes ne disposent pas de rubrique détaillée ; cela n’est pas automatiquement un défaut lorsqu’un mot-clé ou une formulation courte suffit. En revanche, les réponses longues et les analyses de documents doivent conserver des critères de correction explicites, notamment lorsque plusieurs formulations scientifiquement défendables sont possibles.

Les questions de type `written` doivent être évaluées selon leur nature : une analyse complexe exige une grille critériée ; une réponse courte factuelle peut être corrigée par mots-clés ou équivalences validées. Il ne faut pas assimiler automatiquement tout champ `written` à une production longue.

## 6. Points à vérifier lors de l’audit officiel

- Reprendre les Socles et les questionnaires CE1D disponibles, avec 2026 comme référence prioritaire et une pondération dégressive jusqu’à 2022.
- Vérifier les notions non centrales ou complémentaires (par exemple lumière, son, forces et histoire des sciences) par rapport aux attendus effectivement évalués.
- Contrôler que les questions d’analyse de documents donnent toutes les données nécessaires et que les réponses distinguent constat, hypothèse et conclusion.
- Vérifier que les protocoles expérimentaux font varier un seul facteur pertinent et maintiennent les autres conditions constantes.
- Vérifier les barèmes des réponses construites et l’acceptation des formulations équivalentes.

## 7. Limites
Contrôle statique uniquement. Aucun test de rendu navigateur/mobile, de correction en situation réelle, d’impression, de connexion ou de persistance Supabase n’a été réalisé. Les sources officielles ne sont pas présentes dans l’archive examinée : la conformité externe reste à établir avec les documents sources.

## Conclusion
Le principal défaut technique identifié est corrigé : trois QCM de reproduction humaine avaient un type absent. Un rappel de prérequis a également été ajouté au chapitre Environnement. Les 182 questions restent présentes ; aucune réponse, explication, valeur de points ou progression enregistrée n’a été modifiée.
