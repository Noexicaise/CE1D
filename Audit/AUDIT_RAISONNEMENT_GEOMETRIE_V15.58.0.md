# Audit du raisonnement géométrique — V15.58.0

Date : 7 décembre 2026  
Base : Cap-CE1D V15.57.0  
Périmètre : questions et supports du chapitre Géométrie, en particulier triangles, quadrilatères, parallélisme, perpendicularité et diagonales.

## 1. Constat sur la banque existante

- La banque contient déjà des exercices de repérage et de construction sur quadrillage (rectangle, symétrie axiale, triangle), qui évaluent surtout le placement de points et la lecture de coordonnées. Ils ne constituent pas à eux seuls des démonstrations instrumentées.
- `math-geometrie-paralleles-001` est un exemple de raisonnement multi-étapes : identifier des angles alternes-internes, puis utiliser l’angle plat. La consigne demande explicitement de nommer les propriétés.
- `math-geometrie-justif-001` cible la justification géométrique. L’audit de ce lot ne modifie ni son énoncé ni son barème.
- L’atelier papier V15.57.0 couvre la médiatrice, la bissectrice, le triangle isocèle et une propriété du parallélogramme.

La couverture existe donc, mais elle est distribuée entre exercices de repérage, questions d’angles, constructions papier et justifications. La banque ne doit pas laisser croire qu’un exercice de placement sur quadrillage démontre une maîtrise de la démonstration géométrique.

## 2. Renforcement ajouté

Nouveau support autonome `atelier-raisonnement-geometrie.html`, relié au chapitre Géométrie :

1. Triangle isocèle : égalité des angles à la base, somme des angles et exclusion du triangle rectangle.
2. Parallélogramme : diagonales qui se coupent en leur milieu et utilisation de la réciproque.
3. Rectangle : enchaînement perpendicularité → parallélisme → parallélogramme → rectangle.
4. Vrai/faux argumenté : contre-exemple et propriétés caractéristiques du losange, du rectangle et du parallélogramme.

Le corrigé adulte comporte les étapes attendues, des barèmes indicatifs totalisant 20 points et une consigne d’acceptation des raisonnements équivalents. Il rappelle de ne pas attribuer tous les points à une conclusion non justifiée lorsque la justification est demandée.

## 3. Précautions pédagogiques

- Les activités sont originales et complémentaires ; elles ne sont pas présentées comme des questions officielles ni comme une prédiction du CE1D 2027.
- Elles restent hors de la banque notée et des examens blancs : aucun identifiant, point, seuil de réussite, poids de domaine ou statut d’éligibilité n’est modifié.
- La calculatrice n’est pas nécessaire ; les consignes l’indiquent.
- Les figures sont schématiques et explicitement non à l’échelle.

## 4. Contrôles effectués

- Présence du support, des quatre activités, des quatre corrigés et du barème de 20 points.
- Vérification des relations logiques utilisées dans les corrigés : angles à la base, somme des angles d’un triangle, diagonales qui se coupent en leur milieu, droites perpendiculaires à une même droite, et caractérisation du rectangle.
- Vérification de l’intégration au chapitre et au cache hors ligne.
- Vérification de cohérence des versions dans le pied de page, `VERSION.txt`, manifeste et service worker.
- Vérification statique de la banque inchangée et intégrité de l’archive.

Limites : pas de test navigateur réel, de test d’impression physique ni de validation pédagogique par un enseignant. Aucun appel à l’API OpenAI ou Supabase.
