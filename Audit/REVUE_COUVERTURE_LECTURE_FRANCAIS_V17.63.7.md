# V17.63.7 — Revue de couverture de la lecture en Français

Date : 21/12/2026  
Base analysée : archive complète V17.63.6.  
Périmètre : banque Français, taxonomie des questions et générateur `buildLongFrenchExam()` / `startFrench95Exam()`.

## 1. Résultat de l'inventaire

La banque Français contient 310 questions réparties dans huit chapitres.

| Chapitre | Questions | QCM | Réponses rédigées (`written`) | Réponses construites (`text`) |
|---|---:|---:|---:|---:|
| Comprendre un récit et un dossier documentaire | 45 | 33 | 11 | 1 |
| Grammaire, classes et fonctions | 29 | 21 | 7 | 1 |
| Conjugaison, accords et système des temps | 29 | 21 | 7 | 1 |
| Orthographe grammaticale, lexicale et ponctuation | 29 | 21 | 7 | 1 |
| Produire un texte : raconter, informer et argumenter | 55 | 21 | 34 | 0 |
| Compréhension à l'écoute | 81 | 36 | 44 | 1 |
| Organisation et cohérence des textes | 21 | 12 | 8 | 1 |
| Vocabulaire, lexique et intention des textes | 21 | 13 | 7 | 1 |
| **Total** | **310** | **178** | **125** | **7** |

Dans le chapitre Lecture, les 45 questions se répartissent en 33 QCM (73,3 %), 11 réponses rédigées avec barème (24,4 %) et une réponse construite (2,2 %). Ce constat concerne la banque d'entraînement, pas la pondération de l'épreuve officielle.

## 2. Compétences repérées dans le chapitre Lecture

Les libellés de compétence présents dans les 45 questions couvrent notamment :

- prélever et organiser les informations explicites ;
- inférer et interpréter les informations implicites ;
- justifier une interprétation par des indices ;
- comprendre la cohérence et l'organisation du récit ;
- analyser, croiser et confronter plusieurs documents ;
- lire sélectivement un dossier documentaire ;
- organiser et synthétiser un récit.

La banque couvre donc plusieurs opérations de lecture, du prélèvement à la confrontation de documents. Les libellés sont toutefois hétérogènes : certaines compétences apparaissent sous plusieurs formulations proches. Les effectifs par libellé ne doivent dès lors pas être interprétés comme des effectifs fiables par compétence normalisée.

## 3. Structure des deux générateurs d'examen

### Examen pédagogique long

`buildLongFrenchExam()` construit 40 questions en deux blocs de 20 :

- bloc 1 : 10 questions d'écoute, 6 questions sur un récit de fiction et 4 questions de lecture ;
- bloc 2 : 6 questions sur un dossier documentaire, 4 questions d'organisation/vocabulaire, une production longue et 9 questions de préparation à l'écriture.

La composition en nombre de questions est fixe, mais le total de points peut varier selon les items tirés et leurs barèmes. Il ne faut donc pas présenter cet examen comme un total fixe sans contrôle du tirage concerné.

### Simulation « Format CE1D 2026 »

`startFrench95Exam()` construit 23 questions pour 95 points :

- écoute : 10 questions, réparties sur 16 points ;
- fiction : 6 questions, réparties sur 27 points ;
- dossier documentaire : 6 questions, réparties sur 17 points ;
- production écrite : une tâche de 35 points.

La production écrite sélectionnée est explicitement `fr37-redaction-critique-lecture-01`. Le code vérifie que son barème natif et la somme de sa grille valent chacun 35 points. Les trois autres blocs sont répartis arithmétiquement sur leurs totaux respectifs.

## 4. Points d'attention pédagogiques

1. **Lecture autonome :** le chapitre d'entraînement est encore dominé par les QCM (33/45). Les réponses rédigées sont présentes, mais la banque gagnerait à proposer davantage de tâches où l'élève doit sélectionner un indice, le citer ou le reformuler, puis expliquer explicitement le lien avec sa réponse.
2. **Croisement documentaire :** la compétence est présente, mais la revue des seuls libellés ne permet pas de confirmer que chaque question oblige réellement à confronter plusieurs documents. Une vérification qualitative des supports et des questions reste nécessaire.
3. **Normalisation :** harmoniser les identifiants et libellés de compétences avant de calculer des quotas fiables. Ne pas fusionner automatiquement des compétences simplement parce que leurs intitulés se ressemblent.
4. **Examen pédagogique long :** distinguer clairement le nombre de questions, le nombre de points et la nature de l'épreuve. La composition de 40 questions est un choix de l'application ; elle ne constitue pas à elle seule une reproduction du format officiel 2026.
5. **Simulation 2026 :** la tâche longue à 35 points est maintenant sélectionnée et contrôlée. Les pondérations des autres blocs sont des répartitions internes de l'application ; elles ne doivent pas être présentées comme le détail officiel des points par compétence sans appui dans le guide de correction.

## 5. Suite recommandée

La prochaine intervention pédagogique devrait porter sur un petit lot ciblé de questions de lecture à réponse construite, adossées à des supports identifiables, avec un barème analytique simple (indice pertinent, interprétation, justification du lien). Avant toute création, vérifier que les supports et les tâches existantes ne couvrent pas déjà le même objectif. Prioriser la qualité et l'authenticité des tâches plutôt que l'augmentation brute du nombre de questions.

## 6. Limites de cette revue

Cette revue est un inventaire de la banque et une lecture du code de génération. Elle ne constitue pas une relecture intégrale des 310 questions, une mesure psychométrique, une comparaison exhaustive avec tous les livrets officiels, ni une passation avec des élèves. Aucun contenu actif, corrigé, barème, audio ou donnée de progression n'a été modifié dans cette version.
