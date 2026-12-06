# Audit transversal des liens de remédiation — V15.3.0

Date : 06/12/2026

## 1. Périmètre

Audit exécuté sur les **832 exercices** réellement présents dans `index.html`, dans les quatre matières et les 35 chapitres. La fonction de navigation `courseSectionIndexForQuestion()` a été exécutée pour chaque objet question, avec son chapitre et sa matière réels. Le contrôle porte sur la cible calculée au moment de l'ouverture du cours depuis un exercice.

## 2. Résultats après corrections

| Mécanisme de ciblage | Questions | Part |
|---|---:|---:|
| Correspondance explicite question → section | 222 | 26,7 % |
| Règle contextuelle sur la consigne | 342 | 41,1 % |
| Correspondance par compétence | 202 | 24,3 % |
| Exception éditoriale question par question V15.3.0 | 66 | 7,9 % |
| **Total** | **832** | **100 %** |

- **832/832** questions obtiennent un index de section valide.
- **0** index négatif ou supérieur au nombre de sections du chapitre.
- **0** question ne retombe désormais sur la section générique par défaut faute de correspondance.
- Les 66 exceptions éditoriales comprennent 54 corrections de repli par compétence, 9 anciens retours par défaut et 3 règles contextuelles remplacées après lecture de la consigne.
- Les correspondances explicites déjà introduites en V15.0.0, V15.1.0 et V15.2.0 sont conservées.

## 3. Corrections éditoriales apportées

Les corrections ci-dessous rapprochent la cible de la notion réellement évaluée. Les numéros de question sont ceux de l'ordre des questions dans le chapitre.


### Français — Compréhension à l’écoute (`ecoute`)
- Q30 → section 5 (« 5 · S’entraîner avec une piste audio ») — Consigne d’écoute : fais lire le script à voix haute sans regarder le texte. La personne qui lit peut ouvrir le script ci-des…

### Français — Organisation et cohérence des textes (`organisation`)
- Q9 → section 5 (« 5 · Progression et système des temps ») — Dans un récit, le plus-que-parfait indique souvent…
- Q14 → section 2 (« 2 · Titres, paragraphes et documents visuels ») — Dans un dialogue, les tirets et les guillemets servent notamment à…

### Français — Vocabulaire, lexique et intention des textes (`vocabulaire`)
- Q2 → section 2 (« 2 · Relations lexicales ») — Quel est l’antonyme de « provisoire » ?
- Q4 → section 2 (« 2 · Relations lexicales ») — Quel mot appartient au champ lexical de la peur ?
- Q8 → section 2 (« 2 · Relations lexicales ») — Quel couple est composé de synonymes proches dans le contexte « observer attentivement » ?
- Q11 → section 1 (« 1 · Le sens en contexte ») — Quel outil aide à comprendre un mot technique défini dans un document ?

### Mathématiques — Calcul littéral et équations (`algebre`)
- Q14 → section 4 (« 4 · Développer et factoriser ») — Quelles expressions sont équivalentes à 3(x + 2) ? Sélectionne toutes les bonnes réponses.

### Mathématiques — Statistiques et traitement de données (`donnees`)
- Q10 → section 2 (« 2 · Effectif total et fréquence ») — Dans une enquête, 18 élèves sur 30 préfèrent le bus. Combien n’ont pas choisi le bus ?
- Q14 → section 5 (« 5 · Mode, étendue et majorité ») — Voici les valeurs : 4, 6, 6, 7, 9. Quelles affirmations sont vraies ? Sélectionne toutes les bonnes réponses.
- Q17 → section 2 (« 2 · Effectif total et fréquence ») — Dans une classe de 24 élèves, 9 viennent à vélo. Complète les indicateurs.
- Q21 → section 2 (« 2 · Effectif total et fréquence ») — Dans une enquête menée auprès de 40 élèves, 10 choisissent le vélo, 18 le bus et les autres la marche. Combien d'élèves chois…

