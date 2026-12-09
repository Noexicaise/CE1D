# Audit des critères de maîtrise — V16.58.0

## Résultats de l'inspection statique de V16.57.0

- 89 compétences sont suivies individuellement dans les chapitres disposant de métadonnées de compétence.
- Les 89 disposent d'au moins deux identifiants de question distincts dans leur banque ; aucune n'est structurellement empêchée d'atteindre le critère de diversité de deux questions.
- Le suivi des compétences exige des tentatives récentes suffisantes, une moyenne au seuil configuré et au moins deux questions distinctes.
- Les tentatives d'examens blancs sont exclues du calcul des maîtrises d'entraînement.
- Quatre chapitres portent le marqueur de validation humaine : production écrite en français, production écrite en néerlandais, expression orale et interaction en néerlandais. Les validations deviennent caduques dès qu'une tentative plus récente est enregistrée.
- Les 25 autres chapitres contenant des réponses de type `written` ne sont pas marqués pour validation humaine. L'inspection des types montre qu'il s'agit aussi de réponses courtes intégrées aux exercices de lecture, mathématiques et sciences ; le type technique `written` ne suffit donc pas à conclure qu'il s'agit d'une production écrite longue nécessitant une correction humaine.
- Dans les chapitres à compétences multiples, le chapitre n'est confirmé que si toutes les compétences suivies sont confirmées. La validation humaine est ensuite demandée au niveau du chapitre.

## Amélioration V16.58.0

L'audit parent rend maintenant visibles les preuves utilisées pour chaque compétence : nombre de tentatives prises en compte, nombre de questions distinctes et taille de la banque. Le compteur du tableau de synthèse est renommé « Tentatives du chapitre » pour éviter de le confondre avec le compteur par compétence.

## Règles préservées

Aucun critère, seuil, score, statut, mécanisme de validation, donnée de profil ou schéma Supabase n'a été modifié. Cette version améliore la lisibilité et la vérifiabilité des règles existantes.

## Limites

Il s'agit d'un audit statique du code et des banques intégrées. Il ne valide pas les cas réels de profils, l'expérience visuelle dans le navigateur, ni les synchronisations Supabase.
