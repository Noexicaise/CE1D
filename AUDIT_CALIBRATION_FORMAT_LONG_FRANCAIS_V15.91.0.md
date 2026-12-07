# Audit de calibration du format long de français — V15.91.0

## Périmètre
Audit statique du générateur de 40 questions, des banques de français, des règles de sélection et des minutages. Aucun test chronométré auprès d'élèves ni aucune comparaison exhaustive question par question avec une épreuve officielle n'a été réalisé.

## Constat principal
La sélection aléatoire précédente ne garantissait pas la représentation des niveaux 1, 2 et 3 dans les sous-ensembles tirés au sort. Une session pouvait donc être sensiblement plus facile ou plus difficile qu'une autre, même avec une composition thématique identique.

## Correctif
Le générateur applique désormais une sélection stratifiée par niveau pour les questions issues des banques lecture, écoute, langue et rédaction, ainsi que pour les questions non obligatoires des récits et dossiers. Les tâches documentaires obligatoires restent imposées. La variété demeure aléatoire à l'intérieur de chaque niveau.

Pour chaque sélection de taille n, le quota initial vise une répartition équilibrée entre les trois niveaux ; les places restantes sont complétées avec les questions disponibles. Si une banque ne contient pas assez de questions d'un niveau, le générateur complète sans bloquer la session.

## Clarification du bloc 2
Les neuf questions non rédigées de la banque « rédaction » sont présentées comme des exercices préparatoires à la rédaction. Elles ne sont pas assimilées à neuf productions écrites. Une seule tâche longue écrite est tirée dans ce groupe, et sa correction IA obligatoire est maintenue.

## Durées
Le paramétrage reste de 100 minutes par bloc, soit 200 minutes de travail hors pause. Il s'agit d'une durée de simulation dans l'application. L'audit statique ne permet pas de certifier qu'elle correspond au temps réel nécessaire à tous les élèves ni au minutage officiel d'une session donnée. Une validation nécessiterait des passations chronométrées représentatives.

## Préservation
Aucun contenu de question, réponse attendue, barème, profil, progression, compte, paramètre Supabase/RLS ou appel IA n'a été modifié. Les tâches obligatoires de vérification des affirmations et de sélection des sources sont conservées.
