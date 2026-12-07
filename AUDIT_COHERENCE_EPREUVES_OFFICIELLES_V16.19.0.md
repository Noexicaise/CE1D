# Audit de cohérence avec les épreuves officielles CE1D — V16.19.0

Date : 07/12/2026  
Base applicative : V16.18.0, contrôlée puis clarifiée en V16.19.0.  
Périmètre : confrontation des formats longs de l’application avec les guides officiels de français 2022–2026 présents dans le corpus de travail ; vérification secondaire des repères de format mathématiques déjà documentés ; qualification explicite des limites pour les sciences et le néerlandais.

## 1. Sources effectivement consultées

- `2022_corr.txt`, `2023_corr.txt`, `2024_corr.txt`, `2025_corr.txt`, `2026_corr.txt` : guides de passation/correction français, extraits de PDF officiels.
- `2022_quest.txt` à `2026_quest.txt` : questionnaires français correspondants.
- `AUDIT_CE1D_MATH_2022_CONFRONTATION_V15.6.0.md` et `COMPARAISON_FORMATS_CE1D_MATH_2022_2026_V15.7.0.md` : analyses antérieures présentes dans le projet. Les PDF officiels de mathématiques cités par ces anciens rapports ne sont pas présents dans le répertoire courant ; leurs détails ne sont donc pas revalidés directement dans cet audit.
- `index.html` V16.18.0 : générateurs et libellés applicatifs.

Les années officielles sont pondérées de manière dégressive pour l’interprétation : 2026 priorité maximale, 2025 ensuite, puis 2024, 2023 et 2022. Les cinq années restent utiles pour comprendre l’évolution, mais les modalités anciennes ne sont pas prises comme modèle principal de 2027.

## 2. Évolution officielle du français : organisation des blocs

| Année | Bloc 1 / Livret 1 | Bloc 2 / Livret 2 | Durée constatée |
|---|---|---|---|
| 2022 | Écoute + récit de fiction | Écriture + dossier informatif | 2 × 100 min |
| 2023 | Récit de fiction + dossier informatif | Écoute + écriture | 2 × 100 min |
| 2024 | Dossier informatif + écriture | Écoute + récit de fiction | 2 × 100 min |
| 2025 | Récit de fiction + dossier informatif | Écoute + écriture | 2 × 100 min |
| 2026 | Écoute + récit de fiction | Dossier informatif + écriture | 2 × 100 min |

Constat : les grandes familles de tâches se maintiennent (écoute, récit, dossier informatif, écriture), mais leur répartition entre les deux blocs varie selon les sessions. Le format 2026 est le repère prioritaire pour préparer 2027 ; il ne faut pas transformer l’ordre d’une session antérieure en règle immuable.

## 3. Confrontation au générateur français actuel

Le format long de l’application comporte 40 questions originales en deux blocs de 100 minutes :

- Bloc 1 : 10 questions d’écoute, 6 questions liées à un récit de fiction et 4 questions de lecture générale.
- Bloc 2 : 6 questions sur un dossier documentaire, 4 questions de langue, 1 tâche longue de rédaction et 9 questions préparatoires sur les méthodes d’écriture.

### Correspondances
- La présence de l’écoute et du récit dans le premier bloc, puis du dossier informatif et de l’écriture dans le second, suit les grandes lignes de l’organisation officielle 2026.
- Le découpage temporel en deux blocs de 100 minutes correspond au guide 2026 consulté.
- Les supports de fiction et les dossiers sont originaux ; le générateur choisit un support et les questions associées.
- La tâche écrite est évaluée par un barème et une correction IA obligatoire ; cela constitue une modalité applicative, pas une certification d’équivalence avec la grille officielle.

### Écarts à ne pas masquer
- Les 4 questions de lecture générale du bloc 1 ne sont pas une catégorie explicitement annoncée comme telle dans le guide officiel 2026.
- Les 9 questions préparatoires à la rédaction sont des exercices d’apprentissage ajoutés par l’application ; elles ne doivent pas être présentées comme neuf tâches officielles d’écriture.
- Le dossier, le récit, l’audio et les questions sont originaux : ils ne reproduisent pas le portefeuille documentaire ni les supports de l’épreuve officielle.
- Le nombre de questions, les points et le barème total de la sélection ne sont pas ceux du sujet officiel.
- Le générateur utilise une stratification de difficulté et une diversité de tâches propres à l’application ; ces règles ne sont pas des quotas officiels.

Conclusion : l’application est **structurellement inspirée du format 2026**, mais son examen long est une simulation d’entraînement, pas une reproduction fidèle ou un sujet officiel blanc certifié.

## 4. Repères mathématiques : prudence documentaire

Les rapports antérieurs du projet décrivent une évolution du format mathématique : 2 blocs de 100 minutes en 2022–2023, puis 3 livrets (15 + 85 + 100 minutes) en 2024–2026, avec un premier livret sans calculatrice et un plafond de 15 % du total. Le générateur applicatif actuel propose 41 questions, 3 livrets et les mêmes durées, avec calculatrice interdite au livret 1 et autorisée ensuite.

Cette correspondance de structure est cohérente avec les rapports antérieurs, mais **les guides mathématiques officiels cités ne sont pas présents dans le corpus courant**. Les affirmations sur les modalités 2022–2026 sont donc reprises comme antécédents documentaires du projet, et non comme une nouvelle vérification primaire dans cette version. Le total de points de l’application est explicitement distinct du barème officiel.

## 5. Sciences et néerlandais

Le corpus officiel ouvert dans ce dossier ne contient pas les guides officiels de sciences ni de néerlandais. Les formats applicatifs (sciences 30 questions / 100 + 50 minutes ; néerlandais 22 questions / 100 + 50 minutes) sont donc qualifiés de formats internes d’entraînement. Aucune affirmation d’équivalence à une épreuve officielle n’est faite.

## 6. Clarification apportée en V16.19.0

Les écrans de choix et les intitulés de la simulation complète précisent désormais que :
- les examens longs sont des simulations pédagogiques inspirées de structures récentes ;
- les questions et répartitions sont originales ;
- les simulations ne reproduisent pas à l’identique les documents, consignes, barèmes ou tous les formats officiels ;
- sciences et néerlandais sont des formats internes d’entraînement tant que leurs sources officielles ne sont pas intégrées et confrontées.

Aucun exercice, corrigé, barème, quota de sélection, profil, historique de progression, règle de maîtrise, paramètre Supabase/RLS ou configuration OpenAI n’a été modifié.

## 7. Limites et suites nécessaires

1. Ajouter les guides officiels de mathématiques 2024–2026 (et, si disponibles, 2022–2023) pour une nouvelle confrontation primaire des modalités et des contenus.
2. Ajouter les référentiels et guides officiels de sciences et de néerlandais pour auditer ces formats sans extrapolation.
3. Réaliser une confrontation item par item du français 2026 avec les compétences et types de tâches de la banque, en distinguant les questions d’entraînement des tâches de l’épreuve.
4. Organiser des passations chronométrées avec élèves et enseignants pour vérifier la charge réelle des 40 questions et la densité du bloc 2.

Pas de test E2E navigateur, pas d’appel OpenAI ou Supabase et pas de validation par un enseignant dans cet audit.
