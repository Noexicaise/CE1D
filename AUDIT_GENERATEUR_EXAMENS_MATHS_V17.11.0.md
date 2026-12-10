# Audit du générateur d'examens blancs de mathématiques — V17.11.0

Date : 10 décembre 2026  
Base : V17.10.0

## 1. Défaut identifié dans le livret 1

La simulation de la sélection V17.10.0 a montré que le premier livret ne contenait que **4 questions sur 5 dans les 50 tirages contrôlés**. La cause était double : le plafond provisoire de 15 % était calculé à partir d'une moyenne globale estimée, et le tri favorisait la priorité annuelle avant le nombre de points. Après la sélection de questions officielles de 2, 2, 4 et 1 points (9 points), aucune question supplémentaire ne tenait dans le plafond estimé d'environ 9,77 points.

La question spéciale `math-nombres-livret1-steps-001` n'est pas présente dans la banque V17.10.0 ; cette branche du code n'était donc pas activée.

## 2. Correctifs V17.11.0

- La sélection du livret 1 privilégie désormais les questions de plus faible barème avant le rang annuel, tout en conservant la diversité des chapitres.
- Le pool sans calculatrice est maintenant explicitement limité aux métadonnées `mental`, `forbidden` et `not-authorized`. Les questions autorisant ou permettant la calculatrice, ainsi que les métadonnées absentes ou ambiguës, ne sont plus admises dans ce livret.
- Le pool éligible sans calculatrice contient 115 questions avant exclusions d'historique : 50 `mental`, 51 `forbidden`, 14 `not-authorized`.
- Les pieds de page des carnets de théorie et des bilans imprimables indiquent maintenant la version 17.11.0. Le pied de page principal est synchronisé.

## 3. Simulation déterministe

Une simulation reproductible de 40 examens, avec graines fixes 0 à 39, a été exécutée à partir de la banque V17.10.0. Le script de simulation est conservé dans `scripts/audit-math-exam-profile-simulation-v17.11.0.py`.

| Indicateur | Résultat simulé |
|---|---:|
| Examens simulés | 40 |
| Questions par examen | 41 |
| Questions du livret 1 | 5 dans 40/40 tirages |
| Points du livret 1 | 5 points en moyenne (sur 5 questions à 1 point dans les tirages simulés) |
| Part moyenne du livret 1 | 7,48 % du total de points simulé |
| Examens où le livret 1 dépasse 15 % | 0/40 |
| Points totaux moyens | 66,98 |

### Répartition des profils de tâches (en points)

| Profil | Cible du guide 2026 | Moyenne simulée | Étendue observée |
|---|---:|---:|---:|
| Ressources | 57,7 % | 57,73 % | 54,3–62,7 % |
| Tâches simples | 20,8 % | 20,52 % | 18,6–21,9 % |
| Tâches complexes | 10,8 % | 10,47 % | 7,8–13,4 % |
| Justification | 10,8 % | 11,28 % | 8,2–13,0 % |

### Répartition des domaines (en points)

| Domaine | Cible | Moyenne simulée |
|---|---:|---:|
| Nombres | 40,8 % | 41,93 % |
| Solides et figures | 30,0 % | 27,34 % |
| Grandeurs | 13,8 % | 15,67 % |
| Traitement de données | 15,4 % | 15,06 % |

Les écarts de domaines restent visibles, en particulier pour « Solides et figures » et « Grandeurs ». Ils sont à traiter dans une étape dédiée sans dégrader la composition des profils de tâches ni la pondération des sources officielles.

## 4. Limites et contrôles

- La simulation déterministe est une reproduction Python de la logique de sélection, avec un générateur pseudo-aléatoire à graines fixes ; elle ne constitue pas un test navigateur de l'application.
- La simulation n'exécute ni authentification, ni sauvegarde, ni synchronisation Supabase.
- Les profils de tâches restent issus d'une classification automatisée à relire pédagogiquement ; l'ajustement du générateur ne valide pas rétroactivement chaque question.
- Les métadonnées `written` rencontrées dans la banque ne sont pas assimilées automatiquement à une règle de calculatrice.
- Aucun changement au login, aux comptes, à Supabase, aux badges, aux progressions ou aux données élèves.

## 5. Contrôles techniques

- 449 questions de mathématiques éligibles au générateur après exclusion des contenus `practice-only`.
- 115 questions de Nombres avec métadonnées explicites sans calculatrice dans les chapitres admis pour le livret 1.
- 5 questions au livret 1 dans chacun des 40 tirages simulés.
- 5 scripts JavaScript intégrés contrôlés par `node --check` : syntaxe valide.
- Pas de test navigateur réel ni de test Supabase réel.
