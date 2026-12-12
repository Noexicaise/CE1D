# Audit de représentativité et d'éligibilité — V15.25.0

## 1. Périmètre

Audit statique de la banque V15.24.0 :
- 858 questions réparties dans quatre matières ;
- 86 groupes de compétences construits à partir des identifiants de compétence ;
- examen des formats, niveaux/difficultés et tailles d'échantillon ;
- vérification du mécanisme de sélection des examens blancs de mathématiques.

## 2. Constat de représentativité

L'analyse a recensé :
- 7 groupes de compétences avec une seule question ;
- 9 groupes avec au plus deux questions ;
- 12 groupes représentés par un seul type de question ;
- 10 groupes dont les questions partagent une seule valeur de difficulté.

Ces chiffres sont des indicateurs de couverture, pas une preuve automatique d'insuffisance pédagogique. Plusieurs compétences récentes ont été introduites sous forme de réponses rédigées ciblées. Il faudra élargir leur couverture avant d'en faire des indicateurs de maîtrise très robustes.

## 3. Défaut fonctionnel avéré : sélection des examens blancs

Le générateur d'examens blancs de mathématiques filtre sur `q.taxonomy.examEligibility !== 'practice-only'`.

Or, 21 questions dont la source indique explicitement « Entraînement original » n'avaient pas ce marqueur dans `taxonomy`. Certaines avaient un marqueur absent du tout, et d'autres possédaient un champ `examEligibility` à un autre niveau de l'objet, que le générateur ne consultait pas.

Conséquence : ces questions pouvaient entrer dans la sélection des examens blancs malgré leur destination d'entraînement.

## 4. Correction V15.25.0

Le marqueur `practice-only` est ajouté au bon emplacement (`taxonomy.examEligibility`) pour les 21 questions concernées.

Effet attendu :
- les questions restent disponibles dans les exercices et entraînements ;
- elles sont exclues de la sélection automatique des examens blancs ;
- les autres questions et leurs critères de sélection restent inchangés.

Le nombre de questions candidates à l'examen blanc mathématique passe de 266 à 245 dans la banque analysée.

## 5. Limites et suites pédagogiques

- Les groupes à une ou deux questions doivent être examinés au cas par cas : certains sont de nouveaux objectifs ciblés, d'autres sont des compétences larges à consolider.
- La variété des formats doit être adaptée à la nature de la compétence ; il ne faut pas imposer artificiellement des QCM à une compétence de rédaction ou de justification.
- Un petit nombre de questions ne suffit pas à conclure qu'une compétence est maîtrisée durablement. Les règles de seuils et de tentatives restent à évaluer avec des scénarios réels.
- Cet audit ne prétend pas établir la représentativité officielle du CE1D 2027.

## 6. Vérifications

À contrôler dans cette livraison :
- les 21 marqueurs sont présents au bon emplacement ;
- aucune question marquée `practice-only` ne passe dans le pool d'examen ;
- les autres questions candidates restent inchangées ;
- la syntaxe JavaScript, les versions et l'intégrité de l'archive.

Les contrôles statiques ne remplacent pas un test complet dans un navigateur ni un test réel des services OpenAI et Supabase.
