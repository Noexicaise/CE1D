# Audit de couverture des compétences de rédaction — V16.13.0

## Objet

Suite à l’audit V16.12.0, enrichir les deux compétences du chapitre « Construire un texte efficace » qui ne pouvaient pas atteindre le critère de diversité de deux questions distinctes.

## Modifications

- `fr_redaction_planifier` : ajout de `fr-redaction-q039`, tâche de planification d’un récit en trois étapes. Elle diffère de la question existante qui porte sur le plan d’une lettre à la commune.
- `fr_redaction_coherer` : ajout de `fr-redaction-q040`, tâche de réécriture d’un ensemble de quatre informations sur une exposition. Elle diffère de la question existante sur la collecte de vêtements et exige davantage de gestion des reprises et des liens logiques.

Chaque nouvelle tâche comporte une réponse indicative, un barème analytique de 4 points, un indice et une remédiation. Les réponses alternatives respectant les critères sont explicitement admises. Les questions sont de type `written` : elles utilisent le flux de correction assistée par IA et son barème. La compatibilité est vérifiée statiquement ; aucun appel réel au service OpenAI n’a été réalisé.

## Couverture après ajout

| Compétence | Avant | Après | Critère de diversité |
|---|---:|---:|---|
| Planifier et organiser un texte | 1 | 2 | Atteignable |
| Assurer la cohérence et la cohésion du texte | 1 | 2 | Atteignable |

Le chapitre de rédaction passe de 38 à 40 questions. Les 38 questions antérieures ont été conservées à l’identique. Les seuils de maîtrise, les deux/trois tentatives configurables, la règle de diversité, les badges, les profils et les historiques ne sont pas modifiés.

## Contrôles

Le script `scripts/audit-couverture-redaction-v16.13.0.py` contrôle l’unicité des identifiants, les types, les barèmes, la couverture de chaque compétence, le nombre de questions antérieures conservées et les métadonnées de version.

## Limites

Contrôle statique uniquement : pas de test navigateur, pas de test sur profil réel, pas d’appel au correcteur OpenAI, pas de test Supabase/RLS et pas de validation externe par un enseignant. Les deux tâches restent à relire pédagogiquement en situation de classe.