### Mathématiques — Nombres, numération et divisibilité (`nombres`)
- Q2 → section 2 (« 2 · Comparer sans se faire piéger ») — Complète : 4,08 … 4,8
- Q6 → section 2 (« 2 · Comparer sans se faire piéger ») — Quelle affirmation est correcte ?
- Q16 → section 1 (« 1 · La valeur dépend de la place ») — Une randonnée mesure 18,75 km. Après 6,8 km parcourus, quelle distance reste-t-il ?
- Q22 → section 1 (« 1 · La valeur dépend de la place ») — Un club achète 8 ballons à 17,50 € chacun et 12 chasubles à 6,25 € chacune. Il reçoit une réduction de 15 € sur le total. Le …

### Mathématiques — Grandeurs, mesures et proportionnalité (`proportion`)
- Q9 → section 5 (« 5 · Pourcentages et échelles ») — Après une hausse de 10 %, un prix de 50 € devient…
- Q20 → section 5 (« 5 · Pourcentages et échelles ») — Un article coûte 80 €. Son prix augmente de 15 %. De combien d'euros augmente-t-il ?
- Q23 → section 5 (« 5 · Pourcentages et échelles ») — Un article coûte 80 €. Son prix augmente de 15 %. Quel est le nouveau prix ?

### Mathématiques — Solides, vues, patrons et volumes (`solides`)
- Q3 → section 3 (« 3 · Cylindre, cône et boule ») — Quel solide possède deux bases circulaires parallèles ?

### Sciences — L’air, l’eau et le sol (`air-eau-sol`)
- Q1 → section 1 (« 1 · L’air est un mélange de gaz ») — Quelles affirmations à propos de l’air sont correctes ?
- Q5 → section 7 (« 7 · Mettre en évidence la masse, le volume et la pression de l’air ») — Une bouteille contenant de l’air est fermée hermétiquement alors qu’elle est chaude. En refroidissant, elle se déforme vers l…
- Q9 → section 6 (« 6 · Comprendre les échanges entre l’eau, l’air et le sol ») — Quelles observations montrent que l’eau peut exercer une pression ?

### Sciences — La démarche scientifique (`demarche`)
- Q1 → section 6 (« 6 · Variables et expérience équitable ») — Deux plantes identiques reçoivent la même quantité d’eau. Une seule reçoit de la lumière. Quelle variable est étudiée ?
- Q2 → section 6 (« 6 · Variables et expérience équitable ») — Pourquoi utiliser deux plantes semblables au départ ?
- Q3 → section 2 (« 2 · Formuler une hypothèse ») — Quelle phrase correspond à une hypothèse ?
- Q5 → section 6 (« 6 · Variables et expérience équitable ») — Dans une expérience, on change uniquement la quantité de lumière reçue par deux plantes. Pourquoi garder les autres condition…
- Q6 → section 2 (« 2 · Formuler une hypothèse ») — Quelle phrase est une hypothèse testable ?
- Q11 → section 6 (« 6 · Variables et expérience équitable ») — Quel est le rôle d’un témoin dans une expérience ?
- Q16 → section 3 (« 3 · Construire un protocole ») — 🧪 Mission : tester un matériau isolant Une classe souhaite vérifier si un manchon en laine permet de conserver plus longtemps…
- Q17 → section 3 (« 3 · Construire un protocole ») — Mission : vérifier une affirmation scientifique Une élève affirme : « Le sel fait fondre la glace plus vite. » Tu dois prépar…
- Q18 → section 1 (« 1 · Observer et formuler une question ») — Remets les étapes d’une investigation dans un ordre logique.
- Q21 → section 1 (« 1 · Observer et formuler une question ») — Associe chaque élément de la démarche à sa fonction.
- Q22 → section 3 (« 3 · Construire un protocole ») — Mission : enquêter sur un protocole mal conçu Un groupe veut vérifier si la lumière favorise la croissance des plantes. Voici…

