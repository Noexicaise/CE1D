# Audit de granularité – Compréhension de lecture (français) – V13.2.0

## Périmètre

Audit du chapitre « Comprendre un récit et un dossier documentaire » : 35 questions dans la banque de la version V13.1.0. L'objectif est de remplacer l'unique compétence générique `fr_lecture` par des compétences observables, sans créer une catégorie par question.

## Nouvelle répartition

| Compétence | Questions | Identifiants concernés |
|---|---:|---|
| Prélever et organiser les informations explicites | 6 | `lecture-q006`, `lecture-q008`, `lecture-q012`, `lecture-q015`, `fr-lecture-q016`, `fr-lecture-q028` |\n| Inférer et interpréter les informations implicites | 10 | `lecture-q001`, `lecture-q005`, `lecture-q010`, `lecture-q011`, `lecture-q014`, `fr-lecture-q019`, `fr-lecture-q024`, `fr-lecture-q025`, `fr-lecture-q031`, `fr-lecture-q034` |\n| Justifier une interprétation à partir d’indices | 4 | `lecture-q002`, `lecture-q004`, `lecture-q013`, `fr-lecture-q022` |\n| Comprendre la cohérence et l’organisation du récit | 9 | `lecture-q003`, `lecture-q007`, `fr-lecture-q020`, `fr-lecture-q021`, `fr-lecture-q026`, `fr-lecture-q027`, `fr-lecture-q029`, `fr-lecture-q030`, `fr-lecture-q033` |\n| Analyser et croiser des documents | 6 | `lecture-q009`, `fr-lecture-q017`, `fr-lecture-q018`, `fr-lecture-q023`, `fr-lecture-q032`, `fr-lecture-q035` |\n
**Bilan : 35 questions réparties en 5 compétences.** Chaque compétence comprend de 4 à 10 questions. Les groupes sont suffisamment larges pour éviter les réussites artificiellement spécifiques, tout en distinguant des gestes de lecture différents.

## Principes de classement

- **Prélever et organiser les informations explicites** : repérer les éléments directement présents, identifier l'information certaine, dégager le sujet et sélectionner les éléments essentiels d'un résumé ou d'un dénouement.
- **Inférer et interpréter les informations implicites** : déduire une situation, une émotion, une intention ou une signification qui n'est pas formulée directement.
- **Justifier une interprétation à partir d'indices** : sélectionner des indices pertinents et les relier explicitement à une interprétation ; cette compétence comprend aussi la compréhension de ce qu'une consigne de justification attend.
- **Comprendre la cohérence et l'organisation du récit** : chronologie, liens logiques, point de vue narratif, reprises nominales, organisation et cohérence d'un récit.
- **Analyser et croiser des documents** : distinguer témoignage, opinion et information, confronter des données, vérifier des divergences et tenir compte de la provenance des informations.

## Mise en œuvre technique

- Les 35 questions portent désormais un `competencyId` et un `competencyName` précis.
- Le champ `taxonomy.competency` est aligné sur le nouvel identifiant.
- L'identifiant générique initial est conservé dans `competencySourceId`.
- Le calcul de réussite granulaire de V13.0.0 est étendu au chapitre de compréhension de lecture.
- Les tentatives sont analysées uniquement pour les compétences effectivement présentes dans chaque tentative.
- Le chapitre n'est confirmé que lorsque ses cinq compétences sont confirmées.
- Les seuils et le nombre minimal de tentatives restent réglés au niveau du chapitre pour cette première étape.

## Compatibilité et données

Les tentatives anciennes contenant uniquement `fr_lecture` ne sont pas redistribuées artificiellement vers les cinq compétences. Les nouvelles tentatives alimenteront les compétences précises. Aucun historique, profil, progrès ou donnée Supabase n'a été supprimé.

## Limites identifiées

- Le groupe « Justifier une interprétation » ne compte que quatre questions ; il devra être enrichi avec des réponses construites et des exercices où l'élève cite précisément les indices du texte.
- La compétence « Analyser et croiser des documents » doit être enrichie par des dossiers plus longs avec tableaux, graphiques et documents de nature différente.
- La répartition sémantique ne remplace pas un audit de la qualité des distracteurs et des corrigés question par question.

## Contrôles de livraison

- 35 questions attribuées une seule fois.
- 5 compétences, chacune avec au moins 4 questions.
- Conservation de la traçabilité des identifiants génériques.
- Contrôle syntaxique des scripts et intégrité ZIP.
- README, CHANGELOG, pied de page, manifeste, version et cache du service worker mis à jour.
