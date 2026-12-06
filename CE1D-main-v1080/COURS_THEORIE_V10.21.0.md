# Renforcement des parcours théoriques — V10.21.0

## Objectif

La théorie en français et en sciences est renforcée pour se rapprocher de la structure didactique déjà présente en mathématiques : notions, explications, méthodes, exemple guidé, piège fréquent, habitude de travail et pause active.

## Français

Les huit chapitres disposent désormais de sections de cours approfondies :
- lecture et compréhension de dossiers ;
- grammaire : classes, groupes, fonctions, propositions, types et formes de phrases ;
- conjugaison : groupes, temps simples et composés, valeurs, accords et cohérence temporelle ;
- orthographe : accords, homophones, participe passé, infinitif, ponctuation et relecture ;
- production écrite ;
- compréhension à l’écoute ;
- organisation et cohérence ;
- vocabulaire et lexique.

## Sciences

Les huit chapitres disposent de sections approfondies : démarche scientifique, vivant, corps humain, énergie, matière, air/eau/sol, environnement et histoire de la vie et des sciences.

La leçon sur le vivant a été rectifiée en fonction des Socles de compétences fournis : la photosynthèse n'est pas présentée comme un savoir à certifier au niveau III ; les niveaux cellule, tissu, molécule et biosphère ne sont pas développés comme savoirs exigibles.

Les leçons énergie et matière distinguent les notions centrales des sujets de contexte. Les forces, les transformations énergétiques, les circuits, la chaleur, les états, les changements d'état, les propriétés physiques, les mélanges et les techniques de séparation sont expliqués.

## Correction fonctionnelle

Les chapitres « Énergie » et « Matière » étaient invisibles dans la liste des sciences malgré la présence de leurs exercices : les identifiants de domaine des chapitres ne correspondaient pas aux identifiants des rubriques. Les domaines ont été corrigés.

## Lecture audio

Les exercices de compréhension à l'écoute en français proposent maintenant une lecture vocale du script avec la synthèse vocale disponible dans le navigateur/appareil (`SpeechSynthesis`, voix française si installée). La transcription reste dans le volet réservé au lecteur. Le néerlandais conserve son mécanisme de lecture vocale existant.

Cette première intégration ne dépend pas du serveur Docker de l'utilisateur. Une intégration TTS Docker pourra être ajoutée après identification du service, de son API, de son mode d'authentification et de son URL HTTPS accessible depuis l'application.

## Limites

- Les cours sont une préparation pédagogique alignée sur les Socles fournis et les épreuves de référence, pas une reproduction exhaustive de chaque cours donné en classe.
- Les contenus qui dépendent d'une progression spécifique de l'enseignant doivent être confirmés avec les supports de classe.
- La synthèse vocale du navigateur dépend des voix installées et de la prise en charge du navigateur. Le service Docker reste une piste d'amélioration.