### Sciences — Les êtres humains et l’environnement (`environnement`)
- Q8 → section 1 (« 1 · Relations entre les êtres vivants ») — Associe chaque niveau à un exemple.
- Q9 → section 3 (« 3 · Pressions humaines ») — Un parc veut installer un éclairage nocturne puissant près d’une mare. Identifie un risque pour les êtres vivants et propose …

### Sciences — Histoire de la vie et des sciences (`histoire`)
- Q3 → section 3 (« 3 · Temps géologique et frises ») — Classe ces dates de la plus ancienne à la plus récente.
- Q6 → section 3 (« 3 · Temps géologique et frises ») — Quel outil représente les événements dans l’ordre de leur déroulement au cours du temps ?
- Q9 → section 4 (« 4 · Les connaissances scientifiques évoluent ») — Associe chaque démarche à son statut.
- Q12 → section 4 (« 4 · Les connaissances scientifiques évoluent ») — Quel mot désigne une explication provisoire que l’on cherche à vérifier ?

### Sciences — Matière, mélanges et transformations (`matiere`)
- Q3 → section 1 (« 1 · États de la matière ») — Quel état est facilement compressible ?
- Q5 → section 1 (« 1 · États de la matière ») — Quel état de la matière possède un volume propre mais prend la forme du récipient ?
- Q12 → section 6 (« 6 · Interpréter une expérience ou un graphique ») — 🧪 Mission : interpréter la courbe de chauffage de l’eau pure Au laboratoire, un groupe chauffe progressivement de la glace pi…
- Q13 → section 4 (« 4 · Corps purs et mélanges ») — Pourquoi l’huile flotte-t-elle généralement sur l’eau ?
- Q22 → section 3 (« 3 · Température et changements d’état ») — À pression normale, à quelle température l’eau pure bout-elle approximativement ?

### Néerlandais — Tekstbegrip – comprendre un texte (`lezen`)
- Q2 → section 2 (« 2. Utiliser les mots interrogatifs ») — Hoe gaat Emma naar school?
- Q8 → section 3 (« 3. Repérer les indices et les négations ») — Lees: « Sara spaart al drie maanden voor een fiets. » Wat weten we zeker ?
- Q15 → section 1 (« 1. Lire une première fois pour comprendre la situation ») — Welke titel past bij een tekst over afval sorteren en recycleren ?

### Néerlandais — Lezen – textes et documents du quotidien (`lezen-a2`)
- Q8 → section 1 (« 1. Identifier le document ») — Wat is het doel van een uitnodiging?
- Q13 → section 3 (« 3. Reconnaître les formulations équivalentes ») — Lis : « Ik heb honger, maar geen dorst. » De quoi la personne a-t-elle envie ?
- Q21 → section 4 (« 4. Vérifier les détails pratiques ») — Associe les informations pratiques.
- Q24 → section 3 (« 3. Reconnaître les formulations équivalentes ») — Associe les indications de direction.
- Q31 → section 3 (« 3. Reconnaître les formulations équivalentes ») — Associe les expressions de quantité à leur sens.
- Q35 → section 2 (« 2. Lire la consigne avant de chercher ») — Associe les mots interrogatifs à la question correspondante.

### Néerlandais — Werkwoorden in de tegenwoordige tijd (`present`)
- Q4 → section 4 (« 4. Mémoriser les verbes irréguliers fréquents ») — Wat betekent « Ik ben moe » ?

### Néerlandais — Schrijven – messages et textes courts (`schrijven-a2`)
- Q12 → section 3 (« 3. Utiliser des structures fiables ») — Welke zin is een goede reden?
- Q15 → section 3 (« 3. Utiliser des structures fiables ») — Welke tijd gebruik je om over een gebeurtenis gisteren te vertellen?

