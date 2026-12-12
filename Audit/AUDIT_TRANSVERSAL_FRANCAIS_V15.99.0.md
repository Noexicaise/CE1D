# Audit transversal de la matière français — V15.99.0

## 1. Périmètre et méthode

Audit statique de la structure des huit banques de français, après les audits individuels V15.94 à V15.98. Contrôles effectués : volumes, répartition des niveaux, formats de réponses, points, compétences déclarées, unicité des identifiants, cohérence des niveaux entre la question et sa taxonomie, cohérence des barèmes des réponses rédigées, présence des contenus théoriques et cohérence des priorités affichées.

## 2. Vue d'ensemble des banques

| Domaine | Questions | Découverte | Application | Approfondissement | Points cumulés |
|---|---:|---:|---:|---:|---:|
| Lecture | 35 | 9 | 17 | 9 | 38 |
| Grammaire | 23 | 7 | 14 | 2 | 25 |
| Conjugaison | 23 | 8 | 12 | 3 | 26 |
| Orthographe | 23 | 8 | 11 | 4 | 27 |
| Rédaction | 38 | 7 | 15 | 16 | 151 |
| Écoute | 30 | 5 | 17 | 8 | 37 |
| Organisation | 15 | 5 | 9 | 1 | 19 |
| Vocabulaire | 15 | 5 | 6 | 4 | 17 |
| **Total** | **202** | **54** | **101** | **47** | **340** |

La distribution globale est de 26,7 % Découverte, 50,0 % Application et 23,3 % Approfondissement. Elle donne une dominante d'application, avec des exercices de consolidation et de transfert. La banque de rédaction est la plus fortement orientée vers l'approfondissement, ce qui est cohérent avec la complexité des productions attendues.

## 3. Formats de réponse

- Lecture : 33 QCM, 1 réponse construite courte, 1 réponse rédigée avec barème.
- Grammaire, conjugaison et orthographe : chacune 21 QCM, 1 réponse construite courte et 1 réponse rédigée avec barème.
- Rédaction : 21 QCM méthodologiques et 17 productions écrites avec barème.
- Écoute : 26 QCM, 3 réponses rédigées et 1 réponse construite courte.
- Organisation : 12 QCM, 2 réponses rédigées et 1 réponse construite courte.
- Vocabulaire : 13 QCM, 1 réponse rédigée et 1 réponse construite courte.

Les réponses rédigées de la banque conservent une évaluation analytique et le circuit de correction assistée par IA déjà audité. Les QCM méthodologiques de la banque « rédaction » ne remplacent pas les productions écrites : les deux formats sont distingués.

## 4. Compétences et couverture

La lecture est structurée en cinq compétences distinctes (inférer, justifier, cohérence, prélever, documents). La conjugaison distingue formes, accords et temps. La rédaction distingue organisation, développement, adaptation, cohésion, révision et planification. L'écoute distingue prélèvement, compréhension globale, stratégie et inférence. L'organisation distingue liens, structuration et cohésion. Le vocabulaire distingue sens, intention et formation des mots.

Point de vigilance : les banques de grammaire et d'orthographe utilisent encore un identifiant de compétence général par domaine (`fr_grammaire` et `fr_orthographe`). Le routage éditorial question par question affine déjà la catégorisation de plusieurs items, mais l'identifiant de compétence transmis dans les données reste peu granulaire. Il serait utile, dans une version ultérieure, de décliner ces compétences en sous-compétences stables (classes/fonctions, phrase et propositions, accords, homophones, ponctuation, lexique), puis de vérifier les tableaux de bord et les règles de remédiation avant de modifier les identifiants.

## 5. Priorités pédagogiques affichées

La configuration attribue une priorité très élevée à la lecture et à la rédaction ; une priorité élevée à la grammaire, la conjugaison, l'orthographe, l'écoute et l'organisation ; une priorité importante au vocabulaire. Cette hiérarchie est cohérente avec les rôles décrits dans l'application, mais elle ne doit pas être interprétée comme une pondération officielle de l'épreuve ni comme une fréquence statistique calculée sur les sessions CE1D.

Les banques initiales ne portent pas systématiquement une année d'épreuve officielle. La pondération dégressive 2026 → 2022 ne leur est donc pas appliquée artificiellement. Elle reste à appliquer aux contenus dont la session d'origine est identifiée.

## 6. Constats et décisions

1. Les huit domaines sont présents et disposent d'un contenu théorique non vide.
2. Les 202 identifiants de questions sont uniques.
3. Aucun décalage n'a été détecté entre le niveau de difficulté d'une question et le niveau déclaré dans sa taxonomie.
4. Les barèmes des réponses rédigées contrôlés sont cohérents avec le total de points annoncé.
5. La dominante Application est équilibrée par des items de découverte et d'approfondissement.
6. Les banques courtes (vocabulaire et organisation, 15 items chacune) offrent une couverture plus limitée que lecture et rédaction ; elles ne doivent pas être considérées comme exhaustives à elles seules.
7. La granularité des compétences de grammaire et d'orthographe constitue la principale amélioration structurelle recommandée.

Aucune modification de contenu pédagogique, de barème, de profil, de progression ou de paramètre Supabase/RLS n'a été nécessaire dans cette version : l'audit transversal conduit à consigner les constats et à préparer un chantier de granularité des compétences, plutôt qu'à changer des données sans audit d'impact.

## 7. Limites

Il s'agit d'un audit statique du contenu et de sa configuration. Il ne constitue ni une validation psychométrique, ni une mesure de difficulté réelle auprès d'élèves, ni une certification de conformité officielle. Les distracteurs et les niveaux devront encore être éprouvés par des enseignants et des passations pilotes. Aucun appel au modèle IA, test navigateur réel, test E2E ou test d'intégration Supabase n'a été réalisé dans cette version.
