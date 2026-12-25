# Audit ciblé de correction — V17.106.0

## Anomalies constatées
1. CE1D 2025 Mathématiques, livret 2, Q9 : la correction spéciale était fondée sur une liste de nombres dans un ordre strict. Elle est désormais vérifiée métier par métier, avec prise en charge des virgules décimales françaises et d'un ordre de lignes différent. Les cinq couples effectif/fréquence et le mode restent obligatoires.
2. CE1D 2025 Mathématiques, Q17b : le champ `answer` était absent alors que l’explication et les réponses acceptées étaient renseignées. Cela provoquait l’affichage `undefined`. Une réponse de référence explicite a été ajoutée.
3. `questionAnswerText` affichait `String(undefined)` pour les questions textuelles sans réponse de référence. Un fallback vers `accepted`, puis `explanation`, puis un message explicite a été ajouté.

## Vérifications
- Contrôle de la présence du champ `answer` pour Q17b.
- Vérification des branches de validation Q9 et du fallback d’affichage.
- Aucun autre contenu de question, barème ou média n'a été modifié.
- JSON intégré et manifeste audio validés.
- Syntaxe JavaScript et CRC ZIP vérifiés.
- Pas de test navigateur réel revendiqué.
