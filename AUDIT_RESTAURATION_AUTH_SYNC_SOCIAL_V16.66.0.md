# Audit de restauration — V16.66.0

## Origine de la régression
L’inspection des archives montre trois scripts inline dans V16.62.0, puis seulement deux à partir de V16.63.0. Les deux blocs absents sont le script d’authentification/synchronisation et le script des groupes privés/défis.

## Reconstruction
- Script principal : conservé depuis V16.65.0.
- Authentification/synchronisation : repris de V16.62.0.
- `mergeProgress()` : version V16.65.0 réintégrée dans le script de synchronisation V16.62.0.
- Fonctions sociales : reprises de V16.62.0.

## Limites
Les vérifications statiques ne valident pas les interactions réelles du navigateur ni les droits Supabase. Vérifier notamment connexion parent, connexion élève par PIN, déconnexion, bascule de profil, création/renommage/suppression de profil, synchronisation, import/restauration de sauvegarde, groupes et défis. Ne pas mettre en production avant ces essais.
