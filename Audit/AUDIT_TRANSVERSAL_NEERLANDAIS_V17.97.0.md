# Audit transversal du Néerlandais — V17.97.0

## Périmètre

Audit de la banque de Néerlandais de Cap CE1D 2027, à partir de la V17.96.0.

- 10 chapitres et 476 questions examinés.
- 226 questions dans le chapitre de compréhension à l'audition.
- 221 références à des fichiers audio dans les exercices ; 59 fichiers audio distincts référencés.
- Tous les fichiers audio référencés sont présents dans l'archive.
- Vérification des champs de langue d'instruction, de la présence des consignes et réponses, de la taxonomie et des compétences.
- Relecture ciblée des exercices de production écrite et orale avec contraintes de longueur.

## Anomalie pédagogique corrigée : exemples trop courts

Dans le chapitre `schrijven-a2`, plusieurs consignes demandaient une production d'au moins 55 mots, mais les modèles de réponse étaient plus courts. Cela créait une contradiction entre la longueur exigée et l'exemple fourni à l'élève.

Les modèles des questions suivantes ont été développés pour respecter la longueur annoncée :

- `schrijven-a2-q006` à `schrijven-a2-q010`
- `schrijven-a2-q019` à `schrijven-a2-q029`

Les modèles des questions `schrijven-a2-q016`, `q017`, `q018` et `q030` respectaient déjà le minimum et ont été conservés.

Le modèle `schrijven-a2-q031` a été contrôlé : il compte 77 mots et respecte la consigne de 70 à 90 mots.

## Anomalie pédagogique corrigée : modèle oral trop bref

La question `spreken-q026` demande une présentation orale de 1 à 2 minutes. Le modèle précédent, avec 44 mots, était trop court pour servir d'exemple réaliste.

Il a été remplacé par un modèle de 141 mots, structuré en trois paragraphes et conservant un vocabulaire accessible au niveau visé.

## Contrôles complémentaires

- Les 476 questions possèdent une consigne.
- Les 221 références audio pointent vers des fichiers présents ; aucune référence audio manquante n'a été détectée.
- Les questions d'écoute `luisteren-q006` à `q010` sont des questions de stratégie d'écoute et de préparation, pas des écoutes associées à un enregistrement : l'absence de fichier audio y est intentionnelle.
- Les champs `instructionLanguage` des dix chapitres indiquent le français.
- Les identifiants de matière et de compétence contrôlés concordent avec la taxonomie.

## Limites

Les fichiers audio présents ont été vérifiés au niveau de leur existence et de leur association aux questions. Le contenu sonore des MP3 n'a pas été réécouté ni régénéré dans cet audit. Les questions les plus récentes ne contiennent pas toutes leur script source dans le JSON, ce qui limite la comparaison automatique mot à mot entre script et corrigé.

Aucun nouvel audio n'a été créé ou remplacé : toute génération audio du projet doit continuer à passer par l'application TTS de Julien hébergée sur son NAS.

## Modifications de V17.97.0

- Développement des modèles de production écrite trop courts pour respecter les minimums annoncés.
- Développement du modèle de production orale de 1 à 2 minutes.
- Synchronisation de VERSION, README, CHANGELOG, pied de page et cache du service worker.
- Aucun fichier audio, énoncé de question ni barème modifié.
