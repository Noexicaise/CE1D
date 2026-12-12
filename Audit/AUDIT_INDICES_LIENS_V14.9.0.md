# Audit pédagogique — V14.9.0

Date : 06/12/2026

## 1. Périmètre et volume

- Questions examinées : **832** (français 199, mathématiques 255, sciences 152, néerlandais 226).
- Indices distincts présents dans les données : **339**.
- Formulations génériques récurrentes identifiées dans les familles principales : **465** questions (le mécanisme de remplacement est appliqué à l’affichage).
- Les indices déjà spécifiques sont conservés en première intention.

## 2. Amélioration des indices

- Le premier indice combine désormais la matière, le type d’exercice, le contexte de la question et la compétence ciblée.
- Un deuxième indice progressif est proposé à la demande. Il précise une démarche de résolution sans révéler la réponse attendue.
- Les conseils de mathématiques insistent sur le choix de la propriété, les unités et les vérifications ; ceux de sciences sur la distinction entre observation, mesure et interprétation ; ceux de français sur la preuve textuelle et l’inférence ; ceux de néerlandais sur les mots porteurs de sens et l’ordre des mots.
- Les types ordering, matching, multi, numeric/table et written disposent de démarches spécifiques.

### Formulations les plus répétées dans la banque initiale

- 151 × « Lis attentivement la consigne et repère les mots utiles. »
- 108 × « Repère les données utiles et applique la méthode du cours. »
- 85 × « Relis la consigne et repère les indices précis dans le document. »
- 39 × « Repère les mots importants de la consigne et mobilise la règle présentée dans le cours. »
- 28 × « Repère les indices utiles, puis relie-les à la notion scientifique. »
- 27 × « Repère les informations utiles et appuie-toi sur les indices du document. »
- 27 × « Repère ce que la consigne demande, puis note les données utiles avant de commencer. »
- 13 × « Repère les données utiles. Écris une étape par ligne, indique les unités et termine par une vérification ou une phrase de conclusion. »
- 12 × « Prépare un plan rapide avant de rédiger. »
- 8 × « Commence par identifier les éléments du solide ou les dimensions utiles. »
- 4 × « Repère ce qui est observé et relie-le à la propriété étudiée. »
- 2 × « La somme des trois angles d’un triangle est 180°. »

## 3. Liens entre exercices et notions du cours

- La remédiation s’appuie désormais sur un index explicite couvrant **750 questions sur 832** (compétence → section) et sur des règles de chapitre / mots-clés pour les **82 autres questions** (compétences plus larges en grammaire, orthographe et trois chapitres de sciences).
- Les sections de cours possèdent un identifiant stable dans le DOM ; le lien cible directement la section correspondante et la met en évidence.
- Les compétences génériques (notamment grammaire, orthographe et plusieurs modules de néerlandais) utilisent des règles complémentaires basées sur le contenu de la consigne.
- Le lien conserve le repli vers le début du cours si la section n’est pas présente dans un rendu particulier.

### Limites pédagogiques

- La cartographie par compétence améliore la précision mais ne signifie pas que chaque question a fait l’objet d’une validation individuelle par un enseignant.
- Pour les compétences larges, une règle fondée sur les mots de la consigne peut encore nécessiter un ajustement manuel après essais.
- Les liens doivent être vérifiés en situation sur des exemples variés de chaque matière, notamment les chapitres où une compétence couvre plusieurs sous-notions.

## 4. Fonctionnalités conservées

- Analyse IA des 153 questions avec grille d’auto-correction (activation effective conditionnée au déploiement de la fonction Edge `correct-writing` sur Supabase).
- Correction IA des productions écrites, avec consentement explicite et session parent authentifiée.
- Cartes de réussite harmonisées et navigation V14.8.1.
- Aucun changement des 832 questions, des réponses attendues, des barèmes ou des données de progression.

## 5. Contrôles à la livraison

- Vérifier la syntaxe des scripts JavaScript et la validité JSON des données embarquées.
- Vérifier l’alignement de toutes les métadonnées de version.
- Tester dans le navigateur les deux niveaux d’indices et les liens de cours sur plusieurs chapitres par matière.
- Tester l’analyse IA après déploiement Supabase dans une session parent authentifiée.
- Aucun test Gemini/Supabase réel n’est possible depuis l’environnement de préparation.
