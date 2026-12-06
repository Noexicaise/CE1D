# Audit et consolidation des compétences mathématiques – V13.1.0

## Pourquoi corriger la V13.0.0 ?

L'audit des 255 questions réparties dans les neuf chapitres a montré que l'affectation initiale par identifiant de compétence créait 48 catégories. Plusieurs étaient trop étroites : une seule question pouvait former une compétence à part entière. Une telle granularité aurait rendu les réussites difficiles à interpréter et parfois impossibles à confirmer dans un délai raisonnable.

## Nouvelle consolidation

Les identifiants de compétences ont été regroupés en domaines d'apprentissage plus cohérents. Les identifiants d'origine sont conservés dans `competencySourceId` afin de garder la traçabilité de l'affectation initiale.

| Chapitre | Questions | Compétences consolidées |
|---|---:|---|
| Nombres, numération et divisibilité | 23 | Nombres négatifs et relatifs (9); Numération et valeur des chiffres (9); Multiples, diviseurs et divisibilité (5) |\n| Calcul numérique et priorités opératoires | 24 | Calculs avec les nombres relatifs (10); Opérations, priorités et puissances (14) |\n| Calcul littéral et équations | 23 | Expressions littérales (19); Équations (4) |\n| Géométrie plane et transformations | 46 | Angles et propriétés angulaires (26); Triangles et quadrilatères (14); Transformations, symétries et repérage (6) |\n| Solides, vues, patrons et volumes | 34 | Reconnaître et décrire les solides (21); Vues, patrons et représentations (8); Volumes et conversions (5) |\n| Grandeurs, mesures et proportionnalité | 26 | Grandeurs et conversions (14); Proportionnalité et pourcentages (12) |\n| Fractions et nombres rationnels | 22 | Comprendre, représenter et comparer les fractions (19); Calculer avec les fractions (3) |\n| Statistiques et traitement de données | 37 | Lire et organiser des données statistiques (23); Calculer et interpréter des indicateurs statistiques (8); Lire et interpréter des graphiques (6) |\n| Probabilités et expériences aléatoires | 20 | Comprendre les expériences aléatoires (10); Dénombrer les issues et calculer des probabilités (6); Événement contraire (4) |\n
**Bilan : 255 questions et 23 compétences consolidées dans 9 chapitres.** Aucune compétence ne repose sur une seule question. Les groupes de petite taille (3 à 4 questions) restent identifiés comme des points à enrichir dans la banque d'exercices, plutôt que d'être artificiellement fusionnés avec des notions éloignées.

## Règles de suivi conservées

- Les trois dernières tentatives où la compétence est effectivement présente sont retenues.
- Les examens blancs restent exclus du calcul.
- Les pondérations récentes 1, 2 et 3 sont conservées.
- Les seuils de 75 % / 85 % et les minimums de 2 / 3 tentatives restent configurables au niveau du chapitre.
- Un chapitre n'est confirmé que lorsque toutes ses compétences sont confirmées.
- Les matières autres que les mathématiques ne sont pas modifiées dans cette version.

## Compatibilité des tentatives

Les tentatives réalisées en V13.0.0 avec les identifiants de compétence trop fragmentés restent dans l'historique, mais ne sont pas converties automatiquement vers les nouveaux groupes. La conversion d'un résultat agrégé sans détail question par question risquerait de créer une maîtrise non démontrée. Les tentatives précédant la V13.0.0 restent également conservées.

Aucune progression, aucun profil et aucune donnée Supabase n'ont été supprimés ou réinitialisés.

## Contrôles effectués

- Vérification de l'affectation des 255 questions : chaque question mathématique possède un identifiant consolidé.
- Vérification du nombre de compétences par chapitre : 2 à 3.
- Vérification qu'aucune compétence n'est alimentée par une seule question.
- Conservation de l'identifiant source de compétence pour chaque question.
- Mise à jour du changelog, du README, du pied de page, du manifeste, de la version et du cache du service worker.

## Limites et prochaine étape

La taille d'un groupe ne garantit pas à elle seule sa qualité pédagogique. Il faudra encore vérifier les niveaux de difficulté, les types de réponse et les objectifs réellement évalués à l'intérieur de chaque groupe. Les notions de puissances, conversions de volumes et fractions restent notamment à surveiller et à enrichir avec des exercices supplémentaires.
