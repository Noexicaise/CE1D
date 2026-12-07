# Audit géométrie — constructions et propriétés des figures — V15.57.0

Date : 7 décembre 2026  
Base : Cap-CE1D V15.56.0  
Périmètre : chapitre Géométrie, atelier interactif existant, atelier papier V15.16.0 et nouveaux supports de construction. Les constats sur les sujets CE1D 2026 et les Socles sont repris de l’audit V15.16.0 ; cette livraison ne prétend pas refaire une vérification des documents officiels.

## 1. Constat : trois niveaux à ne pas confondre

1. **Reconnaissance / raisonnement** : les questions existantes permettent de travailler les angles, triangles, quadrilatères, parallélisme, propriétés et justifications. L’audit V15.15.0 signalait déjà l’intérêt de faire expliciter l’enchaînement des propriétés plutôt que de multiplier les simples calculs d’angles.
2. **Manipulation visuelle dans l’application** : l’atelier interactif permet de placer des points et de visualiser segments, cercles, médiatrice, médiane, hauteur et bissectrice. Il s’agit d’une manipulation schématique sur une grille : les coordonnées ne représentent pas des centimètres imprimables et l’outil ne montre pas les arcs successifs du compas.
3. **Construction instrumentée évaluée** : l’atelier papier V15.16.0 propose déjà des constructions de triangles, parallélogramme et trapèze. Le nouveau support isole la médiatrice et la bissectrice, rend explicites les étapes au compas et prévoit une correction humaine critériée.

## 2. Point de vigilance corrigé dans la présentation

La médiatrice et la bissectrice sont deux constructions distinctes. La médiatrice est la droite perpendiculaire à un segment passant par son milieu ; la bissectrice partage un angle en deux angles de même amplitude. Le support les présente séparément et détaille les arcs de compas qui justifient la construction. L’atelier interactif existant reste un outil de visualisation, et non une preuve de précision métrique ni une simulation fidèle des gestes instrumentés.

## 3. Livraison V15.57.0

- Nouveau document autonome `atelier-constructions-geometrie.html`, accessible depuis le chapitre Géométrie.
- Fiche élève : construction de la médiatrice d’un segment de 6 cm, construction de la bissectrice d’un angle de 70°, triangle isocèle de base 5 cm et angle au sommet 80°, justification de propriétés du parallélogramme.
- Corrigé adulte : barèmes indicatifs de 4 + 4 + 4 + 3 points, critères de démarche et acceptation des méthodes géométriquement équivalentes.
- La fiche demande de conserver les arcs de construction et les codages ; elle rappelle que l’apparence seule ne suffit pas.
- Le support est imprimable en A4 à 100 %. Une impression avec ajustement automatique peut modifier l’échelle.
- Le service worker met le nouveau document en cache.

## 4. Décisions pédagogiques

- Aucun exercice existant n’est promu dans les examens blancs.
- Aucun barème de la banque, poids de domaine, seuil de réussite ou mécanisme de correction IA n’est modifié.
- Les tracés papier nécessitent une correction humaine : une réponse textuelle ne permet pas de vérifier les mesures, les arcs ou les codages. Aucun point de construction ne doit être attribué automatiquement sur simple auto-déclaration.
- Les supports restent des entraînements complémentaires ; ils ne constituent pas une affirmation de fréquence à l’épreuve CE1D 2027.

## 5. Contrôles effectués

- Contrôle statique de présence du document, des quatre tâches, des étapes de construction et des quatre barèmes.
- Contrôle de cohérence des versions (VERSION.txt, manifeste, pied de page et cache service worker).
- Contrôle de syntaxe JavaScript intégré et de l’intégrité de l’archive ZIP.
- Contrôle de régression de la banque : aucun nouvel item, aucun identifiant, point ou question modifié.

Limites : pas de test navigateur réel ni de vérification physique de l’impression sur une imprimante donnée. Les barèmes de l’atelier sont indicatifs et doivent être relus par un enseignant en fonction des apprentissages effectivement vus en classe. Aucun appel API OpenAI ou Supabase n’a été effectué.
