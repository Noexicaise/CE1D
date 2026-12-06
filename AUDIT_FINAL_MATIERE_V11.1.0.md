# Audit final approfondi – chapitre Matière (V11.1.0)

## Périmètre et méthode
Audit des 23 activités du chapitre « Matière, mélanges et transformations » dans la version 11.0.0. Les identifiants, consignes, réponses attendues, explications, barèmes, formats et notions ont été examinés dans la banque de questions réellement intégrée à `index.html`. Une correction ciblée est appliquée lorsque l’audit révèle une lacune concrète.

## Inventaire vérifié
- 23 activités, identifiants `matiere-q001` à `matiere-q015` et `matiere-var01` à `matiere-var08`.
- Formats : 14 QCM, 6 réponses rédigées, 1 association, 1 ordonnancement et 1 réponse numérique courte.
- Niveaux de difficulté déclarés : 8 activités de niveau 1, 8 de niveau 2 et 7 de niveau 3.
- Barèmes variés : les tâches rédigées sont accompagnées d’une grille d’autoévaluation ; le texte libre n’est pas automatiquement corrigé.

## Progression et couverture

| Domaine | Activités principales | Évaluation |
|---|---|---|
| États et changements d’état | q001, q003–q006, q009, q012, var01, var07 | Bonne couverture : vocabulaire de base puis lecture d’une courbe de chauffage. La courbe contextualise fusion et ébullition. |
| Mélanges et dissolution | q002, q008, q010, q013, var04 | Progression cohérente : homogène/hétérogène, dissolution, miscibilité/densité et classification argumentée. |
| Séparation | q007, q011, q014, var05, var06, var08 | Couverture large des procédés ; les tâches se recoupent parfois mais évaluent des opérations différentes : choisir, justifier, ordonner et combiner. |
| Masse volumique | q013, var03 | Le calcul expérimental est plus approfondi ; q013 concerne surtout la comparaison de densité et la non-miscibilité. |
| Transformations physiques/chimiques | q004, q006, q009, q015, var02 | Bonne distinction entre changement d’état et formation de nouvelles substances ; var02 impose de contextualiser les indices expérimentaux. |

## Redondances : décisions
- **Condensation (q004 / q012)** : recouvrement lexical, mais la tâche q012 évalue désormais la lecture d’une courbe complète ; conserver.
- **Filtration (q007 / var05 / var06)** : choix d’une méthode, séparation multi-constituants et séquençage de gestes ; conserver.
- **Aimantation (q011 / var08 / var05)** : reconnaissance puis justification et transfert dans une chaîne de séparation ; conserver.
- **Température d’ébullition (courbe q012 / var07)** : la donnée est mobilisée dans une analyse plus complexe et vérifiée séparément comme connaissance de base ; conserver.

Aucun doublon ne justifie une suppression immédiate. La répétition est généralement organisée en progression plutôt qu’en reproduction du même geste cognitif.

## Correction ciblée effectuée en V11.1.0
L’audit a relevé une lacune pratique dans `matiere-var05` : la consigne annonçait la récupération séparée des trois constituants, mais après filtration le sable retenu est encore humide. La réponse attendue ne précisait pas comment obtenir le sable sec.

La consigne, la réponse modèle, l’explication, l’aide et la remédiation précisent désormais qu’il faut récupérer le résidu dans une coupelle étiquetée et le laisser sécher séparément. Le filtrat reste destiné à l’évaporation pour récupérer le sel. Le barème de 6 points attribue explicitement un point à la récupération et au séchage du sable.

L’identifiant `matiere-var05` est conservé. Aucun nouvel exercice n’est ajouté.

## Points de vigilance résiduels
1. La courbe de chauffage de l’eau pure suppose une pression normale et un échantillon pur ; ces conditions sont bien précisées dans l’énoncé.
2. Pour la masse volumique, le déplacement d’eau suppose un objet insoluble, complètement immergé et sans bulles ; ces conditions doivent rester visibles dans la consigne.
3. Les QCM de base sont utiles pour les connaissances, mais ne remplacent pas les tâches d’explication et d’exploitation expérimentale.
4. La récupération du sel par évaporation doit rester accompagnée de consignes de sécurité et d’un matériel adapté.
5. Le chapitre aborde la dissolution et la séparation ; il ne développe pas encore la cristallisation comme technique distincte ni les limites de solubilité. Ce n’est pas une lacune bloquante au regard du périmètre actuel, mais une piste d’approfondissement éventuelle.

## Décision de consolidation
Le chapitre est **suffisamment consolidé pour passer au domaine suivant**, sous réserve de conserver les précisions scientifiques et les conditions expérimentales dans les consignes. La diversité des formats est satisfaisante et les recouvrements identifiés sont majoritairement fonctionnels.

## Intégrité technique
- Seule l’activité `matiere-var05` est modifiée dans les données pédagogiques par rapport à V11.0.0.
- Les 22 autres activités du chapitre Matière sont inchangées.
- Les autres chapitres de Sciences et les banques Français, Mathématiques et Néerlandais sont inchangés.
- Aucun identifiant n’est supprimé ou remplacé ; aucune modification Supabase ni donnée élève.
- Contrôles statiques : JSON, manifeste, syntaxe JavaScript et intégrité ZIP.
- Aucun test navigateur réel n’est revendiqué.
