# Audit transversal de la théorie — V16.29.0

Date : 7 décembre 2026. Périmètre : 35 chapitres, 4 matières, 874 questions recensées dans DATA au début de l'audit. Cet audit combine contrôles structurels automatisés et relecture ciblée des domaines explicitement signalés par l'utilisateur. Il ne constitue pas une validation officielle par la Fédération Wallonie-Bruxelles ni une certification de couverture exhaustive du CE1D.

## Résultat de structure

Chaque chapitre possède une théorie d'introduction, au moins cinq étapes guidées, un exemple, un piège fréquent, une méthode et un contrôle formatif (structure du modèle de données). Les banques ont au moins 12 questions par chapitre. La seule longueur d'un cours ne prouve toutefois pas sa qualité ni sa suffisance.

| Matière | Chapitres | Constat ciblé |
|---|---:|---|
| Français | 8 | Grammaire (7 étapes, 538 mots d'étapes guidées) et conjugaison (7, 513 mots) sont parmi les chapitres les plus développés. Les notions de nature/fonction, groupes, fonctions, accords, temps simples/composés et valeurs des temps sont traitées. À maintenir : distinctions COD/COI/attribut, accord du participe passé et choix des temps dans les textes. |
| Mathématiques | 9 | Tous les chapitres ont 5 à 10 étapes guidées. Les cours de géométrie, proportionnalité, solides et données sont particulièrement développés. Contrôler à chaque ajout que les exemples montrent les étapes de calcul et les unités ; préciser explicitement la calculatrice quand elle est autorisée. |
| Sciences | 8 | Les contenus sont répartis entre théorie introductive et étapes guidées. Énergie (9 étapes) et corps humain (7) sont structurés. À consolider lors d'une prochaine passe : chaînes de causalité, distinction observation/interprétation/hypothèse, lecture de schémas et tableaux, vocabulaire précis, protocole/variables et limites d'une expérience. Ne pas déduire la suffisance d'un cours de sa seule longueur. |
| Néerlandais | 10 | Les étapes sont disponibles en français pour guider l'apprentissage, avec lexique, structures, lecture, écoute, écriture et oral. La priorité est de fournir des exemples contextualisés, des modèles de phrases et une progression du guidage vers l'autonomie. Les compétences orales demandent toujours une appréciation adaptée ; un QCM ne les certifie pas. |

## Contrôle pédagogique ciblé

### Français — grammaire et conjugaison

Les chapitres dépassent le simple mémo : ils distinguent nature et fonction, identifient les groupes et leurs noyaux, décrivent les fonctions principales et relient le sujet aux accords. La conjugaison présente radical/terminaison, groupes verbaux, temps simples et composés, auxiliaires, participe passé et valeurs temporelles. Les exercices et les rétroactions doivent continuer à demander une justification grammaticale, et non uniquement une étiquette à mémoriser.

Points à vérifier lors d'une validation enseignant :
- COD/COI et attribut du sujet/du COD : tests de reconnaissance et cas limites ;
- accord du participe passé avec avoir/être et verbes pronominaux, dans les limites du programme ;
- concordance des temps et choix imparfait/passé simple/passé composé dans un récit ;
- distinction entre classe grammaticale et fonction dans des phrases longues.

### Sciences

La structure couvre démarche scientifique, vivant, matière, énergie, corps humain, air/eau/sol, environnement et histoire des sciences. Les supports d'étude doivent systématiquement relier vocabulaire, modèle ou schéma, observation, explication causale et transfert à une situation concrète. Les notions sensibles à vérifier dans les corrigés sont les changements d'état et mélanges, circuits et transferts d'énergie, besoins et fonctions du vivant, système digestif/respiratoire/circulatoire, cycles de l'eau et matière, impacts humains et lecture critique de données.

## Fonctionnalités cosmétiques ajoutées

1. Badges : hauteur de carte homogène par grille, dimensions d'icône normalisées, titres et descriptions limités visuellement pour éviter les tuiles disproportionnées. Sur mobile, hauteur souple et texte non tronqué autant que possible.
2. Thème : modes automatique (préférence système), clair et sombre ; le choix est conservé localement sur l'appareil. Le mode auto suit les changements de préférence système.
3. Export de cours : bouton « Exporter les cours » avec portée chapitre, matière ou quatre matières. Le document généré inclut une couverture, un sommaire, les objectifs, cours, étapes guidées, schémas disponibles, exercices et corrigés. Impression A4 et dialogue système « Enregistrer au format PDF ».

## Limites / suite nécessaire

- La qualité et l'exhaustivité disciplinaires ne peuvent être garanties par les métriques de longueur/structure. Une relecture par enseignant reste requise, en particulier en sciences et pour les attendus exacts du CE1D 2027.
- L'export dépend de la fonction d'impression du navigateur ; les couleurs d'arrière-plan peuvent nécessiter l'option « imprimer les arrière-plans ». Aucun fichier PDF binaire n'est généré côté serveur.
- Le thème est appliqué aux principaux composants ; certains éléments tiers ou styles en ligne peuvent conserver des couleurs fixes et nécessiter une passe visuelle complémentaire.
- Tests réalisés : parsing JSON DATA, syntaxe des scripts JavaScript, synchronisation des métadonnées et contrôle ZIP. Pas de test E2E navigateur/mobile, de vérification imprimante réelle, ni de validation enseignant.
