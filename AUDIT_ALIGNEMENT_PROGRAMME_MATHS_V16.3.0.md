# Audit d'alignement pédagogique et de niveau — Mathématiques (V16.3.0)

## Objectif
Vérifier que les défis de transfert ne confondent pas les attendus certificatifs CE1D avec des prolongements intéressants mais potentiellement hors périmètre. Consolider la progressivité des démarches et la clarté des consignes.

## Constat et décisions

### 1. Théorème de Pythagore
- La question `geometrie-q040` porte déjà la provenance « Approfondissement complémentaire » et n'est pas reprise parmi les compétences explicitement évaluées dans le guide CE1D 2026 consulté par l'audit antérieur.
- Elle reste disponible en entraînement, mais son statut practice-only et son exclusion du pool d'examen doivent être conservés.
- Le défi de transfert « Vérifier un plan de rampe » mobilise également Pythagore. Une note visible le signale maintenant comme approfondissement, à réaliser si la notion a été vue en classe ou par curiosité. Il n'est pas présenté comme attendu CE1D confirmé.

### 2. Espérance et jeu équitable
- Le défi de probabilités utilise une espérance (moyenne pondérée des gains). Les audits antérieurs signalent explicitement que cette notion peut dépasser les attendus CE1D.
- Le défi est conservé comme enrichissement, mais une note visible précise son statut non confirmé. La leçon de base reste centrée sur expérience aléatoire, événements, équiprobabilité et événement contraire.

### 3. Comparaison de deux tarifs
- La solution précédente introduisait directement une inéquation, ce qui pouvait laisser croire que la résolution formelle était nécessaire.
- La démarche principale est maintenant un tableau de comparaison à 30, 37 et 38 élèves. L'écriture littérale reste présentée comme une autre méthode facultative.
- Les critères évaluent la comparaison des prix, l'identification du seuil, la vérification des deux effectifs consécutifs et la conclusion contextualisée.

## Alignement et pondération
La priorisation reste celle du corpus de référence conservé dans les audits antérieurs : 2026 ×5, 2025 ×4, 2024 ×3, 2023 ×2, 2022 ×1. Elle sert à répartir l'effort d'entraînement et ne justifie pas de supprimer une compétence des Socles. Les proportions pondérées de référence par domaine restent : Nombres 39,8 %, Solides et figures 30,6 %, Grandeurs 14,7 %, Traitement de données 15,0 %.

**Limite documentaire de ce lot :** les fichiers de livrets 2022–2026 présents dans l'environnement de travail portent sur le français ; ils ne permettent donc pas une nouvelle confrontation item par item des épreuves de mathématiques dans cette passe. Les décisions de périmètre ci-dessus s'appuient sur les audits mathématiques déjà conservés dans le projet, notamment V15.15, V15.17, V15.53 et V15.54. La validation normative finale doit rester liée aux guides officiels de mathématiques effectivement consultés.

## Périmètre préservé
- Aucune question de la banque n'est supprimée ou modifiée.
- Les 285 questions mathématiques, leurs réponses, points, compétences et taxonomies sont conservés.
- La question Pythagore `geometrie-q040` reste practice-only.
- Aucun examen blanc, barème, profil, historique de progression, correcteur IA, paramètre Supabase ou politique RLS n'est modifié.

## Contrôles
Le script `scripts/audit-maths-alignment-v16.3.0.py` vérifie le nombre de questions, la provenance practice-only de Pythagore, les notes d'approfondissement affichées et la présence de la méthode par tableau dans le défi de comparaison. Contrôles syntaxiques JavaScript et intégrité ZIP réalisés à la livraison. Aucun test navigateur réel ni test d'authentification n'est revendiqué.
