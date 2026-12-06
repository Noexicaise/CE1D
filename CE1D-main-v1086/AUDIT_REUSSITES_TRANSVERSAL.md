# Audit transversal des réussites — V10.19.0

## Périmètre

L’audit couvre les 35 chapitres/compétences actuellement présents dans les quatre banques pédagogiques :

| Matière | Chapitres suivis par défaut |
|---|---:|
| Français | 8 |
| Mathématiques | 9 |
| Sciences | 8 |
| Langues modernes (néerlandais) | 10 |
| **Total** | **35** |

Il distingue les badges de motivation (efforts, régularité, examens) des réussites pédagogiques (maîtrise d’une compétence). Les deux notions ne doivent pas être confondues.

## Règle de confirmation

- La moyenne de compétence est calculée sur les trois dernières tentatives d’exercice du chapitre, en pondérant les résultats récents davantage : poids 1, 2 et 3.
- Par défaut, une réussite est confirmée à **85 %** après au moins **2 tentatives**.
- Le parent peut choisir **75 % ou 85 %** et exiger **2 ou 3 tentatives** pour chaque compétence.
- Les examens blancs ne sont pas inclus dans ces moyennes, afin de ne pas mélanger entraînement par chapitre et évaluation globale.
- Les compétences désactivées restent dans le programme, mais ne sont plus comptabilisées dans les réussites reconnues. Elles peuvent être réactivées à tout moment.

## Gestion des badges et objectifs personnalisés

Dans l’Espace parent → Résultats & compétences → Gestion des badges :

- masquer ou réactiver chacun des badges prédéfinis ;
- créer une réussite personnalisée avec un nom, une description et une condition ;
- conditions disponibles : nombre d’exercices terminés, moyenne générale minimale, moyenne minimale dans une matière, nombre de jours actifs ou nombre d’examens blancs terminés ;
- supprimer définitivement une réussite personnalisée.

Les badges masqués ne sont pas supprimés des résultats historiques. Les badges personnalisés sont stockés dans `progress.achievementBadgeSettings`.

## Interface

Dans l’Espace parent → Résultats & compétences → Audit des réussites :

- cocher/décocher une compétence pour l’ajouter ou la retirer du suivi ;
- régler son seuil de 75 % ou 85 % ;
- régler le nombre minimal de tentatives (2 ou 3) ;
- consulter la moyenne récente et l’état : à découvrir, à confirmer, en bonne voie, réussite confirmée ou à renforcer.

Dans l’espace élève → Mes réussites, la section « Compétences reconnues » ne montre que les compétences effectivement confirmées selon les critères actifs. Les badges de motivation et objectifs personnalisés restent séparés.

## Persistance et sécurité des données

Les préférences sont enregistrées dans `progress.achievementCriteria` et `progress.achievementBadgeSettings`, au même niveau que les tentatives et la progression du profil. Elles suivent donc la sauvegarde et la synchronisation habituelles. La fusion locale/Supabase préserve les critères personnalisés en donnant priorité à la modification la plus récente. Aucune colonne ou table Supabase n’est ajoutée ; aucune progression n’est supprimée ou recalculée de façon destructive.

## Limites pédagogiques à connaître

- Le score d’un chapitre est une moyenne de tentatives, pas une mesure psychométrique de maîtrise. La qualité et la difficulté des exercices peuvent varier.
- Le nombre d’essais améliore la stabilité du signal, mais ne garantit pas à lui seul la diversité des questions.
- Les compétences du néerlandais liées à la production orale restent évaluées par préparation et auto-évaluation ; l’application ne mesure pas la prononciation.
- Les seuils de 75 % et 85 % sont des paramètres pédagogiques de suivi, pas des seuils officiels de réussite au CE1D. Le seuil officiel de l’épreuve et la maîtrise d’un chapitre sont deux choses différentes.
- Le parent peut modifier les critères à tout moment ; l’historique des résultats reste inchangé.

## Contrôles effectués

- Syntaxe de tous les scripts JavaScript inline : vérifiée avec Node.js.
- Vérification des codes matières des badges Sciences (`sci`) et Langues modernes (`nl`) : corrigés.
- Vérification des références aux 35 chapitres et des paramètres autorisés : contrôles statiques.
- Vérification de la conservation de `achievementCriteria` dans la fusion de progression locale/Supabase.
- Archive ZIP : test d’intégrité à effectuer avant livraison.
- Le test complet en navigateur et un essai réel multi-appareils/Supabase restent à effectuer dans l’environnement de déploiement.
