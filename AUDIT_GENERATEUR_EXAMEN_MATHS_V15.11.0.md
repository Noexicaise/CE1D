# Audit du générateur d’examen blanc de mathématiques — V15.11.0

## Références officielles exploitées

Les guides de correction 2024, 2025 et 2026 décrivent une épreuve de 200 minutes effectives en trois livrets : 15, 85 et 100 minutes. Le livret 1 est exclusivement consacré au domaine « Nombres », sans calculatrice et représente au maximum 15 % des points. Les livrets 2 et 3 autorisent la calculatrice. Les guides 2025 et 2026 donnent la même pondération par domaine sur 130 points : Nombres 53/130 (40,8 %), Solides et figures 39/130 (30 %), Grandeurs 18/130 (13,8 %), Traitement de données 20/130 (15,4 %).

## Correctifs apportés

- Sélection explicite de 5 questions pour le livret 1, 16 pour le livret 2 et 20 pour le livret 3.
- Normalisation des domaines à partir de `taxonomy.socleDomain`, puis des champs historiques `soclesDomain` / `soclesDomains`.
- Le livret 1 n’accepte que des questions classées « Nombres » ; le plafond de points est contrôlé sur le total prévisionnel et sur le maximum officiel de 19,5/130.
- Les 36 autres questions sont choisies en réduisant l’écart entre les points sélectionnés et les objectifs de pondération des quatre domaines.
- Les questions sont étiquetées avec `examBlock` et `calculatorPolicy` ; l’interface affiche la durée et la règle de calculatrice propres au livret.
- La sélection conserve une préférence légère pour les sources les plus récentes, en cohérence avec la pondération dégressive définie pour les audits (2026 40 %, 2025 30 %, 2024 15 %, 2023 10 %, 2022 5 %).

## Limites à connaître

La banque contient des exercices originaux de difficulté et de barème hétérogènes. La pondération de sélection vise donc à rapprocher le total de points des proportions officielles ; elle ne prétend pas reproduire exactement les 130 points ni les questions des épreuves officielles. La ventilation exacte des questions entre les livrets 2 et 3 n’est pas fixée par une règle de domaine dans le guide : la sélection répartit les 36 questions pondérées dans l’ordre des livrets, sans attribuer artificiellement un domaine exclusif à l’un ou l’autre.

## Vérifications réellement effectuées

- `scripts/quality-check.py` : OK, 834 exercices, 439 QCM contrôlés, 834 identifiants uniques. Deux consignes identiques restent signalées comme avertissements non bloquants.
- Syntaxe JavaScript : 3 scripts intégrés non vides vérifiés par `node --check`, aucune erreur.
- Simulation de 1 000 générations : 41 questions uniques à chaque fois ; 5 questions Nombres au livret 1 ; 16 questions au livret 2 ; 20 au livret 3 ; calculatrice interdite au seul livret 1 ; plafond de 15 % respecté dans les 1 000 cas. La part maximale observée du livret 1 est de 9,44 % du barème total.
- Répartition moyenne des points dans les 1 000 simulations : Nombres 37,6 %, Solides et figures 31,0 %, Grandeurs 14,4 %, Traitement de données 17,0 %. Ces écarts résiduels par rapport aux proportions officielles proviennent de la granularité et des barèmes hétérogènes des exercices disponibles ; la sélection est pondérée par points et non par nombre d’items.
- Version contrôlée : `VERSION.txt`, pied de page, manifeste et cache du service worker en 15.11.0.
- Archive ZIP : 153 fichiers, test d’intégrité ZIP réussi.

Les vérifications portent sur la qualité des données, la syntaxe et des simulations automatisées. Elles ne remplacent pas un test complet dans un navigateur avec chronométrage réel et parcours utilisateur.
