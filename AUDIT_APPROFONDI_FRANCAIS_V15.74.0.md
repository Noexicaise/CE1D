# Audit approfondi du français — V15.74.0

**Date : 7 décembre 2026**  
**Base examinée :** archive Cap-CE1D V15.73.0  
**Périmètre :** banque `DATA.fr`, ajouts dynamiques, théorie des huit chapitres, classification des exercices, examen blanc français et module d'écoute.  
**Nature :** audit statique du code et des documents de suivi. Aucun appel à Supabase ou à OpenAI ; aucun test navigateur réel.

## 1. Synthèse exécutive

La matière française dispose d'une base substantielle : 199 questions dans `DATA.fr`, auxquelles le module `FR_VARIETY_QUESTIONS` ajoute neuf activités au chargement, soit 208 activités proposées à l'élève. Les huit chapitres couvrent lecture, grammaire, conjugaison, orthographe, rédaction, écoute, organisation et vocabulaire.

La quantité n'est toutefois pas une preuve de conformité. Les principales limites sont :
1. l'examen blanc français de 40 questions n'isole pas explicitement une véritable tâche de lecture sélective d'un dossier informatif ;
2. les dix questions de rédaction sont sélectionnées aléatoirement parmi un chapitre qui mélange QCM préparatoires et productions écrites : l'examen ne garantit donc pas une tâche longue unique et structurée ;
3. l'écoute repose sur la synthèse vocale du navigateur, et non sur un enregistrement audio standardisé ;
4. les neuf activités ajoutées dynamiquement ne sont pas prises en compte par le générateur de l'examen blanc long, qui sélectionne directement dans `DATA.fr` ;
5. les cours sont des synthèses utiles, mais ne constituent pas encore partout des parcours d'apprentissage complets avec prérequis, démonstrations, exemples gradués, erreurs fréquentes et transfert ;
6. la banque reste fortement dominée par les QCM.

**Décision :** conserver la banque et l'architecture actuelles. Ne pas supprimer ni réinitialiser de données. Corriger d'abord la conception de l'examen blanc, puis enrichir les parcours théoriques et les tâches authentiques.

## 2. Inventaire vérifié dans le code

| Chapitre | Questions `DATA.fr` | Formats principaux |
|---|---:|---|
| Lecture | 35 | 33 choix, 1 texte court, 1 production écrite |
| Grammaire | 23 | 21 choix, 1 texte court, 1 production écrite |
| Conjugaison | 23 | 21 choix, 1 texte court, 1 production écrite |
| Orthographe | 23 | 21 choix, 1 texte court, 1 production écrite |
| Rédaction | 35 | 21 choix, 14 productions écrites |
| Écoute | 30 | 26 choix, 1 texte court, 3 productions écrites |
| Organisation | 15 | 12 choix, 1 texte court, 2 productions écrites |
| Vocabulaire | 15 | 13 choix, 1 texte court, 1 production écrite |
| **Total** | **199** | **168 choix, 7 réponses texte, 24 productions écrites** |

Le module `FR_VARIETY_QUESTIONS` ajoute neuf activités :
- lecture : 3 (association, mise en ordre, réponse construite) ;
- rédaction : 2 productions écrites ;
- organisation : 2 (mise en ordre, association) ;
- vocabulaire : 2 (association, réponse construite).

Après injection, le total atteint 208 activités. La répartition globale documentée devient 168 QCM/choix, 9 réponses courtes, 3 associations, 2 mises en ordre et 26 productions écrites. Les 26 productions écrites ne se trouvent pas toutes dans le seul chapitre rédaction.

## 3. Analyse par domaine

### 3.1 Lecture — base solide, tâche documentaire à rendre plus authentique

Le cours distingue explicite/implicite, informations essentielles/secondaires, récit de fiction, dossier informatif, fait/opinion/hypothèse. Les 35 questions comprennent des réponses ouvertes, et l'audit historique V10.48.0 a déjà corrigé des dépendances à des énoncés absents et des ambiguïtés.

À renforcer :
- proposer de vrais dossiers composés de plusieurs documents complémentaires (article, tableau, graphique, témoignage, affiche, extrait réglementaire) ;
- demander de repérer, comparer, croiser et reformuler des informations provenant de documents différents ;
- faire justifier les inférences par des indices identifiables ;
- distinguer explicitement lecture intégrale du récit et lecture sélective/orientée du dossier.

Le nombre de questions seul ne permet pas de certifier la représentativité de ces tâches.

### 3.2 Écoute — bonne base de scripts, simulation audio non standardisée

Le chapitre contient 30 questions et un cours sur la préparation de l'écoute, le sens global, la prise d'informations, l'inférence et la reformulation.

Le code extrait le script caché dans la question et utilise `SpeechSynthesisUtterance` avec une voix française disponible sur l'appareil (préférence fr-BE si disponible, sinon autre voix française), à un débit demandé de 0,92.

Limites :
- la voix, la prononciation, le débit réel et la prosodie varient selon le navigateur et l'appareil ;
- la synthèse vocale n'est pas un fichier audio identique pour toutes les élèves ;
- la disponibilité de la voix dépend du système et du chargement des voix ;
- l'expérience ne reproduit pas encore les conditions d'une écoute officielle standardisée.

