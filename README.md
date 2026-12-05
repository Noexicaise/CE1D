# Cap CE1D 2027 — Version 10.35.0

## V10.35.0 — Transparence des scores des examens blancs

- Les bilans précisent quand les productions écrites sont auto-évaluées et que leurs points sont déclaratifs.
- Le bilan imprimable reprend le même avertissement.
- Les formats longs et les bilans par matière/compétence sont documentés dans `AUDIT_EXAMENS_BLANCS_V10.35.0.md`.
- Aucun changement du schéma Supabase.

L’application reste en environnement de test.

## V10.34.0 — Validation humaine des compétences

- Ajout d’une validation explicite depuis l’audit parent pour les compétences nécessitant un regard humain.
- La production écrite en français et en néerlandais rejoint les compétences orales du néerlandais dans ce circuit de vérification.
- Une validation devient possible uniquement lorsque le seuil de réussite et le nombre minimal de tentatives sont atteints.
- Une nouvelle tentative postérieure à la validation rend celle-ci à renouveler : le statut repasse en attente de vérification.
- La validation peut être retirée par le parent.
- Les validations sont stockées dans le JSON de progression existant et fusionnées lors de la synchronisation, sans modification du schéma Supabase.

L’application reste en environnement de test.

