# Simulation du générateur d’examens de Mathématiques – V17.63.11

Date : 21/12/2026  
Version source : V17.63.10  
Méthode : exécution locale de 100 passations du générateur `buildLongMathExam()` avec la banque et les fonctions exactes de la version source. Chaque passation est générée indépendamment, sans historique d’examens antérieurs. Les résultats sont descriptifs : l’algorithme comporte une part aléatoire et 100 simulations ne constituent pas une preuve exhaustive.

## Résultats

| Indicateur | Résultat observé |
|---|---:|
| Questions par examen | 41 dans les 100 passations |
| Vivier admissible | 455 questions |
| Chapitres représentés | 9/9 dans chaque passation |
| Modèles distincts | 41/41 dans chaque passation |
| Barème total | moyenne 70,97 pts ; min. 64 ; max. 78 |
| Livret 1 | moyenne 6 pts ; min. 6 ; max. 6 |
| Calculatrice livret 1 | 5 questions sans calculatrice dans les 100 passations |
| Plafond livret 1 | maximum observé 9,38 % du total, sous le plafond de 15 % |

## Répartition par domaine

| Domaine | Cible de référence | Moyenne simulée | Étendue observée |
|---|---:|---:|---:|
| Nombres | 40,8 % | 40,3 % | 26–32 pts |
| Solides et figures | 30,0 % | 28,2 % | 17–23 pts |
| Grandeurs | 13,8 % | 15,8 % | 9–14 pts |
| Traitement de données | 15,4 % | 15,8 % | 10–14 pts |

Les quatre domaines sont présents dans chaque passation. L’écart le plus visible concerne les solides et figures, légèrement sous la cible, et les grandeurs, légèrement au-dessus. Ces écarts restent modérés et ne justifient pas à eux seuls une modification des coefficients.

## Profils de tâches

| Profil | Référence | Moyenne simulée |
|---|---:|---:|
| Ressources | 57,7 % | 56,8 % |
| Tâches simples | 20,8 % | 21,8 % |
| Tâches complexes | 10,8 % | 10,0 % |
| Justification / argumentation | 10,8 % | 11,4 % |

Les profils moyens sont proches des repères utilisés par le générateur. Les écarts ne montrent pas de déséquilibre systématique majeur sur cet échantillon.

## Limites et décisions

- Le barème moyen de 70,97 points est nettement inférieur au repère de 130 points des sujets officiels. Le générateur le signale déjà à l’élève ; il s’agit d’une simulation pédagogique et non d’une reproduction du barème officiel.
- La sélection conserve les 9 chapitres et évite les répétitions de modèle dans les examens simulés.
- Le premier livret respecte les contraintes de calculatrice et de plafond de points.
- Les résultats dépendent du hasard, du vivier disponible et des profils déclarés dans les métadonnées des questions.
- Cette simulation ne contrôle ni la difficulté réelle, ni l’équivalence psychométrique, ni la qualité pédagogique des items, ni le temps réel de passation.

## Conclusion

Aucune modification de la banque, des exercices, des barèmes ou des coefficients n’est appliquée dans cette version. Le générateur présente une couverture stable sur les dimensions contrôlées. La priorité pédagogique suivante est d’examiner la qualité et la profondeur des exercices dans les domaines moins fournis, en particulier Grandeurs et Probabilités, plutôt que d’ajuster immédiatement les quotas. Une future simulation plus large pourra confirmer la stabilité des résultats.