Priorité : produire des fichiers audio originaux et stables, avec voix, débit, pauses et niveau sonore contrôlés. Prévoir une première écoute globale et une seconde écoute, lorsque le format pédagogique le permet.

### 3.3 Production écrite — quantité intéressante, transfert à sécuriser

Le chapitre rédaction comprend 35 questions dans la banque principale, dont 14 tâches `written`, plus deux productions écrites injectées dynamiquement. Les autres questions sont en majorité des QCM de préparation.

Les audits V10.49.0, V15.41.0 et V15.42.0 ont déjà documenté les barèmes, la correction IA et la prévention de la double pénalisation. Le correcteur IA fournit un retour formatif ; son score indicatif n'est pas automatiquement intégré au moteur des réussites.

À renforcer :
- distinguer les tâches d'entraînement ciblées des productions longues autonomes ;
- proposer des sujets complets avec destinataire, intention, genre, contexte et documents sources ;
- ajouter une étape de planification, un brouillon, une révision guidée et une version finale ;
- évaluer séparément contenu, organisation/cohérence, adaptation à la situation et correction de la langue, selon le barème explicite ;
- garder les formulations alternatives recevables et éviter qu'une faute de langue efface des points de contenu.

La validation adulte reste nécessaire pour toute reconnaissance de maîtrise d'une production complexe.

### 3.4 Grammaire et orthographe — couverture large mais suivi trop agrégé

Les chapitres comptent chacun 23 questions. Les audits V13.7.0 et V13.9.0 ont volontairement maintenu un suivi global, car certains sous-domaines étaient trop peu représentés pour créer des mesures fiables.

À renforcer avant de modifier les identifiants :
- ajouter des exercices contextualisés dans des phrases et textes ;
- enrichir les fonctions syntaxiques et les phrases complexes ;
- étoffer ponctuation, négation et orthographe lexicale ;
- distinguer la reconnaissance d'une règle de sa mobilisation autonome dans un texte.

Ne pas fractionner artificiellement le suivi par compétence tant que chaque sous-domaine ne dispose pas d'un nombre et d'une variété suffisants d'items.

### 3.5 Conjugaison — base utile, vérifier la mobilisation en contexte

Les 23 questions couvrent construction des formes verbales, valeurs des temps/chronologie et accords. L'audit V13.8.0 a établi une classification cohérente en trois groupes.

À renforcer : réécriture de passages, cohérence des temps dans un récit, accord en contexte et correction d'un texte plutôt que choix isolé de formes.

### 3.6 Organisation des textes — bonne taxonomie, transfert à développer

Le cours présente les structures narrative, descriptive, informative, explicative, argumentative, injonctive et dialoguée, ainsi que titres, paragraphes, tableaux et organisateurs.

À renforcer : faire travailler ces structures sur des documents complets et dans des productions réelles, plutôt que multiplier les questions de reconnaissance de définition.

### 3.7 Vocabulaire — base fonctionnelle, enrichir les nuances

Le cours couvre sens en contexte, synonymie/antonymie, familles, champs lexicaux, préfixes et suffixes.

À renforcer : polysémie, sens figuré, connotation, registre, précision, reformulation et choix lexical dans un contexte de rédaction. Garder la distinction entre compétence lexicale et compréhension globale du texte.

## 4. Audit de l'examen blanc français

La fonction `buildLongFrenchExam()` construit 40 questions en quatre lots :
- bloc 1 : 10 questions du chapitre écoute + 10 du chapitre lecture ;
- bloc 2 : 10 questions des chapitres organisation/vocabulaire + 10 du chapitre rédaction.

La structure suit partiellement l'esprit des deux blocs et les domaines lecture/écoute/écriture des épreuves récentes. Toutefois, elle présente trois écarts significatifs.

### Écart A — absence de lot dédié au dossier informatif

Le bloc 2 tire les dix questions de lecture sélective dans `organisation` et `vocabulaire`, et non dans une banque explicitement identifiée « dossier informatif ». Ces questions peuvent mobiliser des documents, mais le code ne garantit pas la présence d'un portefeuille documentaire cohérent et de questions qui croisent plusieurs sources.

**Correction recommandée :** créer un lot `dossier_informatif` constitué de dossiers originaux complets, chaque dossier comprenant ses documents liés et un ensemble d'items dépendants de ce même portefeuille.

### Écart B — lot rédaction aléatoire et hétérogène

Les dix questions du lot rédaction sont tirées au hasard parmi 35 activités, dont 21 QCM préparatoires et 14 productions écrites. Le générateur ne garantit donc ni une tâche longue finale, ni un genre imposé, ni un dossier source, ni un barème de production unique. Il peut aussi sélectionner plusieurs productions longues au lieu d'une tâche structurée.

**Correction recommandée :** construire le bloc écriture autour d'une tâche authentique obligatoire, avec consigne complète, documents si nécessaire, espace de rédaction et barème critérié. Les autres items de préparation doivent rester des exercices d'entraînement, pas être mélangés à la tâche certificative.