### Néerlandais — Spreken – présenter et décrire (`spreken`)
- Q7 → section 2 (« 2. Utiliser des phrases modèles ») — Welke uitdrukking geeft een mening?
- Q8 → section 4 (« 4. Soigner la prise de parole ») — Hoe vraag je om een woord te herhalen?
- Q9 → section 2 (« 2. Utiliser des phrases modèles ») — Welke zin beschrijft een gewoonte?

### Néerlandais — Woordenschat – dagelijks leven (`woordenschat`)
- Q8 → section 2 (« 2. Organiser les mots par thèmes ») — Waar koop je brood ?
- Q10 → section 2 (« 2. Organiser les mots par thèmes ») — Kies het juiste vervoermiddel: « Ik reis over het water. »

### Néerlandais — Zinsbouw en ontkenning (`zinsbouw`)
- Q4 → section 1 (« 1. Le verbe conjugué en deuxième position ») — Dans « Zij leest een boek », quel est le verbe ?
- Q9 → section 3 (« 3. Distinguer niet et geen ») — Vul aan: « Ik drink … koffie, maar thee. »
- Q10 → section 5 (« 5. De volgorde controleren – vérifier l’ordre des mots ») — Kies de juiste zin.
- Q14 → section 1 (« 1. Le verbe conjugué en deuxième position ») — Vul aan: « … ga je morgen? Naar Brussel. »

## 4. Points de vigilance résiduels

- 202 questions continuent d'utiliser une correspondance par compétence. Le ciblage est techniquement valide et a été conservé lorsque la compétence et la section associée restent cohérentes ; cette méthode est moins fine qu'une ancre individuelle.
- Une question intégrée peut mobiliser plusieurs notions. La cartographie choisit une section principale de remédiation et ne prétend pas représenter toutes les connaissances mobilisées.
- Les sections de cours sont ciblées par leur index dans `lessonSections`. Toute réorganisation de ces sections doit donc être suivie d'un nouveau contrôle des correspondances explicites et éditoriales.
- Le test d'exécution dans un navigateur réel, avec vérification visuelle du défilement et de la mise en évidence de la section, reste à effectuer après déploiement.

## 5. Intégrité pédagogique et fonctionnelle

- Aucun énoncé, choix de réponse, réponse attendue, corrigé, barème ou grille de correction n'a été modifié.
- Aucun identifiant d'exercice, de chapitre ou de compétence n'a été supprimé.
- Aucun changement de schéma Supabase ni migration de données n'est requis.
- Les profils, tentatives, réussites et données de progression ne sont pas modifiés par cette version.

## 6. Contrôles techniques

- Extraction et analyse des données intégrées : 832 exercices, 35 chapitres.
- Exécution automatisée de la fonction de ciblage sur les 832 questions.
- Vérification des bornes de chaque index par rapport au nombre réel de sections du chapitre.
- Contrôle des métadonnées de version : pied de page, `VERSION.txt`, manifeste et cache du service worker.
- Contrôle syntaxique des scripts intégrés et de la fonction Edge à effectuer avant livraison.
- La fonction Supabase n'a pas été déployée et aucun appel réel à OpenAI n'a été effectué depuis cet environnement.

## 7. Configuration OpenAI

Le modèle par défaut de `correct-writing` devient `gpt-6-luna`, cohérent avec le modèle précédemment choisi pour le projet. Le secret `OPENAI_MODEL` permet toujours de le remplacer. Pour les modèles GPT-6, la requête Responses utilise `reasoning.effort` (défaut `medium`) et n'envoie pas de paramètre `temperature`, conformément aux recommandations de migration OpenAI. Pour les autres modèles configurés, le réglage de température historique reste utilisé.

Le modèle `gpt-6-luna` prend en charge Responses API et Structured Outputs. Le déploiement de la fonction Edge et la validation authentifiée restent à réaliser dans le projet Supabase du propriétaire.
