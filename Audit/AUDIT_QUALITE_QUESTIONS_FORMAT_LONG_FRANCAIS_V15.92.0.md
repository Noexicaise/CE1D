# Audit de qualité des questions du format long de français — V15.92.0

## Périmètre et méthode
Examen statique du générateur du format long et des banques utilisées pour composer les 40 questions. Vérification des types de tâches, des consignes, des critères de sélection de la production écrite longue et du maintien de la correction IA. Cet audit ne constitue pas une validation exhaustive de chaque distracteur par un jury enseignant et ne remplace pas une passation auprès d'élèves.

## Anomalie importante corrigée
En V15.91.0, la production présentée comme « longue » était tirée parmi toutes les questions de type `written` de la banque rédaction. Cette banque contient aussi des tâches courtes : préparer un plan, reformuler un message, relier des phrases, rédiger une conclusion ou améliorer un brouillon. Une tâche courte pouvait donc être sélectionnée à la place d'une rédaction développée.

Le tirage est désormais limité aux trois sujets qui demandent explicitement une longueur définie :
- `fr-redaction-q021` : texte argumentatif d'environ 120 à 150 mots ;
- `fr-redaction-q022` : suite de récit de 100 à 130 mots ;
- `fr-redaction-q029` : suite de récit de 100 à 130 mots.

Les tâches courtes restent disponibles dans les parcours d'entraînement et ne sont plus éligibles à la place de la production longue de l'examen.

## Clarification de l'intitulé du bloc 2
Les neuf autres questions tirées de la banque rédaction sont des questions non rédigées portant sur les méthodes d'écriture. Elles ne sont pas neuf productions écrites ni neuf exercices de rédaction longue. L'intitulé de l'examen a été corrigé pour refléter cette réalité.

## Autres observations de qualité
- La banque de lecture contient des questions partageant parfois un même court extrait ; ce fonctionnement peut être pertinent pour vérifier plusieurs compétences, mais il faut éviter de confondre répétition du support et diversité des compétences.
- Certains items de niveau 3 portent sur des connaissances procédurales simples. Le niveau déclaré dans la banque doit donc être considéré comme une indication pédagogique à réexaminer lors de l'audit question par question, et non comme une mesure psychométrique validée.
- Les distracteurs manifestement éloignés de la bonne réponse sont à surveiller : ils peuvent rendre certains QCM trop faciles sans réellement discriminer la compréhension.
- Les supports de récit et dossiers doivent être lus avec l'ensemble des questions qui s'y rapportent ; une question isolée ne suffit pas à valider l'équité de l'ensemble.

## Correction IA et intégrité du barème
Les réponses de type `written` continuent d'exiger une analyse IA réussie avant de passer à la question suivante. Les critères, points, réponses attendues et contenus pédagogiques n'ont pas été modifiés dans cette version. Les deux tâches documentaires obligatoires restent imposées.

## Limites
Aucun test chronométré auprès d'élèves, test navigateur/E2E, appel réel à OpenAI, ni validation externe des questions et distracteurs n'a été réalisé. Les durées de 100 minutes par bloc restent des paramètres de simulation.