### Écart C — pondération des années non appliquée

Les métadonnées `sourcePeriod` de la banque française sont regroupées en trois libellés génériques : 85 questions « priorité CE1D 2025-2026 », 39 questions « Socles de compétences – priorité CE1D 2025-2026 » et 75 questions « Banque initiale – référentiel pédagogique ». Elles ne permettent pas d'identifier précisément une origine 2022, 2023, 2024, 2025 ou 2026 pour chaque item.

En outre, `buildLongFrenchExam()` effectue un tirage aléatoire dans les chapitres concernés et ne reprend pas la logique de pondération par `sourcePeriod` présente dans le sélecteur générique.

**Correction recommandée :** attribuer une provenance précise à chaque item inspiré d'une session (année, livret, tâche, compétence), puis appliquer les poids documentaires convenus lors de la sélection. Les contenus originaux doivent être distingués des items directement analysés à partir d'une session. La pondération ne doit jamais être interprétée comme une pondération de points de l'examen.

### Écart D — activités dynamiques ignorées

Le générateur long sélectionne directement dans `DATA.fr.chapters`. Les neuf activités ajoutées par `FR_VARIETY_QUESTIONS` ne sont pas incluses dans ce pool. Ce n'est pas une perte de données, mais la banque exécutée et la banque utilisée par l'examen ne sont pas identiques.

**Correction recommandée :** décider explicitement quelles activités complémentaires sont admissibles à l'examen, puis construire un pool unique réconcilié, avec identifiants stables et contrôle des doublons.

### Proposition de blueprint cible

| Partie | Format cible | Finalité |
|---|---|---|
| Bloc 1 — Écoute | Une situation audio complète + questions variées | Sens global, explicite, implicite, hypothèses, reformulation |
| Bloc 1 — Fiction | Un récit autonome + questions ouvertes et ciblées | Compréhension globale, personnages, chronologie, inférences, justification |
| Bloc 2 — Dossier informatif | Un portefeuille multi-documents + questions de croisement | Lecture sélective, comparaison, synthèse, fiabilité et mise en relation |
| Bloc 2 — Écriture | Une production autonome longue | Intention, destinataire, genre, contenu, cohérence, langue et présentation |

Les nombres d'items et le barème précis seront définis après confrontation détaillée des livrets officiels 2022–2026 ; ils ne doivent pas être inventés à partir du seul nombre actuel de questions.

## 5. Théorie et parcours d'apprentissage

Les huit chapitres possèdent déjà une synthèse théorique HTML. Elles donnent des repères pertinents mais sont courtes (environ 1 200 à 1 900 caractères de texte visible par chapitre, selon le chapitre). Elles ne doivent pas être considérées comme des cours exhaustifs.

Chaque compétence devra suivre une progression :
1. objectif d'apprentissage formulé pour l'élève ;
2. explication structurée et vocabulaire essentiel ;
3. exemple résolu avec raisonnement explicité ;
4. contre-exemple ou piège fréquent ;
5. exercice guidé ;
6. exercice autonome ;
7. tâche de transfert sur un document ou une production complète ;
8. bilan de maîtrise et remédiation ciblée.

Le cours doit être accessible avant les exercices correspondants, mais l'élève doit aussi pouvoir revenir à la théorie depuis une erreur ou une correction.

## 6. Priorités de réalisation proposées

| Priorité | Chantier | Motif |
|---|---|---|
| P0 | Reconcevoir l'examen blanc français | Écarts structurels avec les tâches authentiques |
| P1 | Créer de vrais dossiers informatifs | Compétence centrale insuffisamment isolée |
| P1 | Garantir une production écrite longue | Le générateur actuel mélange QCM et écrits |
| P1 | Stabiliser l'écoute audio | Synthèse vocale variable selon appareil |
| P2 | Enrichir les cours par compétence | Les synthèses actuelles sont trop condensées |
| P2 | Ajouter des tâches ouvertes contextualisées | Réduire la domination des QCM |
| P3 | Revoir la granularité grammaire/orthographe | Seulement après enrichissement des banques |

## 7. Protection des données et compatibilité

- Aucun profil, historique, résultat, réussite ou progrès n'est supprimé.
- Aucun changement Supabase, aucune migration et aucune modification RLS.
- Aucun appel API OpenAI, Gemini ou Supabase effectué.
- Aucun changement des identifiants de compétence ou des barèmes.
- L'audit ne modifie pas les questions existantes.

## 8. Limites de validation

Cet audit est un examen statique du code et des rapports historiques présents dans l'archive V15.73.0. Il ne constitue pas encore une confrontation exhaustive item par item avec les livrets officiels 2022–2026, ni un test navigateur ou une validation enseignante. Les constats de structure du générateur et de formats sont directement vérifiés dans le code ; les recommandations pédagogiques sont des décisions de conception à valider avant implémentation.

## 9. Décision de version

V15.74.0 est une version d'audit documentaire et de diagnostic. Aucun changement de contenu ou de comportement de l'application n'est introduit. La prochaine version fonctionnelle devra commencer par le blueprint de l'examen blanc français et la création du véritable dossier informatif.
