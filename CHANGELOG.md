## Version 9.5.0 — Taxonomie et étiquettes filtrables

- Mise en place d'un référentiel de taxonomie versionné (`DATA.taxonomy`) avec huit dimensions : matière, domaine, thème, niveau, priorité CE1D, type d'exercice, type de théorie et étape pédagogique.
- Ajout de métadonnées structurées sur les 24 chapitres, les 366 questions et les sections détaillées de théorie.
- Classification des exercices par compétence, thèmes, difficulté et format de réponse (QCM, numérique, réponse construite, choix multiples, tableau, etc.).
- Classification des contenus théoriques par nature pédagogique : notion/vocabulaire, explication, règle/propriété, méthode, exemple guidé, erreur fréquente et élément à mémoriser.
- Ajout de pastilles colorées sur les cartes de chapitres, les bandeaux de leçon, les sections de théorie et les questions.
- Chaque pastille porte `data-filter-dimension` et `data-filter-value` : les futurs filtres pourront exploiter directement ces identifiants stables, sans analyser les libellés affichés.
- Les priorités CE1D restent renseignées pour les modules mathématiques selon la classification existante ; les autres matières portent la valeur `unrated` plutôt qu'une priorité inventée.
- Aucun filtre interactif n'est activé dans cette version : le modèle de données et les marqueurs d'interface sont préparés pour leur ajout ultérieur.

## Version 9.4.0 — Refonte des tuiles et théorie enrichie
- Correction du conteneur de domaines qui héritait à tort de la grille de cartes `chapter-grid`, cause du chevauchement visible sur la page Matières.
- Grille de modules stabilisée avec colonnes `minmax(0,1fr)`, largeur maximale, retours à la ligne et adaptation mobile.
- Nouvelle bannière de leçon inspirée de la référence fournie : code du module, numéro, titre, pastilles thématiques colorées et priorité CE1D.
- Développement pédagogique des neuf chapitres : explications structurées, exemples guidés, pièges fréquents, méthodes et mini-questions interactives avec feedback.
- Contenus enrichis inclus dans les fiches imprimables.
- Questions conservées à l'identique (141 au total) pour isoler et valider cette évolution de l'interface et de la théorie.
- Version, README et cache service worker synchronisés.

## Version 9.3.0 — Mathématiques : tableaux interactifs
- Ajout de six exercices à tableau multi-cellules dans MATH-04, MATH-06 et MATH-08.
- Correction automatique des cellules numériques avec tolérance décimale.
- Ajout de schémas SVG pour les coordonnées et la lecture d'un diagramme statistique.
- Prise en charge du nouveau format dans les entraînements et les examens chronométrés.
- Mise à jour de VERSION.txt, README.md et du cache du service worker.


## Version 9.2.0 — Mathématiques : formats de réponse variés
- Ajout de 18 activités originales dans les 9 modules de mathématiques : sélection multiple et réponse construite.
- Le moteur corrige désormais les réponses QCM, numériques, textuelles normalisées et les sélections multiples, dans les entraînements et les examens chronométrés.
- Les fiches imprimables présentent les nouvelles questions avec des cases à cocher ou des espaces de réponse.
- Conservation de la structure V9.1.0, des priorités CE1D et des fonctionnalités des autres matières.
# Journal des modifications

## V8.3.3
- Extension de la collection de 16 à 40 badges.
- Ajout de badges liés à la progression, la régularité, la maîtrise des matières, les résultats et les examens blancs.
- Les conditions sont calculées à partir des données de progression existantes ; aucune migration Supabase n'est nécessaire.

V8.3.2
- Ajout d'une sous-navigation dans « Groupes & défis » : « Mes groupes » et « Messages ».
- Affichage d'un compteur de messages non lus, global et par groupe.
- Détection des nouveaux messages par actualisation automatique toutes les 30 secondes lorsque l'application est visible.
- Les messages d'un groupe sont marqués comme lus lorsque l'élève ouvre le groupe ou actualise la conversation.
- Les repères de lecture sont stockés localement sur l'appareil et par profil élève ; aucun changement SQL n'est requis.

# Changelog

