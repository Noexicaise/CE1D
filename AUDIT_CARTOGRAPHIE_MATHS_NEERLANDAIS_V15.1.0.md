# Audit de cartographie pédagogique — V15.1.0

Date : 06/12/2026

## 1. Objet

La V15.0.0 avait ajouté 116 correspondances explicites dans cinq chapitres de français et de sciences. La V15.1.0 poursuit le travail sur les neuf chapitres de mathématiques et les dix chapitres de néerlandais. Les règles examinent la consigne avant d'utiliser la compétence comme solution de repli.

## 2. Couverture des règles de sous-notion

| Matière | Questions | Reconnaissance directe par règle | Repli sur la compétence |
|---|---:|---:|---:|
| Mathématiques | 255 | 210 (82,4 %) | 45 |
| Néerlandais | 226 | 172 (76,1 %) | 54 |
| **Total** | **481** | **382 (79,4 %)** | **99** |

Une reconnaissance directe signifie qu'au moins une règle lexicale/contextuelle du chapitre identifie une section. Les autres questions disposent d'un identifiant de compétence connu et utilisent la correspondance existante ; elles ne sont donc pas sans lien vers le cours.

## 3. Détail par chapitre

### Mathématiques

| Chapitre | Questions | Ciblage direct |
|---|---:|---:|
| Nombres, numération et divisibilité | 23 | 18 |
| Calcul numérique et priorités opératoires | 24 | 10 |
| Calcul littéral et équations | 23 | 21 |
| Géométrie plane et transformations | 46 | 46 |
| Solides, vues, patrons et volumes | 34 | 32 |
| Grandeurs, mesures et proportionnalité | 26 | 20 |
| Fractions et nombres rationnels | 22 | 11 |
| Statistiques et traitement de données | 37 | 33 |
| Probabilités et expériences aléatoires | 20 | 19 |

### Néerlandais

| Chapitre | Questions | Ciblage direct |
|---|---:|---:|
| Présent | 15 | 11 |
| Vocabulaire | 15 | 12 |
| Construction des phrases | 15 | 11 |
| Lecture | 15 | 12 |
| Écriture | 15 | 13 |
| Compréhension à l'audition | 30 | 20 |
| Lecture A2 / documents du quotidien | 36 | 22 |
| Écriture A2 | 30 | 28 |
| Expression orale | 25 | 20 |
| Interaction | 30 | 23 |

## 4. Contrôles de validité

- Les 481 questions ont été parcourues par les règles et les correspondances de compétence.
- Toutes les cibles calculées sont des entiers compris entre zéro et le nombre de sections du chapitre moins un.
- Aucun énoncé, corrigé, choix de réponse, réponse attendue ou barème n'a été modifié.
- Les 116 correspondances explicites de la V15.0.0 restent présentes.
- Les règles contextuelles de français et de sciences sont conservées.

## 5. Limites

La reconnaissance directe est fondée sur des motifs lexicaux et contextuels. Elle ne constitue pas une validation humaine de chaque lien. Les formulations de problèmes peuvent mobiliser plusieurs notions ; une section principale est choisie pour faciliter la remédiation. Les 99 questions en repli sur la compétence méritent une vérification manuelle prioritaire, en particulier les calculs numériques, les fractions, l'écoute et l'interaction en néerlandais.

La prochaine étape recommandée est une revue éditoriale des 99 cas en repli, puis un test navigateur de l'ouverture de cours et du retour à l'exercice. Aucun test interactif complet ni appel réel à Supabase/Gemini n'est revendiqué pour cette version.

## 6. Fonctionnalités conservées

- 832 exercices dans les quatre matières.
- Indices progressifs en deux niveaux.
- Analyse IA facultative des 153 questions avec grille d'auto-correction, sous réserve du déploiement de la fonction Edge `correct-writing` étendue.
- Correction IA des productions écrites, avec authentification parent et consentement explicite.
- Cartes de réussite harmonisées et navigation corrigée.
- Profils, tentatives, réussites et progression conservés.
