# Audit transversal — Grandeurs et mesures — V15.60.0

Date : 7 décembre 2026  
Base : Cap-CE1D V15.59.0  
Périmètre : chapitres Nombres, Géométrie, Solides, Grandeurs et mesures, Fractions et Statistiques ; questions, unités, calculatrice et diversité des démarches.

## 1. Constat sur la banque existante

L’inspection directe des questions mathématiques confirme une couverture étendue, mais inégalement distribuée :

- **Conversions usuelles** : longueur et masse dans `proportion-q001` et `proportion-q002`, capacité/volume dans `solides-q030`, volume d’aquarium dans `solides-q029`, `solides-q033-v2` et `math-solides-multi-001`.
- **Aires et périmètres** : calculs directs dans `proportion-q003` et `proportion-q004`, raisonnement sur une bordure dans `math-geometrie-multi-001`, agrandissements/réductions et échelles dans plusieurs items `math-*`.
- **Durées et vitesses** : conversions de durée dans `proportion-q011`, vitesse directe dans `proportion-q010`, tableau de proportionnalité dans `proportion-q022`.
- **Volumes** : répétition de calculs directs de pavés droits dans `solides-q005`, `q011`, `q013`, `q015`, `q016`, `q021`; les contextes d’aquarium diversifient partiellement la démarche, notamment le problème inverse `solides-q029`.

La banque possède donc déjà des questions sur les thèmes demandés. Le besoin principal n’est pas d’ajouter des exercices similaires au stock noté, mais de consolider les enchaînements : aire d’une bordure avec marge d’achat, facteur carré/cubique, durée traversant une heure, vitesse avec conversion minutes-heures, puis conversion volume-capacité et comparaison à une capacité maximale.

## 2. Ajout V15.60.0

Un atelier autonome est ajouté : `atelier-grandeurs-mesures.html`. Il comprend cinq situations originales et leurs corrigés adultes :

| Situation | Compétences mobilisées | Résultat de référence | Points |
|---|---|---:|---:|
| Terrasse et bordure | Aires composées, marge et arrondi supérieur | 14 m² de bordure ; 62 carreaux | 4 |
| Local technique | Conversion d’aire et de volume ; facteur carré | 24 000 cm² ; 18 L | 3 |
| Train | Durée, arrêt et méthode de calcul | 1 h 36 ; 1 h 28 en mouvement | 3 |
| Vélo | Conversion minutes-heures, vitesse et distance | 15 km/h ; 7,5 km en 30 min | 3 |
| Cuve | Volume, capacité et reste disponible | 78,4 L ; 21,6 L disponibles | 4 |

Total indicatif : 17 points. Calculatrice autorisée pour les tâches 1, 4 et 5 ; non nécessaire pour les tâches 2 et 3. Le support précise que la calculatrice ne remplace pas le choix de la méthode.

## 3. Décisions de périmètre

- Aucun exercice existant n’a été supprimé ou promu dans les examens blancs.
- Aucun identifiant de question, barème existant, seuil de réussite ou mécanisme de correction IA n’a été modifié.
- Les cinq situations sont un atelier complémentaire non noté ; elles ne génèrent ni points de progression ni appels OpenAI.
- Les corrigés sont repliés dans des blocs séparés, afin de préserver l’usage élève et l’impression papier.

## 4. Contrôles

Les contrôles spécifiques vérifient les cinq situations, les calculs attendus, la somme des points, la présence des unités, les liens depuis les chapitres Grandeurs et Solides, le pied de page et le cache hors ligne. Les audits de régression de la banque et des grilles IA sont exécutés séparément ; leurs résultats sont consignés dans le journal de livraison.

## 5. Limites

Cet audit est une revue interne de cohérence et de diversité à partir du contenu actuel de l’application. Il ne constitue pas une validation externe du programme officiel ni une correction par un enseignant. Aucun test navigateur réel, impression physique, ni test d’intégration Supabase/OpenAI n’est revendiqué.

## 6. Résultats de validation technique de la livraison

- Audit spécifique `scripts/audit-quantities-measures-v15.60.0.py` : 12/12.
- `scripts/quality-check.py` : 862/862 questions, 440 QCM contrôlés, identifiants uniques ; OK.
- `scripts/written-ai-contract-audit.py` : 179 réponses construites examinées, 0 anomalie.
- `scripts/rubric-quality-audit.py` : 62/62 contrôles.
- Syntaxe Node.js : tous les blocs JavaScript intégrés non vides et le service worker passent `node --check`.
- Métadonnées JSON du manifeste et cohérence des versions : OK.
- Intégrité ZIP : contrôlée après création.

Ces contrôles sont statiques et automatisés. Ils ne constituent pas un test navigateur réel.