## V8.3.1
- Refonte de la page « Mes réussites » : badges plus grands, organisés par catégories et mieux répartis sur la page.
- Affichage des badges déjà obtenus et des badges encore à débloquer, avec explication de chaque condition.
- Ajout de nouveaux objectifs : régularité, moyenne, exploration des matières, chapitres maîtrisés et examens blancs.
- Suppression des raccourcis « Mon entraînement personnalisé » et « Fiches théorie en PDF » de la page des réussites.

# Journal des versions — Cap CE1D 2027

## V8.3.0 — 4 décembre 2026

- Réorganisation de l’espace parent avec un menu dédié : vue d’ensemble, résultats et compétences, historiques, référentiel/calendrier, paramètres et sauvegarde.
- Présentation des profils élèves revue en lignes/cartes responsive : code, avatar et actions ne se chevauchent plus ; accès direct à la réinitialisation du PIN conservé.
- Correction du référentiel : seuil de réussite affiché en **gras à 60 %**.
- Calendrier CE1D 2027 complété : langues modernes écrit le 18 juin, oral du 18 au 24 juin, mathématiques le 21 juin, français le 22 juin et sciences le 23 juin.
- Conservation de la navigation parent/enfant et des corrections multi-profils de V8.2.0.


## V8.2.0 — 4 décembre 2026

- Correction du rafraîchissement du tableau de bord parent lors du changement d’élève : statistiques, résultats par matière, compétences et historiques sont recalculés à partir du profil actif.
- Ajout de l’action « Réinitialiser le PIN » pour chaque accès élève activé. Le parent définit un nouveau PIN ; seul son hash est conservé côté serveur via la fonction `student-access`.
- Clarification de la navigation : « Vers l’espace enfant » depuis l’espace parent et « Retour à l’espace parent » depuis le profil élève consulté par un parent.
- Ajout d’une vue de profil en lecture seule lorsque le parent consulte l’espace élève.
- Ajout d’une synthèse de résultats officiels agrégés pour 2023 et 2024, avec les limites des données affichées et un lien vers les archives officielles.
- Ajout d’un récapitulatif des objectifs/chapitres de révision par matière, basé sur les contenus déjà présents dans l’application.
- Ajout du calendrier CE1D 2027 avec les dates officiellement confirmées à ce jour : mathématiques le 21 juin et français le 22 juin. Les autres dates restent explicitement à confirmer.
- Mise à jour du cache du service worker pour forcer le chargement de la nouvelle version.

## V8.1.1 — 4 décembre 2026

- Messagerie de groupe réellement intégrée.
- Réactions, signalements, blocage individuel et modération parentale/du responsable.

## V8.1.0 — 4 décembre 2026

- Communication encadrée dans les groupes privés.
- Modération, signalement et contrôle parental des fonctionnalités sociales.

## V9.0.0 — Refonte pédagogique Mathématiques (première livraison)

- Remplacement du contenu mathématique existant par 9 modules structurés : nombres, calcul numérique, calcul littéral, géométrie plane, solides, grandeurs/proportionnalité, fractions, statistiques et probabilités.
- Cours théoriques enrichis, méthodes, propriétés, formules et erreurs à surveiller.
- 108 questions originales de type CE1D avec réponses, explications, niveaux de difficulté, compétences, indices et remédiation.
- Évaluation mathématique équilibrée sur les 9 chapitres (18 questions, 35 minutes).
- Examen blanc complet ajusté à 48 questions sur les 4 matières (100 minutes), deux questions par chapitre.
- Conservation des identifiants historiques des cinq anciens chapitres mathématiques : nombres, fractions, proportion, géométrie et données. Le chapitre proportionnalité est remplacé par le chapitre plus large grandeurs, mesures et proportionnalité, en conservant l’identifiant historique `proportion` pour préserver les progressions.
- Aucune modification du schéma Supabase ni de la configuration du projet.

## 9.1.0 – Refonte pédagogique et interface Mathématiques
- Refonte visuelle des parcours matières : domaines mieux hiérarchisés, cartes structurées et états de progression visibles.
- Ajout d’étiquettes de priorité CE1D à la théorie et aux questions de mathématiques, avec légende et avertissement sur leur caractère estimatif.
- Ajout d’exercices à réponse numérique libre dans les neuf modules de mathématiques, avec correction et tolérance de saisie.
- Compatibilité des réponses numériques avec les évaluations chronométrées et les examens blancs.
