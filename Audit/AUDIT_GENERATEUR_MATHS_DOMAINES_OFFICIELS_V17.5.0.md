# Audit du générateur long de mathématiques — V17.5.0

Date : 10 décembre 2026  
Base : V17.4.0

## Défaut constaté

La fonction `mathSocleDomain()` ne reconnaissait pas les libellés de taxonomie des questions officielles 2022–2023. Ces questions portaient un domaine de chapitre (`algebre`, `geometrie`, `donnees`, `fondations`, etc.) plutôt qu’un libellé `socleDomain`. Le générateur long ne retient que les candidats associés à l’un des quatre domaines officiels : les questions concernées étaient donc silencieusement écartées.

## Correctif V17.5.0

La fonction de classification reçoit désormais l’identifiant du chapitre et applique une correspondance explicite vers les quatre domaines officiels. Les domaines déjà fournis par `socleDomain` restent prioritaires. Les questions non reconnues restent exclues et ne sont pas classées arbitrairement.

| Année | Questions officielles dans la banque | Questions éligibles reconnues par le générateur |
|---|---:|---:|
| 2026 | 9 | 9 |
| 2025 | 14 | 14 |
| 2024 | 72 | 72 |
| 2023 | 78 | 78 |
| 2022 | 26 | 26 |
| **Total** | **199** | **199** |

Les 40 questions marquées `practice-only` dans l’ensemble de la banque ne sont pas réintroduites. Le contrôle porte sur l’inventaire officiel déjà intégré, pas sur l’exhaustivité des sujets officiels.

## Correspondance des chapitres

- Nombres : `nombres`, `calcul`, `algebre`, `fractions`
- Solides et figures : `geometrie`, `solides`
- Grandeurs : `proportion`, `grandeurs`
- Traitement de données : `donnees`, `statistiques`, `probabilites`

## Contrôles effectués

- Les 199 questions officielles 2022–2026 présentes dans la banque sont maintenant classées dans l’un des quatre domaines du générateur.
- Les 489 identifiants de questions de mathématiques sont uniques.
- Les filtres `practice-only` sont conservés.
- Le code JavaScript embarqué a été soumis à `node --check`.
- Contrôle de l’archive ZIP (CRC) effectué à la création.

## Limites

Il s’agit d’un audit statique du classement et de l’éligibilité. Il ne prétend pas constituer une simulation statistique de 500 examens, un test navigateur, ni une validation des appels Supabase/OpenAI. La pondération des années (2026=5, 2025=4, 2024=3, 2023=2, 2022=1) demeure celle du code existant ; une prochaine simulation reproductible devra mesurer les proportions réellement tirées après ce correctif.
