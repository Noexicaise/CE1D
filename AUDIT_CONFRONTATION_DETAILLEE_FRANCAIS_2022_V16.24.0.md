# Audit détaillé — CE1D Français 2022 — Cap-CE1D V16.24.0

## Périmètre et méthode
Confrontation du questionnaire CE1D Français 2022 (`2022_quest.txt`) et du guide de passation/correction (`2022_corr.txt`) aux contenus et au générateur de Cap-CE1D. Pondération historique retenue : 2022 = 1/5, la plus faible de la série 2022–2026. Cette pondération sert à hiérarchiser les priorités, pas à écarter les compétences encore pertinentes.

## Structure de l’épreuve observée
- Livret 1 : écoute sur les technologies et la cybercriminalité (Q1–6), puis compréhension d’un récit de fiction (Q7–15).
- Livret 2 : production écrite — rédaction de la suite d’un récit — et compréhension du dossier informatif (Q16–18).
- Le questionnaire indique 43 points sur la couverture du livret 1 et 47 sur celle du livret 2 ; le guide attribue 35 points à l’écriture. Les totaux visibles sur les pages de garde ne doivent pas être confondus avec le seul barème de production écrite.

## Compétences et tâches observées
### Écoute (Q1–6)
Repérage de missions et de conseils, compréhension d’une prise de position justifiée, identification de moyens d’hameçonnage et de protection, conséquences du cyberharcèlement et fonction d’une application d’aide. La compétence centrale est la sélection d’informations précises dans un document oral informatif/interviewé, avec justification et conseils. Cap-CE1D couvre l’écoute et le prélèvement d’informations ; veiller à conserver des questions qui distinguent détail explicite, justification et synthèse. Le questionnaire indique le contexte d’écoute mais l’audio officiel n’est pas reproduit dans l’application : la synthèse vocale d’entraînement ne doit pas être présentée comme l’enregistrement officiel.

### Récit de fiction (Q7–15)
Les items évaluent l’identification d’un référent, la durée de l’action avec justification, l’interprétation d’une métaphore sans recopier, la décision d’un personnage et ses motifs, la relation entre deux fils narratifs, la formulation d’un dilemme et de ses conséquences, les motivations, la caractérisation justifiée d’un personnage et le rapprochement avec la légende du cheval de Troie. Les compétences à maintenir sont donc : inférence, interprétation, cohérence globale, liens entre parties du récit, justification par indices, caractérisation et intertextualité.

### Dossier informatif (Q16–18)
Q16 demande de relever, dans chacun des trois premiers documents, un impact positif et un impact négatif des nouvelles technologies, en veillant à ce que les six impacts soient différents. Q17 combine repérage d’une date dans le dossier et reformulation de trois éléments pour comparer le monde imaginé par Orwell au monde contemporain. Q18 demande d’expliquer une localisation rapide d’une personne blessée à partir des informations du dossier. Les compétences clés sont le croisement de documents, la sélection d’informations distinctes, la reformulation et l’explication d’un mécanisme à partir de sources.

### Production écrite
Consigne officielle : inventer la suite de l’histoire, se mettre dans la peau de l’auteur et respecter ses choix d’écriture ; 20 à 25 lignes ; respecter le narrateur et les temps du récit. Le guide de correction ventile les 35 points en canal de communication (1), genre et intention (16), cohérence textuelle (6) et langue (12). Les critères détaillés portent notamment sur procédés narratifs, cohérence spatiotemporelle, intrigue, personnages, narrateur, système des temps, cohérence interne, anaphores, organisateurs textuels, emploi des temps et ponctuation.

Le questionnaire annonce un risque de 0/12 en langue si la longueur n’est pas respectée. Le guide précise le seuil de sanction : moins de 15 lignes ou plus de 40 lignes. Il s’agit d’une règle de sanction distincte de la plage de longueur attendue de 20 à 25 lignes. L’application doit enseigner la consigne officielle de 20–25 lignes, sans remplacer ce seuil par 15–40.

## Modification apportée — q047
Ajout de `fr-redaction-q047`, tâche narrative longue avec contrainte explicite de 20 à 25 lignes, respect du narrateur et du système des temps, continuité de l’intrigue, des personnages et du cadre spatiotemporel. Le texte support du récit de fiction est rendu disponible dans le bloc 2 de la simulation pour que l’élève puisse s’y référer. Grille formative interne sur 15 points ; elle ne prétend pas reproduire le barème officiel de 35 points.

## Décision de couverture
Les formats argumentatifs 2023–2024 et les formats narratifs 2025–2026 restent conservés. Le générateur conserve une seule tâche longue par simulation et ne modifie pas les quotas de compréhension/écoute déjà établis. q047 est ajouté au vivier ; aucune priorité plus forte n’est accordée à 2022 malgré son ajout, car la pondération historique de 1/5 reste la plus faible.

## Contrôles et limites
Contrôles automatisés : structure JSON, unicité de l’identifiant, somme du barème interne à 15, longueur en lignes présente dans la consigne, inclusion dans le vivier long et rattachement du support fiction, cohérence des versions, syntaxe JavaScript et intégrité ZIP. Les contenus antérieurs des autres matières et les données de progression ne sont pas modifiés.

Non réalisés : test E2E navigateur/mobile, appel réel au service OpenAI, intégration Supabase/RLS, validation par un enseignant. L’audio officiel et les documents complets de passation ne sont pas embarqués comme ressources officielles jouables dans l’application.
