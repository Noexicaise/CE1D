# Audit transversal du néerlandais — V16.76.0

## Périmètre
Analyse statique de la banque de néerlandais intégrée à la V16.75.0 : 226 questions dans dix chapitres. Vérification des types d’exercice, des réponses, explications, indices, remédiations, difficultés et de la langue des consignes. Les Socles et les questionnaires CE1D officiels ne sont pas inclus dans l’archive examinée ; la conformité externe reste à confirmer.

## 1. Répartition des 226 questions

| Chapitre | Questions |
|---|---:|
| Werkwoorden in de tegenwoordige tijd | 15 |
| Woordenschat – dagelijks leven | 15 |
| Zinsbouw en ontkenning | 15 |
| Tekstbegrip – comprendre un texte | 15 |
| Schrijven – phrases et documents simples | 15 |
| Luisteren – comprendre un message oral | 30 |
| Lezen – textes et documents du quotidien | 36 |
| Schrijven – messages et textes courts | 30 |
| Spreken – présenter et décrire | 25 |
| Interactie – dialoguer et réagir | 30 |
| **Total** | **226** |

Les cinq premiers chapitres forment un parcours de démarrage de 15 questions chacun. Les chapitres plus développés ajoutent compréhension de documents, écoute, expression orale et interaction.

## 2. Défaut technique corrigé : 60 QCM sans type explicite

Soixante questions des cinq premiers chapitres avaient une taxonomie `exerciseType: choice` et un tableau de choix, mais aucun champ `type`. Le moteur pouvait donc recevoir des métadonnées incomplètes selon le chemin de rendu ou de correction.

### Correctif intégré
Ajout de `type: choice` aux 60 questions concernées. Les choix, index de réponse, énoncés, explications, points et niveaux sont inchangés.

## 3. Difficulté et progression

La banque contient 79 questions de niveau 1, 138 de niveau 2 et 9 de niveau 3. Le niveau 3 est donc peu représenté (environ 4 %). Il conviendra de vérifier avec les épreuves officielles si ce niveau est suffisamment entraîné, en particulier pour les textes plus longs, les inférences et les productions autonomes. Aucun exercice difficile n’a été ajouté sans validation des attendus officiels.

Les domaines couverts sont :
- présent des verbes et formes fréquentes ;
- vocabulaire de la vie quotidienne ;
- ordre des mots et négation ;
- compréhension écrite ;
- phrases et documents simples ;
- compréhension de messages oraux ;
- lecture de documents fonctionnels ;
- rédaction de messages et textes courts ;
- présentation orale ;
- interaction et réactions en dialogue.

## 4. Expression orale et interaction

Les 25 tâches de présentation orale et les 30 tâches d’interaction possèdent des rubriques ou critères d’évaluation. Les tâches orales ne peuvent toutefois pas être validées par une simple comparaison exacte au modèle : l’évaluation doit considérer l’intelligibilité, la réalisation de la tâche, la pertinence des informations et les structures linguistiques attendues. La prononciation et la fluidité nécessitent une écoute réelle ou un dispositif d’évaluation audio adapté.

## 5. Consignes en français et langue cible

Les introductions de chapitres précisent désormais le rôle du français et du néerlandais : le français sert à expliquer les méthodes et les attentes ; les phrases, documents et formulations néerlandaises constituent les supports d’apprentissage ou d’évaluation.

**Point de vigilance non résolu :** plusieurs questions des cinq premiers chapitres sont elles-mêmes formulées en néerlandais (par exemple « Wat betekent…? », « Kies de juiste… », « Vul aan… »). Elles ne sont pas toutes accompagnées d’une traduction française au niveau de chaque item. Les notes ajoutées aux introductions clarifient le principe, mais ne remplacent pas une traduction systématique des consignes. Une prochaine passe devra reprendre ces 60 questions une à une pour distinguer la consigne à traduire du contenu en néerlandais à conserver.

## 6. Écoute et supports audio

Les questions d’écoute comportent des champs `audioText` et `audioLabel`. Il s’agit de scripts de support ; la présente vérification statique ne prouve pas qu’une lecture audio est disponible ou correctement déclenchée dans l’application. En situation d’évaluation, le texte du script ne doit pas être visible à l’élève pendant l’écoute.

## 7. Contrôles de correction

Les 226 questions disposent d’un énoncé, d’une réponse, d’une explication, d’un indice et d’une remédiation. Les 68 tâches de type `written` ont une rubrique. Il faut néanmoins conserver une correction tolérant les formulations équivalentes, les variations orthographiques acceptées et les réponses cohérentes avec la consigne.

## 8. Vérification officielle restant à effectuer
Reprendre les Socles et les épreuves officielles, avec 2026 comme référence prioritaire et une pondération dégressive jusqu’à 2022. Contrôler le niveau attendu, les compétences réellement évaluées, les types de documents, les consignes, le vocabulaire et les productions attendues. Les documents officiels ne sont pas présents dans cette archive.

## 9. Limites
Audit statique du contenu uniquement. Pas de test navigateur/mobile, audio réel, micro, correction IA, impression, connexion ou persistance Supabase. La traduction française item par item des consignes néerlandaises reste à effectuer.

## Conclusion
La correction principale de cette version est la complétion des métadonnées de 60 QCM. Les rubriques des tâches orales et écrites sont présentes. Le rapport identifie aussi une dette pédagogique importante : traduire systématiquement en français les consignes des items concernés, tout en préservant les phrases et documents néerlandais qui constituent l’objet de l’exercice.
