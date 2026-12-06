# Audit ciblé — géométrie, solides et grandeurs — V15.17.0

Date : 6 décembre 2026  
Base : Cap-CE1D V15.16.0  
Périmètre : questions des chapitres Géométrie, Solides et Grandeurs, atelier papier et préparation des examens blancs.

## 1. Constat sur la géométrie plane

Le chapitre Géométrie comporte 48 questions. Plusieurs notions sont travaillées de façon répétée : somme des angles d’un triangle (questions q003, q013, q015, q019, q027 et q041), propriétés des quadrilatères, angles du parallélogramme et symétries. Cette répétition peut être utile pour la progressivité et la variation des formats, mais elle ne doit pas être interprétée comme une couverture équivalente de toutes les compétences.

Les questions de construction interactive (placement de points dans un repère) vérifient le repérage et l’ordre des sommets. Elles ne vérifient pas la maîtrise instrumentale d’une construction à la règle, à l’équerre, au compas ou au rapporteur. L’atelier papier V15.16.0 complète ce manque, avec correction humaine.

La question `geometrie-q040` sur Pythagore reste explicitement en `practice-only` : elle demeure disponible en entraînement, mais n’est pas sélectionnée dans les examens blancs. Cette distinction doit être conservée tant que la matrice officielle retenue ne confirme pas son évaluation explicite.

## 2. Constat sur les solides et volumes

Le chapitre Solides contient plusieurs exercices de calcul direct du volume d’un pavé droit : `solides-q005`, `solides-q011`, `solides-q013`, `solides-q015`, `solides-q016` et `solides-q021`. Les questions `solides-q029`, `solides-q033-v2` et `math-solides-multi-001` ajoutaient trois contextes d’aquarium avec remplissage partiel et conversion en litres. Les contextes ne sont pas strictement identiques, mais la stratégie reste très proche : calculer ou retrouver un volume d’eau dans un pavé droit puis convertir.

### Correction de diversité

`solides-q029` a été transformée en problème inverse : la base et le volume d’eau sont connus, l’élève doit retrouver la hauteur d’eau. Le barème distingue la conversion 45 L = 45 000 cm³, l’aire de base 1 800 cm² et la hauteur 25 cm. Le format est désormais une réponse construite à 3 points, avec critères explicites et analyse IA obligatoire. L’identifiant est conservé pour ne pas casser les références de progression.

Les deux autres problèmes d’aquarium sont conservés : ils permettent de travailler le remplissage aux trois quarts et la hauteur d’eau obtenue à partir d’une distance au bord.

## 3. Grandeurs : couverture à compléter

Les questions `proportion-q003` et `proportion-q004` vérifient l’application directe des formules d’aire et de périmètre. Les problèmes contextualisés de l’allée intérieure et des offres promotionnelles introduisent davantage de choix de méthode. Le travail restant doit privilégier les dimensions manquantes, les figures composées/décomposées, les changements d’unités et la comparaison de stratégies, plutôt que multiplier les calculs directs.

## 4. Conséquences pour le générateur

Aucun changement de structure du générateur n’est introduit dans cette version. Le profil de `solides-q029` est mis à jour pour refléter un point de tâche simple et deux points de tâche complexe. La question reste une réponse construite et doit passer par l’analyse IA obligatoire dans le parcours concerné.

Les contraintes du générateur (41 questions, trois livrets, règles calculatrice et plafond de 15 % du livret 1) sont conservées. Elles devront être re-simulées avec le script de qualité avant chaque évolution du générateur.

## 5. Contrôles et limites

À vérifier : total de questions inchangé (841 au total, 264 en mathématiques), identifiant conservé, barème de 3 points, profil de tâche totalisant 3 points, syntaxe JavaScript, cohérence des versions et intégrité ZIP.

Limite : l’audit de couverture est une analyse pédagogique de la banque et non une validation externe item par item. Les constructions papier nécessitent toujours une observation humaine ; aucune reconnaissance automatique des tracés n’est annoncée.
