# Audit transversal du français — V16.75.0

## Périmètre
Analyse statique de la banque intégrée à l’archive V16.74.0 : huit chapitres, 211 questions. Contrôle de la répartition, des formats, des difficultés, des consignes, des corrections et de la qualité des aides. Les épreuves CE1D officielles et les Socles ne sont pas inclus dans cette archive ; cet audit ne certifie donc pas la conformité externe de chaque activité.

## 1. Répartition des 211 questions

| Chapitre | Questions |
|---|---:|
| Compréhension à la lecture | 35 |
| Grammaire | 23 |
| Conjugaison et accords | 23 |
| Orthographe et ponctuation | 23 |
| Production écrite | 47 |
| Compréhension à l’écoute | 30 |
| Organisation et cohérence | 15 |
| Vocabulaire | 15 |
| **Total** | **211** |

La production écrite représente 47 questions, soit le bloc le plus volumineux. La compréhension à la lecture compte 35 questions et l’écoute 30. Les autres chapitres portent principalement sur les outils linguistiques et la structuration du texte.

## 2. Formats et difficultés

La taxonomie recense des QCM, réponses textuelles, réponses construites et tâches écrites. Les niveaux de difficulté 1, 2 et 3 sont présents dans chacun des huit chapitres. La production écrite est davantage concentrée sur les niveaux 2 et 3, ce qui est cohérent avec la complexité des tâches de rédaction.

Le champ `type` est absent dans plusieurs questions anciennes, mais la taxonomie `exerciseType` identifie leur format. Ce schéma historique est conservé dans cette version : aucune conversion globale du format de données n’a été faite, afin de ne pas risquer de modifier le comportement du moteur d’exercice.

## 3. Point fort : les tâches écrites sont accompagnées de critères

Les 36 questions identifiées comme réponses construites ou productions écrites possèdent une rubrique (`rubric`). Les consignes couvrent notamment :
- récit et suite de récit ;
- lettre et courriel adaptés au destinataire ;
- texte argumentatif avec thèse et arguments ;
- paragraphe informatif ;
- planification, révision et amélioration d’un brouillon ;
- reformulation, résumé et conclusion.

Les réponses modèles sont généralement présentées comme des exemples ou des réponses possibles, ce qui laisse une place à des productions différentes. La grille de correction doit rester prioritaire sur la comparaison mot à mot avec le modèle.

## 4. Défaut pédagogique ciblé : aides trop génériques

Vingt questions utilisaient encore des formulations génériques pour l’indice ou la remédiation. Ces aides ne disaient pas précisément quelle démarche appliquer à l’exercice.

### Correctif intégré
Les indices et remédiations de ces 20 questions ont été remplacés par des aides adaptées à leur compétence :
- inférence et justification à partir d’indices du texte ;
- cohérence temporelle ;
- nature et fonction grammaticales ;
- accord sujet-verbe et conjugaison ;
- distinction des homophones ;
- choix des connecteurs logiques ;
- planification et relecture d’une production.

Aucun énoncé, choix, réponse attendue, barème, difficulté ou rubrique n’a été modifié. Les 211 questions sont conservées.

## 5. Vigilances pédagogiques

- **Lecture :** veiller à maintenir une part suffisante de textes supports continus et de dossiers multi-documents, avec confrontation des sources et justification par indices.
- **Écoute :** les scripts sont fournis pour être lus à voix haute. Le niveau de difficulté réel dépend donc aussi du débit, de la diction et du nombre d’écoutes ; un script visible ne doit pas être accessible à l’élève pendant l’évaluation.
- **Production écrite :** les critères doivent évaluer la tâche, l’adaptation au destinataire, l’organisation, la cohérence, la langue et le respect de la longueur. Les productions personnelles ne doivent pas être corrigées uniquement par comparaison lexicale avec une réponse modèle.
- **Correction IA :** toute appréciation automatique d’une production longue doit s’appuyer sur la rubrique de la question, signaler les incertitudes et laisser la possibilité d’une validation humaine.
- **Langue :** vérifier les accords, la terminologie grammaticale et les formulations acceptant plusieurs analyses selon le contexte.

## 6. Vérification officielle restant à effectuer
Les Socles et les questionnaires officiels doivent être repris pour vérifier la couverture exacte des compétences, les formats, les consignes et les pondérations. Appliquer la règle du projet : 2026 comme référence prioritaire, puis pondération dégressive jusqu’à 2022. Les documents officiels ne sont pas présents dans l’archive analysée.

## 7. Contrôles techniques et limites
Les 211 questions ont été conservées. Les contrôles statiques de syntaxe JavaScript et d’intégrité ZIP sont effectués sur l’archive finale. Aucun test de navigateur, de lecture audio réelle, de correction IA en direct, d’impression, de connexion ou de persistance Supabase n’est revendiqué.

## Conclusion
La banque couvre les principaux axes de français et les 36 tâches écrites repérées disposent de rubriques. L’amélioration principale de cette version est la personnalisation de 20 aides et remédiations trop génériques, sans modifier les exercices ni leurs critères d’évaluation.
