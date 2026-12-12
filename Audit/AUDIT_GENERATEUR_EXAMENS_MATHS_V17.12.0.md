# Audit du générateur d’examens blancs de mathématiques — V17.12.0

Date : 10 décembre 2026  
Base : V17.11.0

## 1. Changement réalisé

En V17.11.0, le score de domaine utilisait un déficit plafonné à zéro. Une fois la cible atteinte, une catégorie ne recevait plus de pénalité si elle continuait à dépasser sa proportion. En V17.12.0, le déficit devient signé : `(cible - points déjà sélectionnés) / total projeté`. Les domaines déjà surreprésentés sont donc pénalisés.

La pondération est maintenant de **55 % pour l’équilibre des domaines** et **45 % pour les profils de tâches**. Les bonus de provenance officielle et de diversité restent actifs.

## 2. Simulation déterministe

Simulation Python de 40 tirages avec graines fixes, sur la banque mathématique de la version. Le script `scripts/audit-math-domain-balance-v17.12.0.py` permet de reproduire l’analyse. Cette simulation reproduit la logique de sélection ; elle ne lance pas l’application dans un navigateur.

### Répartition moyenne par domaine (en points)

| Domaine | Cible officielle | Moyenne simulée | Écart |
|---|---:|---:|---:|
| Nombres | 40,8 % | 40,08 % | -0,72 pt |
| Solides et figures | 30,0 % | 28,28 % | -1,72 pt |
| Grandeurs | 13,8 % | 15,78 % | +1,98 pt |
| Traitement de données | 15,4 % | 15,86 % | +0,46 pt |

### Répartition moyenne par profil de tâches (en points)

| Profil | Cible du guide 2026 | Moyenne simulée | Écart |
|---|---:|---:|---:|
| Ressources | 57,7 % | 56,77 % | -0,93 pt |
| Tâches simples | 20,8 % | 21,65 % | +0,85 pt |
| Tâches complexes | 10,8 % | 10,35 % | -0,45 pt |
| Justification | 10,8 % | 11,23 % | +0,43 pt |

Les profils de tâches restent proches des références. Les domaines « Solides et figures » et « Grandeurs » restent les principaux écarts. Cela indique que la seule modification du score ne suffit pas à atteindre simultanément toutes les cibles ; il faudra analyser la composition et les barèmes du pool éligible avant de renforcer encore la pondération.

## 3. Livret 1

Le livret 1 conserve les contraintes de V17.11.0 : cinq questions, domaine Nombres, chapitres admissibles, politique explicite sans calculatrice et plafond de 15 % du total de points. Les 40 simulations ont sélectionné cinq questions. Le contrôle des métadonnées et le filtre de calculatrice sont conservés dans le code.

## 4. Limites et sécurité

- Simulation déterministe de la sélection, pas un test de navigateur.
- Aucun test réel d’authentification ou de synchronisation Supabase.
- Les profils de tâches sont issus d’une classification automatisée à relire pédagogiquement.
- Aucun changement au login, aux comptes, à Supabase, aux badges, aux progressions ou aux données élèves.
- Les autres matières ne sont pas modifiées dans cette version : leur audit sera engagé progressivement après stabilisation des mathématiques.
