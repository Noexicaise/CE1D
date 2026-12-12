# Confrontation détaillée du français au CE1D officiel — V16.20.0

Date : 07/12/2026  
Base : V16.19.0 ; évolution applicative V16.20.0.  
Sources prioritaires : questionnaire et guide de correction officiels CE1D Français 2026 ; 2025 en référence secondaire.

## 1. Sources consultées et pondération

- `2026_quest.txt` et `2026_corr.txt` : questionnaire, portefeuille et guide de passation/correction officiels.
- `2025_quest.txt` et `2025_corr.txt` : consultation secondaire pour la variété des tâches d’écriture.
- `index.html` V16.19.0 : banques de questions, dossiers fiction/documentaires, taxonomies et générateur de l’examen long.
- Les années sont pondérées dégressivement : 2026 priorité 5, 2025 priorité 4, puis 2024 priorité 3, 2023 priorité 2 et 2022 priorité 1. Cette version approfondit 2026 et utilise 2025 uniquement comme complément.

## 2. Profil officiel 2026 vérifié

Le guide officiel décrit deux blocs de 100 minutes :

- Bloc 1 : écoute et compréhension du récit de fiction.
- Bloc 2 : lecture sélective et orientée d’un dossier informatif, puis tâche d’écriture.

La table des compétences du guide associe :

- Écoute, questions 1 à 7 : dégager et présenter des informations explicites et implicites. La description de la tâche ajoute la vérification d’hypothèses et la reformulation du sens global.
- Récit de fiction : informations explicites (11, 12a, 12b, 14, 16), implicites (8, 10, 13b, 15, 17, 18, 19, 20), sens global (9), anaphores (21), sens lexical en contexte (13a).
- Dossier informatif : questions 22 à 29, dans la compétence « élaborer des significations » et les tâches de repérage, vérification, sélection, comparaison et mise en relation.
- Écriture : courriel à l’auteur de la nouvelle ; avis explicite (positif, négatif ou nuancé), trois arguments différents développés avec références à l’histoire, 150 à 200 mots, cohérence, organisation, adaptation à la situation et correction linguistique.

Le sujet 2026 comporte 29 questions numérotées réparties entre écoute, récit et dossier, auxquelles s’ajoute la tâche longue d’écriture. Le guide de correction fixe un total de 95 points, dont 35 pour l’écriture ; les barèmes applicatifs de 15 points sont des barèmes internes et ne reproduisent pas cette pondération officielle. Le guide officiel (pages 6–7 du guide de correction) détaille les compétences de lecture, d’écoute et d’écriture ; le guide de passation (pages 5–9) précise les deux blocs de 100 minutes et les deux diffusions de la piste audio.

## 3. Confrontation à la banque applicative

### 3.1 Écoute

La banque `ecoute` contient 30 items : 15 prélèvements d’informations, 5 inférences, 5 sens global et 5 stratégies d’écoute/reformulation. Le générateur sélectionne désormais 10 items avec une couverture minimale de 4/2/2/2 pour ces quatre catégories, puis équilibre les niveaux dans chaque catégorie.

**Limite majeure conservée et explicitée dans l’écran d’examen :** l’activité s’appuie sur un script lu par la synthèse vocale de l’appareil. Elle ne reproduit pas l’enregistrement radio standardisé de l’épreuve officielle, ni nécessairement une voix, une prosodie et une qualité sonore identiques pour tous les élèves. Le format reste un entraînement de compréhension orale.

### 3.2 Récit de fiction

Deux récits originaux sont disponibles, chacun avec six questions. Le premier couvre prélèvement, inférence, cohérence et justification ; le second couvre inférence, cohérence, narrateur, chronologie et justification. Six questions sont sélectionnées sur un récit par passation.

Le profil officiel comprend en plus le sens global, les anaphores et le sens lexical en contexte. Pour éviter que ces dimensions dépendent uniquement du hasard, les quatre questions complémentaires de lecture du bloc 1 sont maintenant stratifiées : une question de prélèvement, une d’inférence, une de cohérence et une de justification. Le bloc 2 garantit en outre une question de sens lexical et une question de cohésion/anaphore parmi les quatre items complémentaires d’organisation/vocabulaire.

**Écart assumé :** les six questions de récit et les quatre questions complémentaires sont originales ; la simulation ne reproduit pas les 14 items officiels ni leur barème. Les questions complémentaires restent identifiées comme telles dans l’interface.

