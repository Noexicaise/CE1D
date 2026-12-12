# Audit de la pondération des sources officielles — V17.6.0

Date : 10 décembre 2026  
Base : V17.5.0

## Défaut détecté

La fonction `mathSourcePriority()` attribuait une priorité annuelle dès qu'un champ `taxonomy.sourceYear` ou `sourcePeriod` était présent. Or ces champs sont également utilisés pour des contenus pédagogiques généraux (par exemple `sourcePeriod: "2022-2026"`), sans indiquer que la question est reprise d'une épreuve officielle.

Conséquence : certaines questions originales pouvaient recevoir artificiellement une priorité CE1D 2022, alors qu'elles ne proviennent d'aucune session officielle. La pondération annuelle était donc contaminée par des métadonnées descriptives.

## Correctif

La priorité annuelle n'est maintenant accordée que si au moins un indicateur de provenance officielle est présent :
- `taxonomy.sourceType` commence par `official-` ;
- `officialSource` est renseigné ;
- l'identifiant suit le format `official-math-YYYY-...`.

L'année est ensuite déterminée par `officialSource.year`, `taxonomy.sourceYear` ou l'année de l'identifiant officiel. Les contenus originaux/adaptés non datés ne reçoivent pas arbitrairement un rang annuel.

## Inventaire officiel reconnu dans la banque

| Session | Enregistrements officiels présents |
|---|---:|
| 2026 | 9 |
| 2025 | 19 |
| 2024 | 72 |
| 2023 | 78 |
| 2022 | 26 |
| **Total** | **204** |

Les 19 enregistrements 2025 comprennent 17 `official-verbatim` et 2 `official-adapted`. Les sous-items officiels 2025 identifiés par leur ID ont été inclus même lorsque le champ d'année était absent.

Attention : cet inventaire est un comptage d'enregistrements de la banque actuelle, pas un décompte des questions distinctes des livrets officiels. Les nombres peuvent différer des rapports historiques lorsque ceux-ci ne comptaient que certaines intégrations ou regroupaient les sous-items.

## Priorités codées

- 2026 : 5
- 2025 : 4
- 2024 : 3
- 2023 : 2
- 2022 : 1
- Original/adapté sans provenance officielle datée : 0

## Limites de validation

Ce correctif fiabilise l'attribution du rang de source. Il ne prouve pas à lui seul que les examens générés suivent une distribution exacte 5:4:3:2:1 : l'algorithme utilise ce rang comme bonus dans un score multicritère qui équilibre aussi les domaines, les profils de tâches, les chapitres et les modèles d'énoncés. Une simulation statistique dédiée reste nécessaire pour mesurer la distribution effective des tirages.

Aucun test navigateur, appel Supabase ou appel OpenAI n'est revendiqué.
