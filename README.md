# Cap CE1D 2027 – Version 12.9.0

Application de préparation au CE1D couvrant le français, les mathématiques, les sciences et le néerlandais.

## État de la version 12.9.0

- Audit de granularité des réussites sur les 35 chapitres.
- Les tentatives d’entraînement conservent déjà un détail des résultats par identifiant de compétence (`competencyId`).
- Le calcul actuel des réussites reste agrégé par chapitre : l’audit identifie les limites de cette approche, particulièrement en mathématiques.
- La prochaine évolution recommandée consiste à exploiter les résultats par compétence en mathématiques, puis à subdiviser avec prudence certains chapitres de français et de démarche scientifique.
- Aucun exercice, barème, seuil, badge, résultat, historique ou donnée Supabase n’a été modifié dans cette version.

## Architecture et fonctionnement

- Application web autonome servie depuis `index.html`.
- Banque pédagogique et métadonnées intégrées dans l’application.
- Progression et profils synchronisables avec Supabase selon la configuration locale.
- Les examens blancs sont distingués des entraînements.
- Les productions écrites et orales concernées peuvent nécessiter une validation humaine.
- Le service worker met en cache les ressources applicatives, mais ne met pas en cache les réponses Auth ou Data API de Supabase.

## Documents de référence

Les audits pédagogiques, matrices de correspondance et rapports de transformation sont conservés à la racine de l’archive. Rapport de cette version : `AUDIT_GRANULARITE_REUSSITES_V12.9.0.md`.

## Installation

Ouvrir `index.html` depuis un serveur web statique ou déployer le contenu de l’archive sur l’hébergement prévu. Renseigner la configuration Supabase dans `supabase-config.js` avant d’activer les fonctions nécessitant une connexion.

## Données

Cette version ne réinitialise pas les données de progression et ne modifie pas le schéma Supabase.
