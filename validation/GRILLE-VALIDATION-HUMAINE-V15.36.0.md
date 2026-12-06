# Grille de validation humaine — V15.36.0

## Objet
Le corpus contient désormais des cas de référence couvrant les quatre matières (français, mathématiques, sciences et néerlandais). Les points proposés sont des **hypothèses de travail non validées** : ils ne constituent ni un barème officiel ni une vérité pédagogique.

## Procédure de revue
1. Ouvrir la question source dans la banque et vérifier le contexte complet.
2. Lire la réponse de l'élève sans tenir compte de la proposition automatique.
3. Décider séparément pour chaque critère : acquis, partiel si le barème le permet, ou non démontré.
4. Inscrire la décision et les points retenus dans les colonnes prévues du CSV.
5. Faire arbitrer les cas ambigus par un enseignant de la matière.

## Points de vigilance
- Ne pas attribuer une démarche qui n'est pas écrite ou démontrée.
- Accepter une méthode différente si elle répond correctement à la compétence évaluée.
- Ne pas exiger une formulation identique à la correction modèle.
- Pour les questions de compréhension en néerlandais, comparer les notes au texte audio exact et accepter une formulation française équivalente.
- Les annotations de cas composites ne doivent pas conduire à inventer des demi-points lorsque le barème ne les prévoit pas.

## Couverture
Le fichier JSON contient 14 cas : 6 cas antérieurs (PGCD et protocole d'isolation) et 8 cas supplémentaires répartis entre les quatre matières. La grille CSV contient une ligne par critère. Aucun appel OpenAI, aucune requête Supabase et aucune correction en production n'ont été exécutés.
