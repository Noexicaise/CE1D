# Audit des cas limites de notation IA — V15.33.0

Audit local et statique. Aucun appel réseau, Supabase ou OpenAI n'a été effectué.
Les cas fictifs vérifient le post-traitement déterministe du backend, pas la qualité sémantique réelle du modèle.

- Contrôles réussis : 22/22
- Réponses construites examinées : 175
- Barèmes absents : 0
- Écarts entre somme des critères et maximum : 0

## Résultats

- [x] **Crédit partiel explicite** — Crédit partiel
- [x] **Méthodes alternatives** — Méthodes et formulations alternatives
- [x] **Équivalences mathématiques** — Équivalence
- [x] **Non double-pénalisation en cascade** — Erreur en cascade
- [x] **Distinction résultat/démarche** — Résultat et démarche
- [x] **Unités conditionnelles** — Unités et précision
- [x] **Évaluation conceptuelle en sciences** — Sciences
- [x] **Preuves observables** — Preuves
- [x] **Respect des maxima** — Barème
- [x] **Plafond individuel appliqué**
- [x] **Critères absents remis à zéro**
- [x] **Identifiants inconnus ignorés**
- [x] **Doublons ignorés après la première occurrence**
- [x] **Score recalculé depuis les critères**
- [x] **Plafond global appliqué**
- [x] **Barème réel mathématique PGCD disponible**
- [x] **Barème réel scientifique protocole isolant disponible**
- [x] **Cas PGCD partiel : critères démontrés conservés, critère absent à zéro** — (2, [('crit-1', 1), ('crit-2', 1), ('crit-3', 0)])
- [x] **Cas anti-surinflation : dépassement, doublon et ID inconnu neutralisés** — (2, [('crit-1', 1), ('crit-2', 0), ('crit-3', 1)])
- [x] **Cas sciences partiel : sous-points permis et critères non démontrés à zéro** — (3.5, [('crit-1', 1), ('crit-2', 0.5), ('crit-3', 1), ('crit-4', 1), ('crit-5', 0), ('crit-6', 0)])
- [x] **Réponses construites : barèmes présents** — 175 réponses construites; 0 sans barème
- [x] **Réponses construites : somme des critères conforme** — 0 écart(s)

## Limites pédagogiques

- Le serveur borne les points et neutralise les identifiants inconnus, les doublons et les critères omis.
- Ces garde-fous ne prouvent pas qu'un modèle reconnaîtra correctement une méthode alternative ou une erreur en cascade.
- La validation sémantique nécessite des réponses de référence annotées par des enseignants. Elle n'a pas été simulée par un appel API afin de préserver le quota.
- Les scénarios PGCD et sciences sont des réponses fictives construites à partir des critères réels de la banque.
