# Audit du générateur d’examens blancs — V16.16.0

## Périmètre

Analyse statique de la sélection dans `index.html`, inventaire de la banque `DATA`, vérification des volumes nécessaires aux formats longs et simulation de la sélection initiale des examens Express de mathématiques (300 tirages déterministes).

## Inventaire de la banque

| Matière | Chapitres | Questions | Éligibles examens | Identifiants uniques |
|---|---:|---:|---:|---|
| fr | 8 | 204 | 204 | Oui |
| math | 9 | 285 | 245 | Oui |
| sci | 8 | 152 | 152 | Oui |
| nl | 10 | 226 | 226 | Oui |

## Défaut identifié et correction V16.16.0

Dans `buildBalancedSubjectExam`, la première sélection par chapitre utilisait `pickExamQuestions(ch, 1, subject)`. Cette fonction privilégiait la difficulté 2 par construction (distance minimale à 2). Pour le format Express de mathématiques (8 questions, donc 8 chapitres tirés parmi 9 et aucune sélection complémentaire), cette première étape déterminait la totalité du sujet : les niveaux 1 et 3 étaient absents de la sélection initiale.

La sélection initiale est maintenant pondérée par la difficulté déjà représentée, la fréquence des types d’exercice et la priorité de fraîcheur des sources. Sur 300 simulations de 8 questions, la moyenne obtenue est : niveau 1 **1.92**, niveau 2 **4.41**, niveau 3 **1.67** questions. Il s’agit d’une simulation de la logique de sélection, pas d’un test navigateur.

## Formats longs vérifiés

- **Mathématiques (41)** : trois livrets ; le premier contient cinq questions de Nombres sans calculatrice et reste plafonné à 15 % du barème ; les livrets suivants autorisent la calculatrice. Les 245 questions éligibles possèdent un profil de tâches cohérent avec leur barème. La pondération des domaines et des profils est conservée.
- **Français (40)** : deux blocs de 20 ; disponibilité contrôlée pour audition, lecture, rédaction, organisation et vocabulaire ; les trois identifiants prévus pour la production longue sont présents.
- **Sciences (30)** : deux blocs de 20 et 10 ; les quotas de sélection disposent d’un nombre suffisant de questions éligibles dans chaque chapitre sollicité.
- **Néerlandais (22)** : 10 tâches d’audition, 10 de lecture et 2 productions longues ; six tâches sont marquées `ce1dLongTask` dans la banque.
- **Examen complet mixte (48)** : 18 questions de mathématiques et 10 dans chacune des trois autres matières.

## Contrôles automatisés

- PASS — fr: identifiants uniques : 204 questions
- PASS — math: identifiants uniques : 285 questions
- PASS — sci: identifiants uniques : 152 questions
- PASS — nl: identifiants uniques : 226 questions
- PASS — Quatre matières détectées : ['fr', 'math', 'sci', 'nl']
- PASS — Sélection initiale sensible à la difficulté : La première question de chaque chapitre est choisie en tenant compte des niveaux déjà sélectionnés.
- PASS — Simulation Express maths : diversité des niveaux : Moyenne sur 300 tirages : niveau 1=1.92, niveau 2=4.41, niveau 3=1.67 (8 questions)
- PASS — Maths long : au moins 41 questions éligibles : 245 questions éligibles
- PASS — Maths long : profils de tâches cohérents : 245 profils valides, 0 profil(s) absent(s)/incomplet(s)
- PASS — Maths long : question obligatoire du livret 1 : Question repère présente dans la banque éligible
- PASS — Sciences long : capacité vivant : 24 questions éligibles pour 6 sélections cumulées
- PASS — Sciences long : capacité corps : 23 questions éligibles pour 5 sélections cumulées
- PASS — Sciences long : capacité energie : 23 questions éligibles pour 9 sélections cumulées
- PASS — Sciences long : capacité matiere : 23 questions éligibles pour 4 sélections cumulées
- PASS — Sciences long : capacité air-eau-sol : 12 questions éligibles pour 3 sélections cumulées
- PASS — Sciences long : capacité environnement : 12 questions éligibles pour 1 sélections cumulées
- PASS — Sciences long : capacité histoire : 12 questions éligibles pour 1 sélections cumulées
- PASS — Néerlandais long : audition 10 : 30 disponibles
- PASS — Néerlandais long : lecture 10 : 36 disponibles
- PASS — Néerlandais long : 2 productions longues : 6 tâches marquées ce1dLongTask
- PASS — Français long : capacité ecoute : 30 questions pour 10 sélection(s) dans le format
- PASS — Français long : capacité lecture : 35 questions pour 4 sélection(s) dans le format
- PASS — Français long : capacité redaction : 40 questions pour 10 sélection(s) dans le format
- PASS — Français long : capacité organisation : 15 questions pour 4 sélection(s) dans le format
- PASS — Français long : capacité vocabulaire : 15 questions pour 4 sélection(s) dans le format
- PASS — Français long : tâches longues ciblées : Les trois identifiants ciblés sont présents
- PASS — Examen complet : 48 questions annoncées : 18 maths + 10 dans chacune des trois autres matières

**Résultat : 27/27 contrôles réussis.**

## Limites

- L’audit est statique et les simulations reproduisent la sélection initiale de l’algorithme ; elles ne remplacent pas une exécution réelle dans le navigateur.
- Les répartitions des examens longs français, sciences et néerlandais sont des plans de sélection définis par le code. Elles ne constituent pas une preuve d’équivalence aux épreuves officielles.
- La diversité de questions n’implique pas automatiquement une diversité de compétences : une validation pédagogique des sujets générés reste nécessaire.
- Aucun appel OpenAI, aucune requête Supabase, aucune modification RLS et aucun test iOS/Safari n’ont été effectués.
- L’examen complet de 48 questions est une simulation transversale raccourcie ; il ne faut pas le présenter comme une reproduction de la durée officielle du CE1D.

## Conclusion

Le biais de difficulté de l’examen Express de mathématiques est corrigé sans changer le contenu des banques, les barèmes, les critères de maîtrise ni les données de progression. Les formats longs disposent des volumes requis selon leurs quotas actuels. Une recette réelle dans le navigateur et une validation enseignante des sujets générés restent nécessaires.
