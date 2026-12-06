# Audit et évolutions ergonomiques — V14.7.0

## Périmètre

Reprise de la V14.6.0 fournie par l'utilisateur. La version V14.6.0 a été déclarée testée avec succès par l'utilisateur. Cette livraison traite les six remarques fonctionnelles communiquées : temps de révision, mise en ordre, consigne en néerlandais, qualité des indices, accès au cours lié à une lacune et navigation entre matières/chapitres.

## 1. Temps de révision

Le calcul est désormais éligible uniquement lorsque l'espace élève actif est `studentPage-activity` (théorie/exercices d'une matière) ou `studentPage-exams` (examens blancs). Les pages d'accueil, de progrès, de badges, de profil, les menus parent et les autres écrans ne sont pas comptabilisés.

Un suivi d'activité (clic, saisie, clavier, pointeur ou interaction tactile) maintient la session active. Après 90 secondes sans interaction, le compteur cesse d'ajouter du temps. Les périodes où l'onglet est masqué sont exclues. Les intervalles sont bornés et le repère temporel est réinitialisé lors des changements de page afin de ne pas ajouter le temps passé dans les menus.

Les compteurs historiques sont réinitialisés à la première ouverture de V14.7.0 (`trackingVersion: 2`). L'ancien modèle additionnait le temps de toute la session, y compris les menus et l'accueil ; il est impossible de séparer rétroactivement ces durées. Ce choix est sans conséquence sur les tentatives, les réussites ou les profils.

## 2. Mise en ordre

Audit des six exercices `ordering` présents dans la banque :
- Démarche scientifique : observation/question → hypothèse → protocole → réalisation/mesures → interprétation/conclusion.
- Reproduction : production des cellules reproductrices → rencontre → fécondation → développement de l'embryon.
- Filtration : pliage du filtre → mise en place et humidification → positionnement de l'entonnoir → versement du mélange.
- Respiration : nez/bouche → trachée → bronches → poumons.
- Cycle de l'eau : évaporation → condensation → précipitations → ruissellement/infiltration.
- Histoire de la vie : 500 Ma → 200 Ma → 65 Ma → aujourd'hui.

Le modèle de réponse stocke pour chaque élément son rang final ; le moteur de correction compare ces rangs et le corrigé affiche les éléments triés par rang croissant. Les six réponses sont cohérentes. Aucun tableau de correspondance n'a été inversé sur la seule base du souvenir de la capture : les captures 2 et 3 n'étaient pas jointes au fichier transmis dans ce fil.

## 3. Consignes néerlandaises

Ajout d'un bloc de consigne visible dans les exercices et examens en néerlandais, adapté au chapitre : compréhension orale, lecture, vocabulaire, conjugaison, construction de phrases, production écrite, expression orale et interaction. Les tâches d'écoute précisent d'écouter le message avant de répondre ; les activités orales indiquent de préparer puis prononcer la réponse. Les champs de réponse libres utilisent des libellés néerlandais lorsque c'est pertinent.

## 4. Indices

Lorsque l'indice stocké était une formule générique, le rendu fournit désormais une aide adaptée au type d'exercice : ordre logique, associations, analyse indépendante des propositions, calcul et unités, construction d'une réponse rédigée, preuve textuelle ou distinction observation/interprétation en sciences. Les indices spécifiques existants restent prioritaires.

Cette amélioration est une première couche de contextualisation ; elle ne remplace pas un audit éditorial individuel des 832 indices.

## 5. Lien vers le cours

Chaque exercice propose « Revoir la notion du cours liée à cet exercice ». Le brouillon de la session est enregistré avant l'ouverture de la théorie. L'élève peut revenir sur l'onglet Exercices et reprendre sa session en cours.

Limite : le lien ouvre la fiche du chapitre associé, pas encore un paragraphe précis par sous-compétence. Le balisage fin des points de cours nécessite un référentiel explicite entre chaque question et un identifiant de section de leçon.

## 6. Navigation

Ajout d'un fil d'Ariane dans l'en-tête des leçons et exercices avec :
- sélecteur de matière ;
- sélecteur de chapitre dans la matière courante ;
- accès direct à la vue « Toutes les matières ».

Les contrôles existants de chapitre précédent/suivant et de retour aux chapitres sont conservés.

## 7. Contrôles

- Banque JSON analysée avec succès.
- Effectifs inchangés : français 199, mathématiques 255, sciences 152, néerlandais 226, total 832.
- Les six réponses `ordering` ont des rangs uniques couvrant `0..n-1` et des séquences plausibles vérifiées.
- Les trois scripts JavaScript intégrés passent `node --check`.
- Métadonnées de version contrôlées : pied de page, `VERSION.txt`, manifeste et cache du service worker.
- Intégrité de l'archive ZIP contrôlée.

## Limites de validation

Aucun test navigateur automatisé, aucune session Supabase réelle et aucun test d'interface mobile n'ont été exécutés dans cet environnement. L'utilisateur avait confirmé que les parcours V14.6.0 étaient fonctionnels ; cette version ajoute des changements d'interface et de comptage qui nécessitent un nouveau passage de test. Les captures 2 et 3 ne sont pas disponibles dans les pièces jointes visibles de ce fil.
