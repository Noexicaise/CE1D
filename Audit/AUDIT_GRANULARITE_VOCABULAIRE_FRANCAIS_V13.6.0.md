# Audit de granularité – Vocabulaire, lexique et intention des textes

**Version : 13.6.0 – 6 décembre 2026**  
**Chapitre :** Français – `vocabulaire`  
**Périmètre :** 15 exercices existants, sans création ni suppression de question.

## 1. Inventaire

Le chapitre contient 15 exercices : 13 QCM, une réponse construite courte (`q009`) et une production écrite avec barème de trois points (`q014`). Les exercices couvrent le sens en contexte, les relations lexicales, la morphologie, les champs lexicaux, le registre et l'intention de l'auteur.

## 2. Regroupement retenu

| Compétence | Exercices | Nombre |
|---|---|---:|
| Comprendre le sens et les nuances des mots en contexte | q001, q002, q005, q008, q010, q014 | 6 |
| Comprendre la formation des mots et utiliser les outils lexicaux | q003, q009, q011, q012 | 4 |
| Analyser la valeur des mots, le registre et l'intention de l'auteur | q004, q006, q007, q013, q015 | 5 |

Chaque question reçoit une compétence principale. Aucun exercice n'est dupliqué dans le calcul d'une autre compétence. Les identifiants génériques antérieurs sont conservés dans `competencySourceId`.

## 3. Délimitation avec les autres chapitres

- **Lecture :** la compréhension d'un texte mobilise le vocabulaire, mais le chapitre `vocabulaire` isole ici le savoir-faire lexical (sens, formation, nuance, registre et valeur des mots). La compétence de lecture reste centrée sur la construction du sens global, les informations, les inférences et les indices documentaires.
- **Organisation des textes :** les connecteurs et les relations logiques/chronologiques sont suivis dans `organisation`. Le chapitre lexical ne reprend pas ces items ; il traite le sens et l'effet des mots.
- **Production écrite :** la capacité à choisir un vocabulaire adapté intervient dans la rédaction, mais le chapitre `redaction` évalue la planification, le contenu, la cohésion et la révision du texte produit. Le chapitre lexical vérifie les ressources de langue en tant que telles.

Ces domaines se renforcent mutuellement sans justifier la fusion de leurs suivis.

## 4. Correction IA des écrits – état constaté

Le code de la version précédente prévoit une fonction Supabase `correct-writing` appelée via `supabase.functions.invoke`. La correction IA est facultative et déclenchée après confirmation explicite ; la consigne, le barème et la réponse sont transmis à Google Gemini via Supabase. L'interface affiche notamment une appréciation, les points forts, les améliorations, un conseil, un score indicatif, des remarques par critère et des corrections ciblées. Le code précise que ce score ne remplace pas une correction enseignante.

Cette version ne modifie pas le module IA, son endpoint, ses conditions d'accès ni son traitement des données. Le score IA n'est pas automatiquement intégré aux tentatives ou au calcul des réussites par compétence. Le chapitre lexical comporte une question rédigée (`q014`) avec barème ; l'audit ne prétend pas que cette question est automatiquement transmise au module IA dans les exercices ordinaires. L'intégration IA des productions longues reste à distinguer du suivi automatisé des QCM.

## 5. Suivi des réussites

Le chapitre `vocabulaire` est ajouté au moteur de suivi par compétence déjà utilisé en mathématiques et dans les chapitres français consolidés. Les règles existantes sont inchangées : trois dernières tentatives contenant réellement la compétence, pondérations 1/2/3, seuils configurables de 75 % ou 85 %, minima configurables de deux ou trois tentatives, examens blancs exclus. Le chapitre n'est confirmé que si toutes ses compétences sont confirmées.

Les tentatives anciennes qui ne portaient que l'identifiant générique `fr_vocabulaire` ne sont pas redistribuées artificiellement. Elles restent dans l'historique.

## 6. Limites et recommandations

- Le regroupement est équilibré (4 à 6 exercices) mais reste un suivi d'entraînement, pas une certification externe.
- La question `q014` est la seule production longue de ce chapitre ; son évaluation dépend du barème disponible et ne doit pas être assimilée à une mesure exhaustive de la compétence lexicale.
- La correction IA doit rester formative, explicite et transparente. Un score IA indicatif ne doit pas être utilisé comme vérité de référence ni fusionné silencieusement avec le score de tentative.
- Les prochaines améliorations devraient porter sur la traçabilité du retour IA (statut, date, critères et retour) et sur la distinction entre auto-évaluation, correction IA et validation humaine, sans changer le calcul des réussites sans décision pédagogique explicite.

## 7. Contrôles

- 15/15 questions classées exactement une fois.
- Répartition : 6 / 4 / 5 ; aucun groupe ne comporte moins de quatre exercices.
- Identifiants d'origine préservés dans `competencySourceId`.
- Module IA non modifié.
- Aucune donnée de progression, aucun profil et aucune donnée Supabase utilisateur supprimés.
