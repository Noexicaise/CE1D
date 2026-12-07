# Audit de conformité des affirmations — dossiers informatifs français — V15.81.0

## 1. Objectif

Ajouter une tâche de vérification d’énoncés directement liée au dossier documentaire : l’élève doit déterminer si chaque affirmation est conforme aux documents et rectifier précisément celles qui ne le sont pas. Cette activité travaille la vérification d’hypothèses, le contrôle de l’information et la reformulation exacte.

## 2. Ancrage dans les épreuves officielles

Les cahiers officiels fournis présentent explicitement cette famille de tâches :
- **CE1D français 2024, question 4** : classement d’énoncés « conformes ou non conformes » aux documents du dossier, puis rectification précise des énoncés non conformes.
- **CE1D français 2025, question 18** : même consigne de conformité et de rectification, appliquée à quatre affirmations.
- **CE1D français 2026, question 22** : repérage du document à consulter en priorité pour répondre à différentes questions, ce qui confirme l’importance de la sélection ciblée de la source.

La conception reprend la compétence et la logique de travail, sans copier les textes, thèmes ou affirmations des épreuves officielles. La référence 2026 reste prioritaire pour l’orientation générale ; les tâches spécifiques de conformité sont documentées directement dans les cahiers 2025 et 2024.

## 3. Activités ajoutées

### 3.1 « Une cour d’école plus verte » — `fr-info-013`

Quatre affirmations : deux conformes et deux non conformes. Les erreurs portent sur l’inversion de deux résultats du questionnaire et sur une déformation du sens du message de l’association des parents. La rectification exige de retrouver les données exactes et de respecter la nuance du document.

**Réponse attendue :** 1 conforme ; 2 non conforme (66 élèves souhaitent un espace calme pour lire ; 78 souhaitent davantage d’ombre) ; 3 conforme (total de 3 100 €) ; 4 non conforme (l’association demande de ne pas supprimer tous les espaces de jeu).

### 3.2 « Préparer une sortie à la réserve naturelle » — `fr-info-014`

Quatre affirmations : deux conformes et deux non conformes. Les erreurs ciblent la confusion entre 10 h 15 et 10 h 30, puis la confusion entre le délai de réservation de la visite guidée (14 jours) et celui de la salle de pique-nique (10 jours).

**Réponse attendue :** 1 conforme ; 2 non conforme (10 h 30 et 14 h) ; 3 conforme ; 4 non conforme (14 jours pour la visite guidée ; 10 jours pour demander la salle).

## 4. Barème et correction IA

Chaque tâche vaut 4 points : 2 points pour les quatre classifications (0,5 point par affirmation) et 2 points pour les deux rectifications précises (1 point chacune). Les critères distinguent le classement, la précision factuelle et la capacité à ne pas confondre deux informations proches. La réponse est de type `written` : elle passe par le mécanisme de correction IA obligatoire déjà présent dans l’examen blanc.

## 5. Intégration dans l’examen blanc

Le générateur du long examen français sélectionne désormais exclusivement l’un des deux dossiers informatifs pour le bloc documentaire. Il inclut obligatoirement la tâche de conformité du dossier choisi, puis cinq questions parmi les autres questions du même dossier. Le support documentaire reste attaché à chaque question. Le nombre total de questions de l’examen ne change pas (40) et les deux blocs conservent leur découpage. Les récits de fiction restent disponibles dans les activités de lecture, mais ne sont pas utilisés comme support d’un dossier informatif.

## 6. Contrôles et limites

- Vérification des quatre affirmations et de leur vérité par confrontation directe aux documents sources intégrés dans le dossier.
- Vérification de l’unicité des identifiants `fr-info-013` et `fr-info-014`.
- Vérification que chaque examen français long inclut exactement une tâche de conformité et cinq autres questions du même dossier.
- Vérification du maintien du format `written`, des rubriques et de l’appel à la correction IA obligatoire.
- Vérification de la syntaxe JavaScript intégrée, du manifeste, des versions et de l’intégrité de l’archive.
- Aucun profil, résultat, progrès, banque historique, autre matière ou réglage Supabase/RLS n’est modifié.

Les contrôles sont statiques. Aucun navigateur réel, appel API IA ni passation avec élève n’a été exécuté dans cette livraison.

## 7. Sources de référence

- `2024_CE1D_FR_quest_port.pdf`, question 4.
- `2025_CE1D_FR_quest_port.pdf`, question 18.
- `2026_CE1D_FR_quest_port.pdf`, question 22.
- `SOCLES_Francais.pdf` et extraction `socles_fr.txt` pour le cadre de compétences.
