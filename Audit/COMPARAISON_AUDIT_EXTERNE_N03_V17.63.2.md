# Comparaison de l’audit externe N°03 avec V17.63.1

**Référence de l’audit :** V17.62.77. **Version inspectée :** V17.63.1. Cette comparaison est statique, réalisée sur l’archive locale ; elle ne remplace pas un test navigateur ou sur iPhone.

## Résultats vérifiés

| Point de l’audit N°03 | État dans V17.63.1 | Conclusion |
|---|---:|---|
| Images officielles | 215 références, 60 fichiers présents, 155 absents | Non résolu |
| PDF référencés | 10 références, 0 fichier présent | Non résolu (9 PDF d’épreuves et le PDF Socles) |
| MP3 | 74 présents ; 71 références MP3 directes dans l’index ; 3 non référencés (NL45–NL47) | Amélioré : l’audit signalait 21 orphelins sur V17.62.77 ; il en reste 3 identifiés |
| Manifeste central audio | Version 17.62.77 | Incohérence de version corrigée en 17.63.2 |
| Pré-cache audio | 37 MP3 sur 74 | Insuffisant ; porté à 74/74 en V17.63.2 |
| Réponses partielles HTTP 206 | Le code tentait `cache.put` pour toute réponse `ok`, y compris 206 | Défaut confirmé ; correction en V17.63.2 (cache uniquement si statut 200) |
| Cache service worker | `cap-ce1d-2027-v17-63-1` | Version déjà cohérente ; passe à `cap-ce1d-2027-v17-63-2` |

## Français : évolution constatée depuis l’audit

La banque comporte 8 chapitres. Le chapitre lecture contient 45 questions, dont 11 réponses rédigées. Deux ressources de lecture longue sont présentes : un dossier documentaire d’environ 1 570 mots et un récit d’environ 1 831 mots (comptage automatique du texte extrait, balises HTML retirées). Le constat ancien de textes de lecture limités à environ 560 mots ne décrit donc plus complètement V17.63.1.

Cela ne suffit toutefois pas à conclure que la lecture est au niveau de l’épreuve : il reste à vérifier la qualité des questions, la répartition des compétences et la présence de plusieurs textes longs dans une simulation complète. Le format de l’examen blanc français reste annoncé comme 40 questions, mais son contenu et sa pondération doivent faire l’objet d’un audit pédagogique dédié.

## Mathématiques : état à approfondir

La banque comporte toujours 9 chapitres, dont solides, statistiques et probabilités. Leur présence ne démontre pas à elle seule une couverture conforme aux domaines et formats officiels. Les constats de l’audit sur les 11,7 % de points sans domaine, les suites de figures, les invariants et le total de 72 points ne peuvent pas être déclarés résolus sur la seule base de la présence des chapitres. Une comparaison question par question avec les référentiels et les examens 2022–2026 reste nécessaire.

## Points non validés par cette comparaison

- Safari/iOS : aucun appareil réel n’a été testé.
- Fonction IA en production : non testée.
- Les 560 fichiers Markdown : non relus.
- Liens PDF et images : aucun fichier source/licence n’a été fourni ici ; aucune ressource officielle n’a été reconstituée ni supprimée.
- Néerlandais : les trois audios NL45–NL47 restent en attente d’association à des exercices ; ils ne sont pas activés.
- Sciences : la revue pédagogique des formats officiels reste à poursuivre.

## Décision de développement

Le correctif technique audio est appliqué en V17.63.2 sans modifier les contenus pédagogiques. Le prochain chantier recommandé est un audit de fond du Français (textes longs, compréhension, production écrite et simulation), puis une revue structurée des domaines et formats de Mathématiques. Les images/PDF officiels ne seront rétablis qu’à partir de sources autorisées et vérifiables.