### 3.3 Dossier informatif

Les deux dossiers originaux comportent chacun huit tâches. Leurs taxonomies couvrent prélèvement, lecture de données, croisement de documents, synthèse, vérification d’énoncés et sélection de la source pertinente. Le générateur conserve obligatoirement les tâches de vérification et de sélection de source, puis choisit quatre autres tâches du dossier. Cette architecture est fonctionnellement proche des opérations de lecture sélective du CE1D, sans reprendre les documents officiels.

### 3.4 Production écrite

**Défaut identifié dans V16.19.0 :** les trois tâches candidates à l’examen long imposaient soit 120–150 mots et deux arguments, soit une suite narrative de 100–130 mots. Aucune ne correspondait pleinement à la tâche 2026 (courriel, avis explicite, trois arguments développés, références à l’histoire, 150–200 mots).

**Correctif V16.20.0 :** ajout de trois tâches originales longues, chacune avec un barème analytique sur 15 points :

- q041 : courriel à l’auteur de la nouvelle lue ; avis libre ; trois arguments développés avec références au récit ; 150–200 mots. C’est la variante la plus proche du profil 2026.
- q042 : courriel argumentatif à la direction sur une proposition d’amélioration de la vie scolaire ; trois arguments ; 150–200 mots.
- q043 : amplification d’une scène du récit ; cohérence narrative et maintien du point de vue ; 150–200 mots. Cette variante narrative est également prévue parmi les formes possibles par le guide officiel 2026 ; la tâche effectivement publiée en 2026 est, elle, argumentative.

Le générateur choisit désormais une tâche longue parmi q041–q043. Les barèmes de 15 points sont propres à Cap CE1D : ils évaluent les mêmes grandes dimensions mais ne reprennent pas la grille officielle de 35 points, ni son indicateur de lisibilité manuscrite (l’application recueille une réponse saisie au clavier). Les deux premières sont argumentatives et la troisième narrative : la distribution donne une priorité majoritaire à la famille de tâches persuasive/argumentative tout en préservant la diversité. Les questions q021, q022 et q029 restent disponibles dans l’entraînement, mais ne servent plus de tâches longues de l’examen.

Les tâches q041 et q043 réaffichent le récit sélectionné au bloc 1 pour que l’élève puisse s’y référer au moment d’écrire. Les critères distinguent position, arguments, développement, organisation, cohérence, longueur et langue. Les réponses alternatives restent recevables.

## 4. Composition de la simulation applicative : écart transparent

La simulation française reste à 40 questions :

| Bloc | Contenu applicatif | Écart au format officiel 2026 |
|---|---|---|
| 1 (100 min) | 10 écoute + 6 récit + 4 lecture complémentaire | 4 questions complémentaires en plus du profil officiel |
| 2 (100 min) | 6 dossier + 4 organisation/vocabulaire + 1 tâche longue + 9 préparations à l’écriture | Questions pédagogiques supplémentaires ; volume et barème différents |

La simulation ne doit donc pas être présentée comme une reproduction exacte ou une épreuve officielle blanche certifiée. Les libellés existants le précisent ; la limite de la synthèse vocale est désormais explicitée.

## 5. Contrôles effectués

- 43 questions dans le chapitre rédaction après ajout des trois tâches.
- Identifiants q041–q043 uniques ; barèmes de 15 points chacun.
- Les tâches argumentatives q041 et q042 comportent trois arguments et une longueur de 150–200 mots ; q043 est une amplification narrative de 150–200 mots avec critères narratifs.
- Le générateur sélectionne uniquement q041–q043 comme tâche longue.
- Couverture de compétences garantie pour les 10 questions d’écoute et les 4 questions complémentaires de lecture/vocabulaire.
- Questions des autres matières inchangées ; anciennes questions françaises conservées.
- JavaScript, manifeste, version, service worker et archive contrôlés.

## 6. Limites

Audit statique du contenu et du code. Pas de test E2E navigateur/mobile, pas d’appel réel OpenAI/Supabase, pas de passation avec élèves, ni de validation enseignante des nouveaux barèmes. L’équivalence pédagogique n’est pas certifiée. La piste d’écoute enregistrée et standardisée reste à produire si l’on veut rapprocher davantage les conditions de passation.

Aucun profil, historique de progression, seuil de maîtrise, badge, configuration OpenAI, paramètre Supabase/RLS ou donnée élève n’a été modifié.
