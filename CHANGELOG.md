## V17.192.0 — actualisation du cache des profils inactifs après synchronisation cloud

- Après une fusion et une écriture Supabase réussies, les données d’un profil qui n’est plus actif sont désormais réécrites dans son cache local indépendant.
- Cela évite qu’un rechargement hors connexion restaure une ancienne copie locale alors qu’une synchronisation cloud récente avait déjà enrichi ou fusionné les données de ce profil.
- Pour le profil actif, les clés locales historiques restent mises à jour comme auparavant ; le cache inactif n’est écrit qu’après confirmation de la sauvegarde cloud.
- Si l’écriture du cache échoue (quota ou stockage indisponible), la sauvegarde cloud reste acquise et un avertissement est journalisé ; aucune progression cloud n’est annulée.

## V17.191.0 — protection contre la perte de données lors d’un changement de profil

- Le changement de profil est désormais annulé si l’enregistrement du profil courant dans son cache local indépendant échoue.
- Les erreurs de stockage pendant la capture du profil courant sont interceptées ; l’application reste sur le profil dont les données sont encore présentes dans les clés locales actives.
- Un message explicite invite à libérer de l’espace ou à réessayer au lieu de basculer silencieusement vers un autre profil.
- Le changement de profil retourne un résultat booléen (`true` si le changement a été effectué, `false` s’il a été bloqué).
- Cette protection évite qu’un échec de cache soit suivi de l’écrasement des clés globales par les données du profil suivant.

## V17.190.0 — conservation locale indépendante des profils

- Chaque profil quitté dispose désormais d’un cache local dédié, indexé par son identifiant et distinct des clés de progression du profil actif.
- Au démarrage, les caches valides des profils inactifs sont restaurés en mémoire avant la synchronisation, afin qu’un rechargement hors connexion ne les réduise pas à leurs seules métadonnées.
- Lors d’un changement de profil, les données courantes sont d’abord capturées, puis mises en cache avant le chargement du profil suivant.
- Le cache d’un profil est retiré uniquement après copie de ses données dans les clés locales actives ; les caches invalides sont ignorés et les erreurs de quota sont signalées sans interrompre l’application.
- La suppression d’un profil retire également son cache local.

## V17.189.0 — priorité aux suppressions explicites de brouillons

- Les marqueurs `deleted` ne sont plus traités comme une simple version concurrente d’un brouillon actif.
- Une suppression horodatée écarte les copies antérieures, évitant qu’une ancienne copie soit conservée comme alternative conflictuelle.
- Un brouillon réellement recréé après la suppression reste admissible et peut redevenir actif.
- La fusion répétée reste idempotente pour les marqueurs de suppression.

## V17.188.0 — vidage des modifications concurrentes lors de la synchronisation immédiate

- Une synchronisation déclenchée en arrière-plan vérifie désormais si une nouvelle modification est arrivée pendant l’écriture Supabase.
- Les révisions successives sont envoyées dans une boucle bornée, au lieu de laisser la dernière modification dépendre d’un minuteur susceptible d’être suspendu par iOS.
- Si des modifications continuent d’arriver après cinq passes, la synchronisation reste marquée comme en attente et les mécanismes de reprise habituels restent actifs.
- Une tentative déjà en cours est attendue avant de relancer le vidage, afin d’éviter des écritures simultanées inutiles.

## V17.187.0 — sauvegarde immédiate lors du passage en arrière-plan

- Une sauvegarde en attente n’attend plus uniquement le minuteur de 1,2 seconde lorsque l’application passe en arrière-plan ou que la page est masquée.
- Le navigateur déclenche une tentative immédiate de synchronisation à `visibilitychange` et `pagehide`, ce qui réduit le risque de perdre la dernière modification si iOS suspend l’application.
- Les tentatives sont dédupliquées et le marqueur de synchronisation en attente n’est effacé qu’après une écriture cloud réussie.
- Cette sauvegarde reste une tentative au mieux : les navigateurs ne garantissent pas l’achèvement d’une requête réseau pendant `pagehide`.

## V17.186.0 — synchronisation des suppressions de brouillons d’exercices

- La validation d’une tentative ne supprime plus silencieusement l’entrée du brouillon local.
- Elle écrit un marqueur de suppression horodaté, synchronisable entre appareils.
- Une ancienne copie distante ne peut ainsi plus faire réapparaître le brouillon terminé lors d’une fusion ultérieure.
- Le comportement de suppression manuelle et la structure des brouillons existants restent inchangés.

## V17.186.0 — respect des résolutions de conflits entre appareils

- Une résolution explicite de brouillon est désormais horodatée comme une sauvegarde à part entière.
- Lors d’une fusion, les anciennes copies et alternatives antérieures à cette résolution sont ignorées : elles ne peuvent plus réintroduire un conflit déjà tranché.
- Une modification indépendante dont la date est postérieure à la résolution reste conservée et signalée comme un nouveau conflit.
- Le marqueur de résolution est conservé dans les synchronisations successives pour rendre le comportement stable, quel que soit l’ordre d’arrivée des copies.
- Validation automatisée : résolution conservée dans les deux ordres de fusion, anciennes alternatives écartées, modifications postérieures et modifications parallèles toujours détectées.
- Aucun contenu pédagogique, barème, exercice, audio ou visuel officiel n’a été modifié.

## V17.184.0 — conservation des brouillons en cas de travail simultané

- La fusion des brouillons d’exercices et d’examens conserve désormais la version la plus récente ainsi qu’une version alternative lorsqu’elles sont réellement différentes.
- Les marqueurs de conflit ne sont plus supprimés au chargement de la progression ; le mécanisme de résolution existant peut donc présenter les deux versions à l’élève.
- À la reprise d’un examen, une copie cloud signalant un conflit est prioritaire sur la copie locale isolée, afin de ne pas masquer l’alternative à restaurer.
- Le nombre de versions concurrentes conservées est limité à deux par brouillon pour éviter une croissance incontrôlée des données synchronisées.
- Aucun contenu pédagogique, barème, exercice, audio ou visuel officiel n’a été modifié.

## V17.183.0 — fusion fiable du temps de travail entre appareils

- Les compteurs de temps sont désormais suivis par appareil, avec une base historique conservée pour les données antérieures à cette version.
- La fusion Supabase prend le maximum observé pour chaque compteur d’appareil, puis additionne les compteurs distincts : une même période synchronisée plusieurs fois n’est pas doublée, tandis que le temps travaillé en parallèle sur deux appareils n’est plus perdu.
- Les temps par matière utilisent la même logique ; l’historique des séances reste dédupliqué et conservé.
- Migration transparente des anciennes sauvegardes et données cloud vers le suivi version 3, sans remise à zéro des temps existants.
- Aucun contenu pédagogique, barème, exercice, audio ou visuel officiel n’a été modifié.

## V17.182.0 — cohérence documentaire de la version

- Correction de l’introduction du README, qui mentionnait encore V17.180.0 malgré l’en-tête V17.181.0.
- Synchronisation de VERSION.txt, des deux pieds de page, du manifeste et du cache du service worker en V17.182.0.
- Aucun changement des contenus pédagogiques, des barèmes ou des données de progression.

## V17.181.0 — dénominateurs complets pour les résultats provisoires

- Les questions écrites en attente de correction IA restent incluses dans le barème total des examens et des entraînements. Elles ne reçoivent aucun point tant qu’une correction IA valide n’est pas disponible.
- Les résultats par matière et par compétence incluent désormais aussi les questions en attente dans le total possible ; le nombre de questions effectivement corrigées reste distinct.
- Le score final n’est calculé qu’une fois toutes les réponses construites corrigées par l’IA.
- Synchronisation de VERSION.txt, README, CHANGELOG, manifeste, pied de page et cache du service worker.

## V17.180.0 — cohérence des scores après correction IA tardive

- Le pourcentage provisoire est désormais calculé sur le barème total de l’examen, et non uniquement sur les questions déjà corrigées.
- Les bilans par matière et par compétence conservent le nombre total de questions et de points possibles ; les points obtenus ne sont ajoutés que pour les réponses réellement corrigées.
- Le nombre de réponses corrigées reste indiqué séparément, ce qui évite de présenter un sous-ensemble corrigé comme un examen complet.
- Le manifeste, VERSION.txt, README, CHANGELOG et le cache du service worker sont synchronisés en V17.180.0.
- Aucun contenu officiel, barème de question ou donnée Supabase n’est modifié.

## V17.179.0 — reprise des corrections IA après examen

- Le corrigé détaillé affiche une action de relance pour chaque réponse construite qui n’a pas encore reçu de correction IA valide.
- Une correction tardive valide est enregistrée dans le détail de la tentative existante ; aucune nouvelle tentative d’examen n’est créée.
- Le score, le statut provisoire/final, les bilans par matière et par compétence ainsi que l’historique sont recalculés à partir des réponses effectivement corrigées.
- Le score personnel estimé reste informatif et n’est jamais utilisé comme score IA.
- En cas d’échec de la relance, la réponse reste en attente et l’élève peut réessayer.

## V17.178.0 — auto-évaluation strictement informative

- Une auto-évaluation de réponse construite ne crée plus de points, de réponse correcte ou de pourcentage provisoire.
- Les points et les bilans de compétences ne prennent en compte que les réponses corrigées automatiquement ou validées par la correction IA.
- L’estimation personnelle de l’élève est conservée séparément à titre de retour personnel ; si une correction IA arrive ensuite, elle ne peut pas être confondue avec le score attribué.
- Le message affiché en cas d’indisponibilité de l’IA précise que l’auto-évaluation n’est pas intégrée au score.

## V17.177.0 — priorité effective à la correction IA en examen

- Les auto-évaluations de l’élève ne sont plus utilisées pour calculer les points, le pourcentage provisoire ou les bilans de compétences d’un examen.
- Les réponses construites sans correction IA valide restent explicitement en attente ; le résultat provisoire ne porte que sur les questions corrigées automatiquement.
- L’auto-évaluation et les critères cochés restent visibles à titre informatif dans le corrigé détaillé.
- Aucun barème, corrigé attendu, contenu officiel ou résultat déjà enregistré n’est modifié.

## V17.176.0 — sécurisation de la génération des examens de français

- Le générateur ne sélectionne plus un dossier documentaire qui ne contient pas les deux tâches écrites obligatoires (vérification et sélection de source). Si la banque ne permet plus de respecter ces prérequis, il renvoie un examen invalide vide plutôt qu’une composition partielle ou incohérente.
- La production longue est sélectionnée uniquement si son barème natif et la somme de sa grille totalisent 35 points.
- Un contrôle final vérifie les 40 questions, l’absence de doublons et la présence des deux compétences documentaires obligatoires.
- Les quotas et contenus pédagogiques restent inchangés. Aucun sujet officiel, fichier audio ou contenu Supabase n’a été modifié.
- Tests automatisés : 1 000/1 000 générations françaises conformes sans historique et 500/500 avec historique ; 1 000/1 000 générations Sciences conformes sans historique et 500/500 avec deux examens précédents.

## V17.175.0 — fiabilisation de la correction IA des réponses courtes

- Les réponses écrites très courtes mais non vides ne sont plus rejetées automatiquement par la fonction `correct-writing` en mode barème : l’IA évalue les seuls éléments démontrés et explique les critères non satisfaits.
- Les critères appartenant à un même `exclusiveGroup` sont transmis au modèle et traités comme des niveaux alternatifs, sans additionner leurs maxima ni leurs points attribués.
- Le contrôle serveur du total du barème et le calcul du score IA appliquent la même règle que le calcul côté application.
- Les réponses totalement vides restent refusées ; les contrôles d’authentification, de consentement, de quota et de validité du barème sont conservés.
- Aucun contenu d’exercice ni résultat d’élève n’est modifié.

## V17.174.0 — fiabilisation de la génération des examens de Sciences

- Remplacement de la recherche aléatoire par recuit simulé du barème Sciences par une programmation dynamique exacte.
- Le générateur conserve les quotas par chapitre et par bloc, les deux dossiers documentaires obligatoires, 30 questions et exactement 90 points.
- La sélection minimise les réutilisations des questions des deux examens précédents : priorité aux questions inédites, puis aux questions plus anciennes, puis aux questions du dernier examen.
- Validation automatisée de 1 000 générations successives avec historique glissant : 1 000/1 000 examens conformes, sans doublon d'identifiant, avec tous les quotas et exactement 90 points.
- Aucun contenu officiel, aucune donnée Supabase et aucun fichier audio n'ont été modifiés.

## V17.173.0 — enrichissement ciblé Sciences et Français

- Sciences : ajout de deux missions documentaires originales de niveau 3, l'une sur la richesse spécifique et l'échantillonnage de la biodiversité, l'autre sur le ruissellement, l'érosion et les matières en suspension. Les données, calculs, réponses attendues et barèmes ont été vérifiés.
- Sciences : granularisation interne des 21 questions du chapitre « Histoire de la vie et des sciences » en sous-compétences (fossiles et traces, chronologie, évolution, esprit critique et investigation), sans présenter ces associations comme une certification officielle.
- Français : ajout de deux tâches de lecture de niveau 3 : croisement de documents et fiabilité d'une enquête ; inférence littéraire justifiée par des indices.
- Les quatre ajouts sont identifiés comme créations originales CE1D 2027 et ne remplacent aucun document officiel.
- Les quatre barèmes totalisent exactement les points annoncés : 6, 6, 6 et 5 points.
- Synchronisation de VERSION.txt, README.md, CHANGELOG.md, pied de page, manifeste et cache du service worker.

## V17.172.0 — fiabilisation du générateur de maths et restauration du visuel officiel

- Les 100 questions de mathématiques auparavant dépourvues de `taxonomy.socleDomain` reçoivent désormais un domaine Socles explicite, sans inventer de référence de compétence individuelle. Les cinq questions de suites sont rattachées à Nombres et la question sur l’invariance du périmètre à Grandeurs.
- Le visuel original de la question 13 du CE1D 2025 (cylindre) est restauré pour les deux sous-questions, à partir de la page officielle du livret 2.
- Le modèle de doublon tient maintenant compte de la compétence et du type d’exercice en plus de l’énoncé normalisé, afin d’éviter de fusionner des questions distinctes partageant un libellé générique.
- Le solveur compare 10 combinaisons respectant exactement le nombre de questions et le barème total, puis affine la meilleure par échanges contrôlés de 1 à 3 questions en conservant 41 questions et 130 points.
- L’historique est pris en compte de façon graduelle : le générateur tente d’abord une composition sans question récente, puis ne rouvre la banque complète que si le total de 130 points est mathématiquement inaccessible. Les questions récentes sont alors fortement pénalisées, et le livret 1 recherche la combinaison qui en réutilise le moins possible.
- Validation automatisée : 30 générations sur 30 respectent 41 questions, 130 points, cinq questions sans calculatrice, l’absence de doublons d’identifiants et de modèles ; les écarts aux cibles 2026 restent au plus à 2 points par domaine et 3 points par profil de tâche.
- Test de diversité sur trois examens successifs : 5 puis 28 questions réutilisées par rapport aux deux examens précédents. Ces nombres atteignent le minimum calculé sous les contraintes structurelles du format (41 questions, 130 points, cinq questions au livret 1, 15 à 19 points au livret 1 et modèles uniques), sans imposer les cibles de répartition.
- Le cache du service worker, le manifeste, les pieds de page et `VERSION.txt` sont synchronisés en 17.172.0.

## V17.171.0 — classification des profils de tâches en mathématiques

- Ajout d’une classification explicite des six questions de maths dont le profil CE1D était absent, à partir de leurs barèmes détaillés.
- Le repli de `mathTaskProfile()` ne classe plus automatiquement un profil absent ou incohérent en « ressources » : il renvoie un profil nul, qui reste identifiable comme non classé dans les audits.
- Les répartitions des profils de tâches peuvent ainsi être mesurées sans gonfler artificiellement la catégorie « ressources ».

## V17.170.0 — optimisation de la composition des examens de maths

- Le premier livret maximise le barème dans la limite de 15 %, avec cinq questions et sans doublon de modèle.
- La composition des 36 questions restantes compare 30 solutions exactes et retient celle qui minimise les écarts aux répartitions officielles par domaine et profil de tâche.
- Une solution alternative peut réutiliser les questions du premier livret si les exclusions récentes abaissent son barème sous 15 points.
- Format maintenu : 41 questions et 130 points.

## V17.170.0 — Diversité et reprise du premier livret

- Le livret 1 peut être complété depuis la banque entière si les exclusions récentes ne laissent pas cinq questions admissibles.
- Le remplissage de secours privilégie les questions non exclues et ne réutilise des questions récentes qu’en dernier recours pour préserver le format officiel.
- La sélection exacte des 36 questions restantes élimine les modèles de questions déjà utilisés dans le livret 1 et les doublons de modèle au sein des livrets 2 et 3.

## V17.168.0 — Isolation du livret 1 et reprise de génération\n\n- Les questions admissibles au livret 1 sont exclues des livrets 2 et 3, même lorsqu'elles n'ont pas été retenues parmi les cinq questions du premier livret.\n- Si l'historique récent empêche de trouver une combinaison exacte de 36 questions et du solde de points, le générateur retente sur la banque complète, en conservant l'exclusion des questions réservées au livret 1.\n- Le format reste strict : 5 questions au livret 1, 36 questions ensuite, 41 questions et 130 points au total.\n\n## V17.167.0 — Correction de domaines officiels en mathématiques

- Correction des domaines Socles pour les questions officielles de traitement de données identifiées sans ambiguïté dans les grilles 2022, 2023 et 2024.
- Les items concernés restent dans leur chapitre pédagogique d'origine ; seul le domaine Socles est corrigé.
- Les références et libellés de compétences non explicitement établis au niveau de chaque sous-question ne sont pas inventés.

## V17.166.0 — Correctif du premier livret de mathématiques\n\n- Intégration des questions officielles 2024 du livret 1 lorsqu'elles relèvent du domaine Nombres et interdisent la calculatrice.\n- Suppression du contournement de sécurité du filtre : le remplissage de secours respecte désormais exactement les mêmes critères d'admissibilité.\n- Les questions des années antérieures au format à trois livrets ne peuvent plus être injectées par le remplissage de secours.\n\n## Version 17.165.0 — 29/12/2026

- Génération des examens blancs de mathématiques : le premier livret ne retient désormais que les questions officielles 2025–2026 explicitement rattachées au livret 1, avec calculatrice interdite, plus l’exercice méthodologique interne prévu à cet effet.
- Les questions des anciennes épreuves ou d’autres livrets ne peuvent plus être sélectionnées par simple appartenance au chapitre « Nombres » et interdiction de calculatrice.
- Pondérations des tâches documentées comme référence du format 2026 ; la ventilation 2025 reste distincte.
- Version du pied de page, manifeste et cache hors ligne incrémentés en 17.165.0.

## Version 17.164.0 — 29/12/2026

- Correction de l’atelier « Problèmes expérimentaux en sciences » : les événements de choix ciblent désormais les conteneurs `data-group` réellement présents dans la page, au lieu d’identifiants HTML inexistants.
- Correction des cinq groupes interactifs (hypothèse, lecture des données, conclusion, résultat et limite) qui provoquaient une erreur JavaScript dès l’initialisation.
- Conservation du mapping des images officielles Sciences 2025 déjà corrigé : questions 6 à 12 associées aux pages PDF 10 à 22.
- Conservation de `page-22.png` et des neuf PDF officiels de sciences restaurés dans le correctif V17.134.0.
- Version du pied de page, manifeste et cache hors ligne incrémentés en 17.164.0.

## Version 17.163.0 — 29/12/2026

- Simplification de la synchronisation des brouillons : une seule version conservée par exercice/examen, sélectionnée selon `updatedAt` ou `savedAt`.
- Suppression de l'archivage cumulatif `resolvedConflictArchive` et des anciennes `conflictVersions` lors des fusions ; les archives historiques ne sont plus recopiées.
- Les schémas dessinés restent utilisables pendant la session, sans sauvegarde persistante : l'élève peut recommencer son dessin après rechargement ou changement d'appareil.
- Les réponses et états des quiz/examens restent sauvegardés ; les conflits simultanés sont arbitrés simplement par la date de mise à jour, sans historique de versions.
- Pieds de page application et impression, manifest et cache incrémentés en 17.163.0.

## Version 17.162.0 — 29/12/2026

- Désactivation de la sauvegarde persistante des schémas : les dessins restent utilisables pendant la session, mais sont conservés uniquement en mémoire.
- Suppression des anciens `questionDrawings` du stockage local lors de la lecture de la progression.
- Les fusions de progression n’importent plus les anciens schémas depuis le cloud ; les autres données (réponses, tentatives, statistiques et brouillons) sont conservées.
- Pieds de page application et impression incrémentés en 17.162.0.

## V17.161.0 — Correction du quota localStorage des profils
- Stockage des métadonnées de profils sans recopier la progression et les statistiques déjà stockées séparément.
- Évite les avatars data URI volumineux dans la clé de profils ; repli sans avatar local si le quota est atteint.
- Hydratation du profil actif depuis les anciennes clés de progression/statistiques pour préserver les données locales existantes.

## 17.159.0 — 29/12/2026

- Ajout des styles continu, tirets et pointillés pour les tracés, lignes et formes ; modification d’un élément sélectionné intégrée à Annuler/Rétablir.
- Correction du rendu des anciens tracés au format tableau.
- Mise à jour des pieds de page, métadonnées et cache du service worker.

## 17.158.0 — 29/12/2026

- Ajout du réglage d’épaisseur des traits (2, 4, 6 ou 8 unités), applicable aux tracés, lignes, flèches, formes et symboles. La modification d’un élément sélectionné est intégrée à Annuler/Rétablir.
- Conservation rétrocompatible de l’épaisseur normale pour les anciens dessins.
- Mise à jour des pieds de page, métadonnées et cache du service worker.

## 17.157.0 — 29/12/2026

- La palette de couleurs permet désormais de recolorer l’élément sélectionné, sans devoir le redessiner.
- La modification est intégrée à Annuler/Rétablir, sauvegardée et transmise dans le contexte de correction IA.
- Compatibilité avec les anciens tracés libres enregistrés sous forme de tableaux de points.
- Pieds de page application et impression incrémentés en 17.157.0.

## 17.156.0 — 29/12/2026

- Ajout d’une palette vert, bleu, rouge, orange et violet dans l’éditeur de schémas. Les couleurs sont conservées lors de l’édition, de l’export et de la transmission du contexte de dessin à la correction IA.
- Mise à jour des pieds de page, métadonnées et cache du service worker.

## 17.155.0 — 29/12/2026

- Ajout du bouton « Afficher la grille » dans les éditeurs de schémas. Masquer la grille ne désactive pas l’aimantation, qui reste indépendante.
- Mise à jour des pieds de page, métadonnées et cache du service worker.

## 17.154.0 — 29/12/2026

- Ajout du bouton « Exporter PNG » dans l’éditeur de schémas. Conversion locale du SVG en PNG haute résolution (1600 × 800), sur fond blanc.
- Mise à jour des pieds de page, métadonnées et cache du service worker.

## 17.153.0 — 29/12/2026

- Ajout du bouton « Exporter SVG » dans l’éditeur de schémas. Export vectoriel du dessin complet, sans grille ni sélection, avec nom de fichier dérivé de l’identifiant de question.
- Mise à jour des pieds de page, métadonnées et cache du service worker.

## 17.152.0 — 29/12/2026

- Raccourcis clavier Annuler/Rétablir : Ctrl/Cmd+Z, Ctrl/Cmd+Y et Ctrl/Cmd+Maj+Z.
- Utilisation possible depuis le champ de libellé sans perturber la saisie de texte.
- Mise à jour des pieds de page, métadonnées et cache du service worker.

## 17.151.0 — 29/12/2026

- Correctif de l’historique Annuler/Rétablir : le collage clavier Ctrl/Cmd+V enregistre maintenant l’état précédent et peut être annulé/rétabli.
- Les raccourcis de dessin sont utilisables depuis le champ de libellé pour copier/coller, sans détourner les autres touches de saisie.
- Mise à jour des pieds de page, métadonnées et cache du service worker.

## 17.150.0 — 29/12/2026

- Ajout d’un historique Annuler/Rétablir par schéma (30 étapes maximum, mémoire de session) couvrant les créations, déplacements, suppressions, duplications, collage et changements de calque.
- Mise à jour des pieds de page, métadonnées et cache service worker.

## 17.149.0 — 29/12/2026

- Ajout de la copie/collage d’un élément de schéma sélectionné, via commandes de l’éditeur et raccourcis Ctrl/Cmd+C/V. Presse-papiers limité à la session.
- Mise à jour du numéro affiché dans les pieds de page, des métadonnées et du cache service worker.

## 17.148.0 — 29/12/2026

- Ajout des raccourcis clavier accessibles pour déplacer, supprimer et désélectionner un élément dans l’éditeur de schémas scientifiques.
- Incrément de la version dans les pieds de page principaux et imprimables, VERSION.txt, README, manifest et cache du service worker.

## 17.147.0 — 29/12/2026

- Éditeur de schémas : ajout d’une aimantation facultative sur une grille de 15 unités pour faciliter l’alignement des circuits, vecteurs et organigrammes.
- Option désactivée par défaut ; activation indépendante par zone de dessin.
- Mise à jour cohérente de VERSION.txt, README, manifest, cache du service worker et des pieds de page (application et impression).

## V17.146.0
- Ajout de poignées de redimensionnement et de rotation dans l’éditeur de schémas scientifiques.
- Les transformations restent locales au dessin et sont sauvegardées avec les éléments.

## V17.145.0 — Gestion avancée des éléments de schéma
- Ajout de la duplication de l’élément sélectionné, avec léger décalage pour le distinguer.
- Ajout des commandes Premier plan et Arrière-plan pour modifier l’ordre de superposition.
- La sélection est conservée après duplication ou changement de plan ; sauvegarde et synchronisation réutilisent le mécanisme existant.

## [17.144.0] - 2026-12-29
### Ajouté
- Outil de sélection et déplacement d’éléments individuels dans l’éditeur de schémas scientifiques.
- Suppression ciblée de l’élément sélectionné.
- Prise en charge du déplacement des annotations, tracés libres, formes, symboles et points.
### Préservation
- La sélection est uniquement visuelle et n’entre pas dans les données synchronisées ni dans le contexte envoyé à la correction IA.
- Les formats de dessin existants, y compris les anciens tracés, restent pris en charge.

## [17.143.0] - 2026-12-29
### Ajouté
- Ajout de libellés textuels positionnables dans les schémas scientifiques.
- Les libellés sont limités à 40 caractères, filtrés et échappés à l’affichage ; ils sont inclus dans le contexte JSON transmis au correcteur IA.

## [17.142.0] - 2026-12-29
### Ajouté
- Ajout de l’outil « Point » pour marquer précisément l’origine, l’extrémité ou le point d’application d’un vecteur.
- Les marqueurs ponctuels sont enregistrés, restaurés, fusionnés et transmis au correcteur IA avec les autres éléments du schéma.

## [17.141.0] - 2026-12-29
### Corrigé
- La correction IA par grille accepte désormais un schéma scientifique valide même si le champ texte est vide.
- Le bouton de vérification des exercices écrits se déverrouille après un dessin.
- Le parcours d’examen n’exige plus de texte si un schéma est fourni.

## V17.140.0 — Transmission des schémas au correcteur IA
- Ajout d’une sérialisation JSON limitée et filtrée des dessins pour les trois exercices Sciences équipés de l’éditeur.
- Intégration dans les demandes de correction des exercices et examens.
- Extension de l’Edge Function `correct-writing` : validation stricte de l’identifiant, des types d’éléments, des coordonnées et des limites de taille ; contexte explicite pour l’IA afin qu’elle n’invente pas les éléments illisibles.
- Les schémas restent facultatifs et les réponses textuelles conservent leur fonctionnement.
- Version, manifest, cache du service worker et documentation mis à jour.

## V17.139.0 — Outils spécialisés et protection des dessins divergents

- Ajout des outils de tracé : crayon, ligne, flèche, rectangle et losange.
- Ajout des symboles électriques pile, lampe et interrupteur, positionnables sur la grille.
- Conservation rétrocompatible des dessins de la version précédente (ancien champ `strokes`).
- La fusion des profils conserve les versions divergentes d’un même dessin au lieu d’en supprimer silencieusement une.
- Signalement d’un conflit et action permettant de restaurer la version antérieure.
- Mise à jour du numéro de version, du manifest et du cache du service worker.

Limites : les symboles sont des représentations schématiques simplifiées ; l’éditeur ne vérifie pas la conformité électrique ou scientifique du schéma. Les tests navigateur multi-appareils et cloud réel restent à effectuer.

## V17.138.0 — Premier éditeur de schémas scientifiques

- Ajout d’une zone de dessin vectorielle (traits libres) pour les trois exercices de Sciences introduits en V17.135.0 : circuit électrique, vecteurs de forces et organigramme de tri.
- Dessin tactile et souris, grille, annulation du dernier trait et effacement complet.
- Sauvegarde par identifiant stable de question dans `questionDrawings`, intégrée à la fusion des données locales et cloud selon `updatedAt`.
- Dessins inclus dans les tentatives d’exercices et dans les détails des questions d’examen.
- Les réponses textuelles et les anciens formats de tentatives restent inchangés.

Limites connues : l’éditeur est un outil de tracé libre, pas encore un éditeur de symboles normalisés ni un outil de construction assistée. Les dessins sont conservés dans le profil et synchronisés par le mécanisme de progression existant ; le comportement doit encore être validé sur deux appareils réels.

## V17.137.0 — Fusion des réponses en cours dans les exercices

- Le résolveur de conflits affiche aussi la réponse non validée de la question active lorsqu’elle n’existe pas encore dans `quizResponses`.
- Lors d’une fusion question par question, la réponse en cours et son identifiant de question sont repris depuis la version sélectionnée pour cette question ; à défaut, la version la plus récente est conservée.
- Les réponses déjà validées, leur notation et le format des brouillons restent inchangés.

## V17.136.0 — Sauvegarde des réponses en cours dans les exercices

- Sauvegarde du texte au fil de la saisie dans le brouillon d’exercice.
- Restauration conditionnée à l’identifiant de la question active.
- Conservation du format historique des réponses validées ; aucune migration de données nécessaire.
- Version, manifest et cache du service worker harmonisés.

## V17.135.0 — Renforcement pédagogique Sciences
- Ajout d’une tâche de schématisation d’un circuit électrique fonctionnel avec symboles conventionnels (5 points).
- Ajout d’une tâche sur deux forces réciproques, leurs vecteurs et l’échelle (6 points).
- Ajout d’une tâche de construction d’une clé de détermination à partir de caractères observables (6 points).
- Les trois tâches sont des exercices originaux `practice` ; elles ne sont pas intégrées aux examens officiels.
- Barèmes analytiques vérifiés : 5/5, 6/6 et 6/6 points.

# CHANGELOG

## V17.134.0 — Références officielles Sciences et atelier expérimental
- Restauration des 9 PDF officiels de Sciences 2022 à 2026 référencés mais absents du dossier `references/official/`.
- Conservation de la page officielle 22 de Sciences 2025, déjà référencée dans le support de la question 12 et préchargée hors ligne.
- Correction de l’atelier expérimental : le protocole attendu ne sélectionne plus l’option erronée qui consiste à modifier plusieurs facteurs à la fois.
- Ajout de gardes sur les sélecteurs DOM pour éviter les erreurs lorsque des éléments d’interface sont absents.


## V17.133.0 — Limitation IA facultative et désactivée par défaut
- Ajout dans les paramètres du compte parent d’une option pour activer/désactiver une limite quotidienne de corrections IA (1 à 100).
- Limitation désactivée par défaut : aucune consommation de quota ni blocage tant que le parent ne l’active pas.
- Paramètre enregistré par compte parent dans Supabase ; le contrôle est effectué côté Edge Function.
- Le secret `SUPABASE_SERVICE_ROLE_KEY` n’est requis que si un parent active la limitation ; le mode illimité par défaut continue à fonctionner sans ce secret.
- Conservation du mécanisme atomique de quota serveur lorsqu’il est activé.
- Correction des pages officielles Sciences 2025 pour les questions 6 à 12, après vérification directe du questionnaire PDF fourni : Q6 p.10–11, Q7 p.12–13, Q8 p.14–15, Q9 p.16–17, Q10 p.18–19, Q11 p.20–21 et Q12 p.22.


- Les examens et exercices affichent désormais une estimation provisoire issue de la grille d’auto-évaluation lorsqu’une correction IA n’est pas disponible. Le nombre de questions et le total de points utilisés sont explicitement affichés.
- Les résultats provisoires ne sont pas intégrés aux moyennes ni aux validations d’acquis.
- Ajout d’un quota quotidien atomique par compte parent dans Supabase (20 appels/jour UTC par défaut, configurable jusqu’à 100). Le service refuse l’appel avant OpenAI si le quota est atteint ou si le compteur ne peut pas être vérifié.
- Ajout de la migration SQL et mise à jour de l’Edge Function.
- Déploiement Supabase nécessaire : exécuter la migration et redéployer `correct-writing` avec le secret `SUPABASE_SERVICE_ROLE_KEY`.

## V17.131.0 – Fusion question par question des brouillons divergents
- Ajout d’un écran de comparaison par question lorsque les deux brouillons ont exactement la même structure.
- Fusion des réponses, grilles et évaluations associées pour les examens ; fusion des réponses d’exercice par position de question lorsque la file est identique.
- Conservation des versions sources dans l’archive du brouillon ; maintien du choix de version complète si les structures diffèrent.

## V17.130.0 — 28/12/2026

- Ajout d’une interface de résolution des brouillons divergents pour les exercices et les examens blancs.
- À la reprise, l’élève voit les différentes versions avec leur date et le nombre de réponses enregistrées, puis choisit explicitement celle à reprendre.
- Les autres variantes sont conservées dans `resolvedConflictArchive` au lieu d’être supprimées.
- La résolution est enregistrée localement et relance la synchronisation ; aucune migration Supabase n’est requise.
- Limite : la résolution choisit une version complète, elle ne fusionne pas automatiquement les réponses question par question. L’archive de secours reste locale à l’appareil qui effectue le choix.

## V17.129.0 — 28/12/2026

- Synchronisation des brouillons : les copies divergentes d’un même brouillon ne sont plus éliminées silencieusement lors de la fusion locale/cloud.
- La copie la plus récente reste celle proposée par le parcours existant, mais les autres versions sont conservées dans `conflictVersions` et signalées par `hasConflict`.
- La conservation couvre les brouillons d’exercices et d’examens, y compris les suppressions concurrentes (tombstones).
- Limite : cette version préserve les variantes ; elle ne fournit pas encore l’interface permettant de comparer et résoudre les conflits. Les anciens brouillons sans base commune ne sont pas fusionnés question par question.

## V17.128.0 — Contrôle de concurrence des restaurations cloud

- Ajout d’une écriture conditionnelle commune (lecture, comparaison de `updated_at`, écriture CAS et nouvelle lecture en cas de conflit) pour la récupération des caches locaux côté élève et parent.
- La récupération d’un cache hors ligne fusionne à nouveau avec la dernière version cloud après chaque conflit, au lieu d’écraser une modification concurrente.
- La restauration volontaire d’une sauvegarde utilise désormais une écriture conditionnelle sans fusion : si la progression cloud change pendant l’opération, la restauration est interrompue et les données cloud restent intactes.
- La sauvegarde normale `persistActiveStudent()` conserve son contrôle CAS existant.
- Aucun changement de schéma Supabase ni migration SQL requis.
- Limite connue : les brouillons restent fusionnés en bloc selon leur horodatage ; la fusion question par question et l’écran de résolution des conflits multi-appareils ne sont pas encore implémentés.

## V17.127.0 — Reprise automatique de la synchronisation après coupure réseau

- Une sauvegarde qui échoue hors ligne reste signalée comme étant en attente au lieu d’être considérée comme terminée.
- Au retour de la connexion, la synchronisation est automatiquement relancée ; elle est également retentée lorsque l’application redevient visible.
- Les modifications locales plus récentes ne sont pas déclarées synchronisées par une ancienne requête en cours : un compteur de révision protège l’état d’attente.
- Les brouillons restent conservés localement en cas d’échec cloud ; la synchronisation utilise la fusion et le contrôle de concurrence déjà présents en V17.126.0.
- Aucun changement de schéma Supabase ni aucune migration SQL ne sont requis.

## V17.126.0 — Synchronisation des brouillons entre appareils

- Les brouillons d’entraînement déclenchent désormais une synchronisation après chaque sauvegarde locale.
- Les brouillons d’examen blanc, y compris les réponses et corrections IA, sont également copiés dans les données de progression synchronisées avec Supabase.
- À la reprise, l’application compare les dates de sauvegarde locale et synchronisée et charge la version la plus récente.
- La fusion des données conserve séparément les brouillons par clé et privilégie la sauvegarde la plus récente, sans remplacer les brouillons d’autres chapitres ou profils.
- La suppression d’un brouillon est représentée par un marqueur horodaté afin qu’une ancienne copie d’un autre appareil ne le réapparaisse pas lors d’une synchronisation ultérieure.
- Les brouillons restent conservés localement ; la synchronisation cloud nécessite une session connectée et une configuration Supabase fonctionnelle.

## V17.125.0 — Persistance des échecs de correction IA

- Lorsqu’une demande de correction IA n’aboutit pas dans un exercice, la réponse conserve un état explicite « correction non obtenue », sans score comptabilisé.
- Le même état est sauvegardé dans le brouillon d’examen blanc ; une réponse sans note IA reste exclue du résultat.
- Une nouvelle demande de correction peut remplacer cet état par une correction IA valide.
- Aucun score d’auto-évaluation n’est utilisé comme solution de repli ; les données historiques ne sont pas réécrites.

## V17.124.0 — Exclusion des résultats en attente dans les tableaux de bord

- Les examens blancs sans aucun point corrigé par l’IA restent dans l’historique comme résultats en attente, mais ne sont plus considérés comme des résultats d’examen exploitables dans les moyennes et tendances.
- Les vues de chapitre, meilleurs scores, historiques récents et critères de maîtrise utilisent uniquement les tentatives d’exercice disposant d’un pourcentage calculable.
- Les tableaux de compétences Sciences des examens blancs ignorent les questions dont les points sont en attente de correction.
- L’historique parent affiche « En attente » plutôt qu’un pourcentage artificiel pour les tentatives sans résultat.
- Les données historiques ne sont pas réécrites.

## V17.123.0 — Notation indépendante de l’auto-évaluation et retours pédagogiques

- L’auto-évaluation personnelle n’est plus comptabilisée dans les exercices ni les examens blancs.
- Les rédactions ne sont intégrées au score que lorsqu’une correction IA valide est disponible ; sinon elles restent en attente et sont exclues du dénominateur.
- Les bilans par matière et compétence excluent les réponses écrites non corrigées.
- La reprise d’un brouillon d’exercice recalcule le score depuis les réponses admissibles au lieu de restaurer le compteur historique.
- Une correction IA obtenue dans un exercice est conservée avec ses commentaires pédagogiques : points forts, améliorations, conseils et corrections ciblées.
- Les corrigés d’examen signalent explicitement les rédactions en attente ; les auto-évaluations restent consultables mais informatives uniquement.
- Les questions objectives conservent leur correction automatique.
- Les anciennes tentatives ne sont pas réécrites ; les historiques ambigus restent à traiter séparément.

## V17.122.0 — Supports partagés et repères interactifs

- Affichage automatique du texte source « La maison des heures perdues » dans les six questions secondaires concernées, en entraînement et en examen blanc.
- Résolution du support partagé à partir de la question source de la banque : le récit n’est pas dupliqué dans les données.
- Ajout de libellés visibles pour les axes horizontal (abscisses) et vertical (ordonnées) dans les repères interactifs de construction.
- Aucun document officiel ni contenu pédagogique d’origine n’a été remplacé.

## V17.121.0 — Priorité de la correction IA dans la notation

- Séparation des scores IA et des auto-évaluations dans les examens blancs.
- Lorsqu'une correction IA est disponible, validée et comprise dans le barème, son score est utilisé pour les points, les pourcentages, les bilans par matière et par compétence.
- L'auto-évaluation reste enregistrée séparément et n'écrase plus le score IA.
- En cas d'indisponibilité de l'IA, l'auto-évaluation validée est utilisée comme solution de secours, avec une indication explicite dans le bilan.
- Dans les exercices, une correction IA valide remplace le score provisoire dans le résultat et recalcule le score de la séance.
- Migration rétrocompatible des brouillons d'examen antérieurs.
- Mise à jour des libellés pour distinguer correction IA et auto-évaluation.
- Audit transversal initial : les parcours d'examens et d'exercices ont été repérés ; les cas limites de notation et les grilles manquantes restent à valider avec les tests automatisés et les passations.

## V17.120.0 — Audit de couverture des compétences en sciences

- Analyse de la couverture par chapitre, compétence et type d’exercice sur la banque éligible.
- Mise en évidence des limites du générateur : quotas par chapitre mais absence de contraintes fines par compétence et type après rééquilibrage à 90 points.
- Identification des incohérences taxonomiques à vérifier dans les chapitres Corps et Matière, ainsi que de trois questions sans sourcePeriod dans Corps.
- Aucun contenu de question ni règle de sélection modifié : les pondérations devront être rapprochées des épreuves officielles avant toute correction.
- Rapports : `Audit/AUDIT_COUVERTURE_COMPETENCES_SCIENCES_V17.120.0.md`, `Audit/COUVERTURE_COMPETENCES_SCIENCES_V17.120.0.csv` et `Audit/DETAIL_COMPETENCES_SCIENCES_V17.120.0.csv`.

## V17.119.0 — Calibration de l’examen blanc de sciences

- La simulation pédagogique longue de sciences conserve 30 questions, les quotas par chapitre et les deux dossiers documentaires multi-sources.
- La sélection est recalibrée pour totaliser exactement 90 points, valeur centrale de la plage de référence récente (88 à 92 points).
- Les remplacements restent dans le même chapitre et le même bloc ; les dossiers obligatoires ne peuvent pas être remplacés.
- Le lancement est bloqué si 30 questions et 90 points ne peuvent pas être réunis.
- Le format reste explicitement présenté comme une simulation originale Cap CE1D, et non comme la reproduction d’une épreuve officielle.
- Aucun énoncé, corrigé, barème de question ou média n’est modifié.
- Synchronisation de VERSION, README, CHANGELOG, pied de page, manifeste et cache service worker.

## V17.118.0 — Calibration stricte de l’examen blanc de mathématiques

- Le format long sélectionne 41 questions totalisant exactement 130 points.
- Le premier livret comporte cinq questions du domaine Nombres, sans calculatrice, pour un maximum de 19,5 points (15 % de 130).
- Sélection des 36 autres questions par programmation dynamique avec pondération des domaines, profils de tâches et priorité des sources officielles récentes.
- Si les contraintes ne peuvent pas être satisfaites, l’examen n’est pas lancé : aucun examen incomplet n’est présenté comme conforme.
- Synchronisation de VERSION, README, CHANGELOG, pied de page, manifeste et cache service worker.
- Les contenus des questions, réponses, barèmes et médias ne sont pas modifiés.

## V17.117.0 — Supports documentaires, information IA et remédiation

- Affichage du champ `supportHtml` des questions dans les parcours d’entraînement et les autres rendus de questions : les documents annoncés dans `sci-mission-sol-roches-001` sont désormais visibles.
- Après une réponse incorrecte, ajout d’un accès direct à la leçon associée, en conservant la session et la question à reprendre.
- Remédiation renforcée pour la mission sur le sol et les roches : couches du sol, choix d’un critère observable, gel, fragmentation et érosion sont expliqués étape par étape.
- Avertissement de transmission à OpenAI affiché lors de la première demande IA uniquement après acceptation ; le choix est mémorisé localement sur l’appareil. Les contrôles d’authentification parent et les limites de confidentialité restent inchangés.
- Intégration des pages corrigées 5 et 22 du questionnaire officiel de sciences 2025 ; ajout au préchargement hors ligne.
- Synchronisation de `VERSION.txt`, `README.md`, `CHANGELOG.md`, du pied de page, du manifeste et du cache du service worker.
- Aucun barème ni corrigé officiel n’a été modifié.

## V17.116.0 — Barèmes alternatifs des équations 2023–2024

- Structuration des six barèmes officiels CE1D 2023 Q15a, Q15b et Q15c et CE1D 2024, livret 3, Q26a, Q26b et Q26c.
- Les niveaux complets (3 pts), partiels (2 pts) et incomplets (1 pt) sont regroupés sous `exclusiveGroup: "niveau"` : un seul niveau peut être sélectionné.
- Pour 2024, distinction du cas « réponse non irréductible » (2 pts), conformément au guide.
- Sources : guides officiels de correction CE1D Mathématiques 2023, pages imprimées 17–18, et 2024, pages imprimées 19–20.
- Aucun énoncé, réponse attendue, total de points, audio ou média modifié.
- Rapport : `Audit/BAREMES_EQUATIONS_2023_2024_V17.116.0.md`.

## V17.115.0 — Barèmes historiques 2022 à niveaux alternatifs

- Conversion des 11 derniers barèmes textuels officiels de 2022 : Q5, Q8, Q9a–c, Q10, Q13, Q14 et Q22–24.
- Les alternatives de notation sont modélisées comme un groupe exclusif : un seul niveau peut être retenu et les points ne sont jamais additionnés entre niveaux.
- Q9a–c distinguent les paliers 3, 2 et 1 point, y compris les deux situations alternatives à 1 point.
- Q10 distingue l’estimation dans l’intervalle attendu, le comptage sans unité correcte et les intervalles d’aire adjacents.
- Critères transcrits du guide officiel CE1D Mathématiques 2022, pages imprimées 20 à 25.
- Rapport : `Audit/BAREMES_ALTERNATIFS_2022_V17.115.0.md`.

## V17.114.0 — Barèmes à niveaux alternatifs

- Prise en charge des niveaux exclusifs pour les barèmes CE1D 2023 Mathématiques, livret 1 Q19 et livret 2 Q35.
- Interface en boutons radio : un seul niveau sélectionnable par groupe.
- Calcul des points et validation du retour IA adaptés : les niveaux alternatifs ne sont jamais additionnés.
- Les grilles cumulatives existantes conservent leur fonctionnement.
- Rapport : `Audit/GESTION_BAREMES_ALTERNATIFS_V17.114.0.md`.

## V17.113.0 — Barèmes officiels de mathématiques structurés

- Conversion de 11 barèmes CE1D 2022 (Q1, Q2, Q3, Q11, Q12, Q15, Q16, Q18, Q19, Q20 et Q21) en critères structurés et cumulables.
- Transcription fondée sur le guide officiel de correction 2022, pages 20 à 25.
- Les barèmes à niveaux alternatifs restent non convertis tant que l'application ne sait pas représenter explicitement des choix exclusifs.
- Aucun énoncé, corrigé, total de points, média ou audio modifié.
- Rapport : `Audit/REPRISE_BAREMES_MATHS_V17.113.0.md`.

## V17.112.0 — Audit des raisonnements en plusieurs étapes

- Audit statique des 109 questions de mathématiques disposant d'un barème.
- Mise en évidence de 22 grilles historiques textuelles et de 2 grilles à paliers alternatifs incompatibles avec le validateur strict.
- Clarification du fonctionnement réel : réponse finale déterministe, auto-évaluation par critères et commentaire IA encadré ; pas de validation automatique générale de chaque étape.
- Aucun énoncé, corrigé, barème, média ou comportement de notation n'a été modifié.
- Rapport : `Audit/AUDIT_ETAPES_MATHEMATIQUES_V17.112.0.md`.

## V17.111.0 — Équivalences algébriques

- Reconnaissance d'expressions polynomiales équivalentes malgré la distributivité, les parenthèses et l'ordre des termes.
- Réduction des termes semblables et prise en charge de puissances entières limitées (0 à 6).
- Prise en charge de la multiplication implicite (ex. `2x`) et de la division par une constante non nulle.
- Correction du retrait abusif de la parenthèse fermante dans le comparateur d'expressions.
- Garde-fous : grammaire limitée, pas de fonctions, pas de variable au dénominateur, degré maximal 8 et nombre de termes limité.
- Aucun énoncé, corrigé, barème, média ou fichier audio modifié.

## V17.110.0 — Calculs équivalents dans les réponses rédigées

- Ajout d'une comparaison arithmétique stricte pour les réponses mathématiques de référence contenant une égalité numérique.
- Prise en charge des parenthèses, des signes +, −, ×, ÷, des fractions écrites comme divisions et de la virgule décimale.
- Exige une égalité valide des deux côtés lorsque le corrigé demande un calcul ; le résultat seul n'est pas accepté comme équivalent.
- Évaluateur limité aux expressions numériques simples ; aucune exécution de code ou fonction.
- Aucun contenu de question, barème, média ou fichier audio modifié.

## V17.109.0 — Fiabilisation des réponses rédigées en mathématiques

- Suppression du mécanisme qui pouvait attribuer automatiquement tous les points à une réponse explicative sur la seule base d'un recouvrement lexical de 68 % avec le corrigé.
- Conservation des réponses de référence, variantes acceptées et équivalences algébriques déjà gérées.
- Les questions `written` avec barème conservent leur évaluation par critères ; le commentaire IA reste facultatif et indicatif.
- Aucun énoncé, corrigé, barème, média ou fichier audio modifié.

## V17.108.0 — Correction du correcteur Maths et affichage des audios NL

- Question officielle CE1D 2025 Mathématiques, livret 2, Q9 : ajout de la réponse de référence complète ; validation des 10 valeurs attendues (effectifs/fréquences) et du mode « Informaticien », indépendamment des retours à la ligne et de la présentation.
- Correction de l’affichage « Réponse attendue : undefined ».
- Lecteur audio commun : accepte un chemin MP3 direct et fonctionne sans transcription embarquée.
- Néerlandais : affichage du lecteur dès qu’une question possède un `audioFile` ou un `audioText`. Les 221 références audio du corpus NL sont conservées ; les fichiers MP3 ne sont pas modifiés.
- Les transcriptions ne sont proposées après deux écoutes que lorsqu’elles sont réellement disponibles.
- Tests statiques et d’intégrité consignés dans `Audit/CORRECTION_MATHS_AUDIO_NL_V17.108.0.md`.

## V17.99.0 — Consolidation du registre de taxonomie

- Ajout des 22 domaines manquants, du niveau 4 et des trois types d'exercices non déclarés.
- Vérification de la couverture des valeurs utilisées dans les taxonomies des 1 504 questions : aucune valeur manquante.
- Modification limitée au registre global ; questions, corrections, barèmes, audios et médias inchangés.
- Rapport : `Audit/CONSOLIDATION_TAXONOMIE_V17.99.0.md`.

## V17.98.0 — Audit transversal global des quatre matières

- Audit de 1 504 questions : 498 en Mathématiques, 310 en Français, 220 en Sciences et 476 en Néerlandais.
- Contrôle des énoncés, réponses, points, identifiants, niveaux, priorités et barèmes.
- Écarts documentés dans le registre global de taxonomie : domaines manquants, niveau 4 et types oraux non déclarés.
- Aucun contenu pédagogique, audio ou média modifié ; rapport : `Audit/AUDIT_TRANSVERSAL_GLOBAL_QUATRE_MATIERES_V17.98.0.md`.

## V17.97.0 — Audit transversal du Néerlandais

- Audit de 476 questions dans 10 chapitres ; 221 références audio contrôlées et 59 fichiers distincts présents.
- Modèles écrits allongés pour respecter les consignes de 55 mots minimum et de 70 à 90 mots.
- Modèle oral de 1 à 2 minutes développé (141 mots).
- Aucun audio ni barème modifié ; rapport : `Audit/AUDIT_TRANSVERSAL_NEERLANDAIS_V17.97.0.md`.

## V17.96.0 — Audit transversal du Français

- Audit de 310 questions dans 8 chapitres ; contrôle de 125 rubriques et de 81 références audio.
- Correction d'une indication temporelle inventée dans un exemple de rédaction, contraire à la consigne.
- Les autres contrôles structurels n'ont pas révélé d'anomalie.
- Rapport : `Audit/AUDIT_TRANSVERSAL_FRANCAIS_V17.96.0.md`.

## V17.95.0 — Audit transversal des Sciences

- Audit de 220 questions réparties dans 8 chapitres.
- Contrôle de 90 rubriques et de leurs sous-points, ainsi que des références aux supports visuels et officiels.
- Aucune anomalie structurelle détectée dans le périmètre contrôlé ; aucun contenu pédagogique modifié.
- Rapport détaillé : `Audit/AUDIT_TRANSVERSAL_SCIENCES_V17.95.0.md`.

## V17.94.0 — Cycle de vie d’une plante à fleurs

- Support SVG complété pour rendre visibles les étapes A à D.
- Ordre corrigé : germination, croissance, pollinisation, formation du fruit et des graines.
- Clé de correction, indice, remédiation et explication synchronisés.

## V17.87.0 — Cohérence du texte alternatif du graphique de chauffage

- Correction du texte alternatif du graphique de chauffage de l’eau pure : suppression de l’affirmation d’une hausse après le palier à 100 °C, non visible sur la portion représentée.
- Les tracés, valeurs, énoncés, réponses, barèmes et compétences ne changent pas.

## V17.86.0 — Cohérence des mesures d’infiltration

- Correction de la valeur de ruissellement du sol B : 45 mL → 15 mL.
- Motif : 100 mL versés, 80 mL infiltrés et 45 mL ruisselés conduisaient à un bilan impossible de 125 mL.
- La nouvelle valeur permet un bilan compatible (80 + 15 = 95 mL).
- Correction de la réponse modèle ; barème de 6 points et compétences inchangés.

## V17.85.0 — Schéma du circuit électrique

- Ajout de deux schémas SVG dans le support de `sci-mission-circuit-001`.
- Le premier représente une coupure par interrupteur ouvert ; le second, une connexion de retour débranchée.
- Conservation du tableau des matériaux conducteurs et isolants.
- Aucun changement des énoncés, réponses, explications, points, rubriques ou compétences.

## V17.84.0 – Schéma qualitatif sur l’évolution d’une population

- Ajout d’un schéma à `histoire-v1639-q03` pour illustrer le changement de proportion d’insectes foncés au fil des générations.
- Représentation strictement qualitative : aucun effectif, pourcentage ou résultat expérimental n’est ajouté.
- Le visuel précise qu’il s’agit d’une illustration pédagogique et non d’un relevé de données.

## V17.83.0 – Supports visuels complémentaires en sciences

- Ajout d’un schéma explicatif du montage de la sonnette sous cloche, sans affirmer que le son disparaît instantanément.
- Ajout d’un visuel comparatif des deux parcelles, limité aux variables et observations données dans l’énoncé.
- Ajout d’un schéma du trajet de la rosée vers le récipient de collecte, sans inventer de résultats chiffrés.
- Les supports sont des schémas pédagogiques originaux, non des documents officiels.
- Base : V17.82.0. Les corrections audio de l’archive V17.83.0 antérieurement signalée comme corrompue ne sont pas reprises.

## V17.82.0 – Supports visuels pédagogiques manquants en sciences
- Ajout de quatre SVG pédagogiques originaux dans les exercices d’histoire de la vie et des sciences : frise des fossiles (300/180/60 Ma), frise géologique (180/125/70 Ma), frise qualitative Univers–Terre–fossile et arbre évolutif à ancêtre commun.
- Les frises distinguent explicitement l’ordre chronologique de l’échelle temporelle ; aucune date absente de l’énoncé n’est inventée.
- L’arbre évolutif montre deux lignées issues d’un ancêtre commun, sans présenter une espèce actuelle comme ancêtre direct des humains.
- Mise à jour du pied de page, de VERSION.txt et du cache Service Worker.


## V17.81.0 – Consultation des supports et mode hors ligne
- Ajout d’un agrandissement accessible des pages officielles depuis les questions et la bibliothèque (dialogue, fermeture clavier/écran, lien vers l’image originale).
- Adaptation mobile des vignettes et de l’affichage plein écran.
- Ajout d’une préparation hors ligne facultative de l’ensemble des pages de la bibliothèque.
- Pré-cache des 102 fichiers sources distincts réellement associés aux questions officielles (environ 4,2 Mo), en complément des ressources déjà listées.
- Mise à jour du cache Service Worker vers v17.81.0.
## 17.80.0 – Complément des pages originales des épreuves de mathématiques

- Ajout des pages PDF originales pour les 32 questions officielles de mathématiques qui n'avaient pas encore de lien direct dans la banque.
- Les pages sont extraites des questionnaires fournis, avec une relation explicite « Page originale de l’épreuve ».
- Aucune association thématique approximative n'a été transformée en correspondance exacte.
- Audit recalculé à partir de la banque réellement présente dans `index.html` : 202 questions portant une source officielle, et non 204.
- Version, manifeste audio et cache Service Worker synchronisés.

## 17.79.0 – Association question par question des supports officiels de mathématiques
- Association des questions officielles de mathématiques aux pages exactes des questionnaires 2022–2026 lorsque la page visuelle correspondante est disponible.
- Les liens précisent qu’il s’agit de la page originale, et non d’un corrigé ou d’un exercice similaire.
- Ajout d’un audit de correspondance et des cas non associés.

## V17.78.0 — Bibliothèque des visuels officiels de mathématiques et sciences

- Ajout de 254 pages originales des questionnaires de mathématiques et de sciences (2022–2026).
- Extraction directe des pages PDF comportant des éléments visuels substantiels.
- Extension des filtres de la bibliothèque aux quatre matières.
- Conservation des documents originaux et de leurs numéros de page PDF.
- Mise en cache à la demande pour ne pas alourdir le pré-cache initial.

## V17.77.0 — Extension des supports officiels de français
- Ajout de 21 pages originales issues des dossiers documentaires français 2022, 2023, 2024 et 2026.
- Titres de plusieurs pages françaises précisés à partir du contenu des livrets officiels, notamment le dossier océans 2025 et le dossier Japon 2026.
- Conservation des pages originales, sans retouche ni illustration de remplacement.
- Bibliothèque existante conservée ; les nouvelles pages sont filtrables par année et matière.

## V17.76.0 – Association des supports officiels aux exercices

- Reclassification des pages néerlandaises 2023–2024 selon leur compétence réelle.
- Ajout de documents officiels complémentaires sur les questions de lecture, d’audition et de production écrite présentant un rapprochement thématique justifié.
- Les liens précisent qu’il s’agit de prolongements et non des questions originales.
- Filtres de bibliothèque étendus à l’audition et à la production écrite.

## V17.75.0 – Extension des supports officiels néerlandais 2023–2024

- Ajout de 87 pages officielles : documents de lecture 2023/2024 et fiches élèves des séries orales 2023/2024.
- Images extraites directement des livrets PDF fournis, sans recréation du contenu.
- Bibliothèque visuelle et cache hors ligne étendus.

## V17.74.0 – Bibliothèque de supports visuels officiels français et néerlandais

- Ajout d’une bibliothèque filtrable de 59 pages originales contenant des supports visuels issus des questionnaires officiels fournis : français 2022–2026 et néerlandais 2025–2026.
- Couverture : 23 pages françaises et 36 pages néerlandaises, dont les fiches d’expression orale 2025.
- Les pages sont rendues directement depuis les PDF originaux en WebP haute qualité ; aucun contenu, schéma ou visuel officiel n’a été redessiné.
- Ajout d’un accès depuis les parcours Français et Néerlandais. Les images sont chargées à la demande et mises en cache après consultation.
- Mise à jour du Service Worker, du manifeste audio et de la version.
- Limite explicitée dans l’interface : les pages officielles sont proposées comme ressources documentaires et ne sont pas artificiellement associées à des exercices originaux de la banque.

## V17.73.0 – Restauration de deux supports visuels officiels en mathématiques

- Restauration du schéma officiel des trois barrettes de la question 11 du CE1D Mathématiques 2022 (livret 1, page 10).
- Ajout du support original de la suite de figures de la question 1 du CE1D Mathématiques 2023 (livret 1, page 4) à l’item de formulation de la règle générale, qui était autonome dans la banque mais dépendait du schéma.
- Les deux images sont des pages extraites des questionnaires PDF fournis ; aucun dessin de substitution n’a été inventé.
- Audit comparatif documenté pour les quatre matières ; les tâches purement calculatoires ou textuelles ne reçoivent pas artificiellement une image.

## V17.72.0 – Réparation d’image corrompue et robustesse visuelle

- Restauration de la page 31 du questionnaire officiel de Sciences 2024 (`assets/official/2024/31.png`) à partir du PDF fourni.
- Détection des images vides ou illisibles dans l’audit des ressources.
- Fallback accessible pour les images qui échouent au chargement dans l’application.
- Mise à jour du cache Service Worker.

## V17.71.0 – Restauration des images officielles
- Restauration de 155 pages de questionnaires officiels CE1D Sciences 2022–2026 manquantes dans `assets/official/`.
- Pages extraites des PDF officiels fournis, avec correspondance entre le numéro de page affiché dans l’application et la page PDF correspondante.
- Contrôle automatisé : toutes les références locales `assets/official/` présentes dans les questions de `index.html` pointent désormais vers un fichier existant.
- Mise à jour du pied de page, de `VERSION.txt`, du manifeste audio, du README et du cache Service Worker.

## V17.70.0 – Mode examen blanc oral néerlandais
- Ajout d’un mode examen blanc avec tirage aléatoire parmi les huit situations de la simulation.
- Préparation chronométrée de 2 minutes, présentation de 3 minutes et interaction de 5 minutes (durées d’entraînement, explicitement non présentées comme durées officielles).
- En mode examen, notes personnelles, relances guidées et réponses modèles masquées ; autoévaluation finale conservée sur 30 points.
- Le mode entraînement guidé reste disponible sans modification de son parcours.
- Version, pied de page et cache du Service Worker alignés sur V17.70.0.

## V17.69.0 – Réponses modèles à trois niveaux en néerlandais

- Dans les 8 situations d’expression orale, les 16 questions que l’élève peut poser disposent désormais de trois réponses possibles du partenaire : courte, correcte et développée.
- Chaque réponse est accompagnée d’une traduction française pour soutenir la compréhension sans encourager la récitation.
- Les réponses modèles sont révélées à la demande, après que l’élève a prononcé sa question.
- Les 8 situations, les relances et la grille d’autoévaluation /30 sont conservées.
- Version, pied de page, manifeste audio et cache du Service Worker alignés sur V17.69.0.

## V17.68.0 – Questions posées par l’élève et réponses du partenaire
- Ajout, pour chacune des huit situations de simulation orale, de deux questions que l’élève peut poser à son interlocuteur.
- Ajout de réponses possibles du partenaire, révélées seulement après que l’élève a prononcé sa question ; les réponses sont des exemples d’entraînement, pas des réponses officielles.
- Conservation de la phase de réponses aux six relances et de la grille d’autoévaluation sur 30 points.
- Version, pied de page, manifeste audio et cache du Service Worker alignés sur V17.68.0.

## V17.67.0 – Dialogue adaptatif pour l’expression orale néerlandaise
- Ajout d’un parcours question par question dans la simulation orale.
- Réactions du partenaire différenciées selon que l’élève a répondu brièvement, développé sa réponse ou demandé une répétition.
- Ajout d’une relance encourageant l’élève à préciser sa réponse et d’un guidage de progression sur les six questions.
- Le mécanisme repose sur l’auto-déclaration de l’élève : aucune analyse automatique de la voix n’est revendiquée.
- Version, pied de page, manifeste audio et cache du Service Worker alignés sur V17.67.0.

## V17.66.0 – Simulation complète d’expression orale néerlandaise
- Ajout d’une page de simulation en trois étapes, construite autour des huit situations d’expression orale du dossier CE1D 2026.
- Ajout de relances d’entraînement en néerlandais, de la tâche sans interaction et de l’échange interactif.
- Ajout d’une autoévaluation sur 30 points reprenant les critères EOSI (6), EOEI (10) et ressources mobilisées (14) de la grille de référence.
- Ajout d’un accès depuis les chapitres « Spreken » et « Interactie » ; aucune composition d’examen blanc n’est modifiée.

## V17.65.0 – Atelier circuits et grilles d’expression orale néerlandaise

- Sciences : ajout d’un défi interactif de placement des symboles conventionnels pile, interrupteur et lampe dans un circuit en série, accessible depuis l’atelier de construction de représentations scientifiques.
- Néerlandais : harmonisation des 21 exercices de production orale sans interaction avec les critères EOSI de la grille CE1D 2026, sur 6 points.
- Néerlandais : harmonisation des 14 jeux de rôle avec la grille d’expression orale CE1D 2026 sur 30 points (EOSI 6, EOEI 10, ressources 14).
- Néerlandais : affichage de la note pédagogique et de la référence officielle sous les grilles d’autoévaluation.
- Service Worker : cache renouvelé pour diffuser les nouvelles activités et grilles.

## V17.64.0 – Renforcement des Sciences et du Néerlandais

- Sciences : ajout de huit exercices ciblés sur le classement scientifique, la mise en ordre d’une investigation et la lecture/légendage de schémas (circuit électrique, cycle de l’eau, système digestif et cycle de vie).
- Sciences : les nouveaux classements demandent d’annoncer un critère, de répartir les éléments et de justifier les choix à partir d’observations.
- Néerlandais : refonte des 21 grilles de production écrite du chapitre « Schrijven – messages et textes courts » selon la structure de la grille CE1D 2026 sur 20 points.
- Néerlandais : intégration des deux indicateurs incontournables (55 mots minimum et respect du sujet) et plafonnement automatique de l’autoévaluation à 8/20 si l’un d’eux n’est pas rencontré.
- Service Worker : renouvellement de la clé de cache pour diffuser les nouvelles données et grilles.

## V17.63.15 – Correction du manifeste audio Français

- Déclaration des six exercices `fr-ecoute-q076` à `fr-ecoute-q081` dans le manifeste audio central.
- Association de ces exercices au fichier existant `assets/audio/fr-listening-12.mp3`.
- Le lecteur audio commun peut désormais charger le MP3 et afficher les commandes de lecture dans ces exercices.
- Aucun fichier audio, contenu pédagogique, corrigé, barème ou progression élève n’a été modifié.
- Cache du service worker renouvelé pour forcer le chargement du manifeste corrigé.

## V17.63.14 – Renforcement des formats expérimentaux en Sciences

- Ajout de trois tâches documentaires originales : clé de détermination, diagnostic d’un circuit à partir de mesures et comparaison de cycles de vie.
- Barèmes détaillés de 5 points chacun, corrigés, indices et remédiations.
- Exercices marqués `practice-only` : ils enrichissent l’entraînement sans modifier les examens blancs.
- Rapport : `Audit/RENFORCEMENT_FORMATS_EXPERIMENTAUX_SCIENCES_V17.63.14.md`.

## V17.63.13 – Complément pédagogique Probabilités

- Ajout de trois exercices originaux de réponse construite : tirage sans remise, événement contraire et comparaison fréquence/probabilité théorique.
- Barèmes détaillés : 4, 3 et 4 points ; corrigés, indices et remédiations intégrés.
- Les trois exercices sont `practice-only` : aucun impact sur les examens blancs ni sur les quotas du générateur.
- Rapport : `Audit/COMPLEMENT_PEDAGOGIQUE_PROBABILITES_V17.63.13.md`.

## V17.63.13 – Complément pédagogique Probabilités

- Audit statique des deux chapitres : 53 questions / 120 points en Grandeurs ; 26 questions / 37 points en Probabilités.
- Analyse des formats, compétences, rattachements de domaine, politiques calculatrice et provenances.
- Aucun exercice, corrigé, barème ni quota modifié.
- Rapport : `Audit/REVUE_COUVERTURE_GRANDEURS_PROBABILITES_V17.63.12.md`.

## V17.63.11 – Simulation du générateur d’examens de Mathématiques
- 100 passations locales du générateur long de 41 questions.
- Contrôle des domaines, chapitres, modèles, profils de tâches, barème et contraintes du livret sans calculatrice.
- Résultats : moyenne 70,97 points ; 9 chapitres représentés dans chaque passation ; aucun modèle répété ; premier livret sous le plafond de 15 %.
- Aucun exercice, barème, quota ou contenu actif modifié.
- Rapport : `Audit/SIMULATION_GENERATEUR_EXAMENS_MATHS_V17.63.11.md`.

## V17.63.10 – Analyse de couverture des domaines de l’examen de Mathématiques

- Inventaire de 455 questions admissibles et 730 points cumulés dans la banque.
- Analyse des quatre domaines des Socles, des neuf chapitres, des cibles de pondération et des règles de sélection de l’examen long de 41 questions.
- Identification des limites nécessitant une simulation multi-passations avant toute modification pédagogique.
- Aucun exercice, corrigé, audio, examen blanc ou progression élève modifié.
- Rapport : `Audit/ANALYSE_COUVERTURE_DOMAINES_EXAMEN_MATHS_V17.63.10.md`.

## V17.63.9 – Suites de figures illustrées en Mathématiques
- Renforcement du chapitre Nombres : l’exercice de suite de carrés comporte désormais un schéma directement visible dans l’énoncé.
- Ajout de deux exercices originaux de généralisation à partir de suites de figures : triangles accolés (côtés partagés) et mosaïque de carrés.
- Les deux nouveaux exercices disposent chacun d’une grille de correction explicite sur 3 points et d’indices/remédiations.
- La banque du chapitre Nombres passe de 53 à 55 questions. Aucun ancien identifiant, audio, examen blanc ou progression élève n’est supprimé.
- Rapport : `Audit/SUITES_FIGURES_ILLUSTREES_MATHS_V17.63.9.md`.

# V17.63.8 — Suites, régularités et invariants en Mathématiques
- Ajout de quatre exercices originaux au chapitre Nombres : poursuite de suites, analyse des écarts, modélisation d’une suite de figures et identification d’un périmètre invariant.
- Trois activités demandent une réponse construite et disposent d’une grille de correction explicite ; un QCM sert de vérification intermédiaire.
- Compétences dédiées `math_sequences` et `math_invariants`, identifiables dans la taxonomie.
- Les exercices existants, les examens blancs, les audios et la progression des élèves sont conservés.
- Rapport : `Audit/COMPLEMENT_SUITES_REGULARITES_INVARIANTS_MATHS_V17.63.8.md`.

# V17.63.7 — Revue de couverture de la lecture en Français
- Inventaire de la banque Français : 310 questions dans huit chapitres.
- Analyse des formats de réponse du chapitre Lecture : 33 QCM, 11 réponses rédigées et une réponse construite.
- Contrôle documentaire des deux générateurs : examen pédagogique long de 40 questions et simulation CE1D 2026 de 23 questions / 95 points.
- Identification des priorités : réponses construites appuyées sur des indices, confrontation réelle des documents et normalisation des compétences.
- Aucun exercice, corrigé, barème actif, audio ou progression élève modifié.
- Rapport : `Audit/REVUE_COUVERTURE_LECTURE_FRANCAIS_V17.63.7.md`.

# V17.63.6 — Fiabilisation de la production écrite en Français
- La simulation « Format CE1D 2026 » sélectionne explicitement la tâche `fr37-redaction-critique-lecture-01`.
- Conservation du barème et de la grille natifs à 35 points ; suppression de la redistribution artificielle des points sur une tâche q041–q047.
- Contrôle bloquant si le barème de la tâche ou la somme de sa grille ne vaut pas 35 points.
- Aucun autre exercice, corrigé, audio ou progression modifié.

# V17.63.5 — Audit de pondération de l’examen de Français

- Confirmation de la sélection de la tâche longue `fr37-redaction-critique-lecture-01` (35 points).
- Documentation des 40 questions, des deux blocs et des neuf activités préparatoires non `written`.
- Mise en évidence du caractère variable du total de points selon les tirages.
- Ajout du rapport et de la matrice de la banque française.
- Aucun exercice, barème actif, audio ou progression élève modifié.

# V17.63.4 — Pondération de la production écrite en Français

## V17.63.4
- Correction du générateur d’examen long de Français : sélection déterministe de la tâche `fr37-redaction-critique-lecture-01`, notée sur 35 points.
- Les sept tâches `fr-redaction-q041` à `fr-redaction-q047` restent disponibles dans la banque d’entraînement, mais ne sont plus utilisées comme substitut aléatoire à la production longue de l’examen.
- Ajout d’un audit détaillé des tâches longues et d’une matrice des barèmes.
- Aucun audio, parcours élève, compte, ni contenu des neuf questions de préparation à l’écriture modifié.

# V17.63.3 — Revue ciblée du Français

## V17.63.3 – Revue ciblée du Français après l’audit externe N°03
- Analyse du générateur d’examen long : 40 questions, avec 10 questions au bloc de production dont une seule tâche longue tirée parmi sept.
- Cadrage de la vérification des points réels, des tâches d’écriture et de la longueur des supports de lecture.
- Aucun exercice, corrigé, barème actif, audio ou progression modifié. Rapports : `Audit/REVUE_FRANCAIS_AUDIT_N03_V17.63.3.md` et `Audit/PLAN_CONTROLE_FRANCAIS_V17.63.3.csv`.

# V17.63.2 — Comparaison avec l’audit externe N°03 et fiabilisation audio

- Comparaison de l’audit externe (réalisé sur V17.62.77) avec l’archive V17.63.1.
- Correction du service worker : seules les réponses HTTP 200 complètes sont mises en cache ; les réponses partielles HTTP 206 ne sont plus passées à `cache.put`.
- Pré-cache des 74 fichiers MP3 présents dans `assets/audio/` (au lieu de 37). Les trois fichiers NL45–NL47 restent conservés mais ne sont pas déclarés comme exercices actifs.
- Version du manifeste audio central alignée sur 17.63.2.
- Rapport comparatif et inventaire détaillé ajoutés dans `Audit/`.
- Aucun énoncé, corrigé, barème, progression ou fichier audio n’a été modifié ou supprimé.
- Contrôles : références MP3, présence des fichiers pré-chargés, cohérence des versions, JSON, syntaxe JavaScript du service worker et intégrité ZIP.

## V17.63.1 – Revue transversale des compétences de démarche scientifique
- Analyse des huit chapitres Sciences : 209 questions, dont 84 de type « written ».
- Matrice de répartition par chapitre et compétence ; repérage des compétences transversales mobilisées hors du chapitre « Démarche scientifique ».
- Aucun exercice, corrigé, barème actif, progression ou audio modifié. Rapports : `Audit/REVUE_TRANSVERSALE_COMPETENCES_SCIENCES_V17.63.1.md` et `.csv`.

## V17.63.0 – Revue qualitative du chapitre Histoire de la vie et des sciences
- Revue des 21 questions du chapitre ; contrôle des grilles détaillées et points de vigilance sur hypothèses, preuves, chronologie, causalité et interprétation des modèles.
- Aucun contenu actif ni barème modifié. Rapports : `Audit/REVUE_QUALITATIVE_HISTOIRE_VIE_SCIENCES_V17.63.0.md` et `.csv`.

## V17.62.99 – 20/12/2026
- Revue qualitative du chapitre Sciences « L’air, l’eau et le sol » (16 questions).
- Six grilles vérifiées : totaux cohérents.
- Quatre missions documentaires signalées : documents/mesures absents des énoncés ; aucun barème actif modifié. Rapports dans `Audit/`.

## V17.62.98 – Revue qualitative du chapitre Corps humain et santé
- Relecture des 27 questions ; contrôle arithmétique des 6 barèmes détaillés (6/6 cohérents).
- Signalement de trois supports absents des énoncés : schéma de villosité, schémas du coude, tableau des échanges gazeux.
- Aucun barème actif, exercice, corrigé, progression ou audio modifié. Rapports dans `Audit/`.

# CHANGELOG

## V17.62.97 – Revue qualitative des barèmes d’énergie
- Relecture des 35 questions du chapitre « Énergie, chaleur et électricité », dont 13 grilles multicritères.
- Totaux des 13 grilles cohérents avec les points annoncés.
- Recommandations d’arbitrage enseignant ; aucun barème actif modifié.
- Rapport et synthèse : `Audit/REVUE_QUALITATIVE_BAREMES_ENERGIE_V17.62.97.md` et `.csv`.

## V17.62.95 – Arbitrage enseignant des barèmes de Sciences du vivant
- Relecture ciblée de sept questions rédigées du chapitre Sciences du vivant.
- Ajout d'une grille d'arbitrage pour harmoniser la correction et éviter les doubles pénalisations.
- Aucun barème actif, énoncé, corrigé, progression ou audio modifié.
- Rapport : `Audit/ARBITRAGE_ENSEIGNANT_SCIENCES_VIVANT_V17.62.95.md` ; synthèse CSV associée.


- Ajout d’une grille d’arbitrage détaillée pour cinq activités rédigées : démarche-var01, démarche-var02, démarche-var07, environnement-var03 et histoire-var11.
- Clarification des attentes, réponses équivalentes acceptables, limites scientifiques et points de vigilance pour éviter les doubles comptes.
- Aucun barème actif, total de points, identifiant, énoncé, corrigé, progression, audio ou manifeste audio modifié. Les grilles restent des aides d’interprétation et ne créent pas de notation automatique partielle.
- Rapports : `Audit/ARBITRAGE_ENSEIGNANT_BAREMES_SCIENCES_V17.62.94.md` et `.csv`.

## V17.62.93 – Revue qualitative des barèmes de Sciences
- Inventaire de 209 activités Sciences dans 8 chapitres, dont 84 questions rédigées avec grille de critères.
- Contrôle arithmétique : les 84 sommes de critères correspondent aux points annoncés.
- Revue qualitative des critères composites, seuils quantitatifs, protocoles, réponses alternatives et conclusions proportionnées aux données.
- Aucun barème actif ni exercice modifié ; ajout d’un rapport et d’un inventaire CSV pour validation pédagogique.
- Rapports : `Audit/REVUE_QUALITATIVE_BAREMES_SCIENCES_V17.62.93.md` et `Audit/INVENTAIRE_BAREMES_SCIENCES_V17.62.93.csv`.

# V17.62.92 – Grille d’arbitrage pédagogique des barèmes de mathématiques

- Ajout d’une grille opérationnelle pour les 12 points d’attention identifiés en V17.62.91 : preuves attendues, erreurs reportées, critères composites, interprétations et risques de double pénalisation.
- Ajout d’une synthèse CSV pour faciliter la revue par un enseignant.
- Aucun barème actif ni exercice modifié avant validation pédagogique.

# V17.62.91 – Revue qualitative des barèmes de mathématiques

- Relecture qualitative des 44 barèmes : 12 points d’attention consignés, notamment les critères regroupant plusieurs opérations, les preuves demandées mais non notées explicitement et les formulations à rendre observables.
- Vérification ciblée des principaux résultats mathématiques; aucune erreur arithmétique manifeste relevée dans les calculs contrôlés.
- Aucun barème ni exercice modifié avant validation pédagogique. Rapport : `Audit/REVUE_QUALITATIVE_BAREMES_MATHS_V17.62.91.md`.

# V17.62.90 — Audit structurel des barèmes de mathématiques

- Audit reproductible de 44 barèmes détaillés : sommes des critères et nombres de critères conformes aux totaux annoncés.
- Rapport et matrice de résultats ajoutés ; les 44 entrées restent soumises à une revue pédagogique humaine.
- Aucune attribution automatique de points partiels et aucun barème modifié.
- Cache du service worker renouvelé ; aucun contenu audio ou exercice remplacé.

# V17.62.89 – Valorisation prudente des étapes mathématiques

- Ajout d’une consigne contextuelle dans les réponses construites de mathématiques : distinguer la justesse de la méthode de celle du résultat final.
- Rappel explicite : les points partiels reposent sur une grille détaillée existante ; en l’absence de critères, l’application ne fabrique pas de barème implicite.
- L’IA demeure un commentaire facultatif et indicatif ; elle ne modifie pas automatiquement l’estimation validée.
- Aucun contenu d’exercice, corrigé, score historique, MP3 ou manifeste audio modifié.

## V17.62.88 – Arrondis et tolérances numériques explicites
- Le correcteur tient compte de la précision demandée lorsqu’elle est explicitement encodée (`roundingDecimals`/`decimals`) ou clairement formulée (unité, dixième, centième, millième).
- Sans consigne d’arrondi explicite, la tolérance propre à la question reste inchangée.
- Les conversions d’unités compatibles sont réalisées avant la comparaison ; les unités incompatibles restent refusées.
- Cache du service worker renouvelé. Voir `Audit/AUDIT_ARRONDIS_TOLERANCES_NUMERIQUES_V17.62.88.md`.

## V17.62.88 – Pourcentages, fractions et nombres décimaux

- Reconnaissance contrôlée des équivalences (ex. 25 %, 1/4 et 0,25) uniquement lorsque la consigne traite explicitement de pourcentage, fraction ou proportion, ou que la question active ce comportement.
- Refus des dénominateurs nuls ; conservation de la tolérance définie par la question.
- Aucune conversion implicite hors contexte adapté.
- Cache du service worker renouvelé.

## V17.62.86 – Conversions d’unités contrôlées
- Le correcteur des réponses numériques convertit les unités métriques reconnues lorsqu’elles appartiennent à la même grandeur (longueur, masse, durée, volume ou aire).
- Exemples : `150 cm` est équivalent à `1,5 m` ; `150 mm` ne l’est pas.
- Les unités incompatibles ou inconnues sont refusées lorsqu’une unité reconnue est fournie. Une unité absente conserve le comportement numérique antérieur.
- Les tolérances propres aux questions sont conservées ; aucune conversion de pourcentage, de température, de vitesse ou de monnaie n’est ajoutée.

## V17.62.85 – Reconnaissance contrôlée des fractions équivalentes
- Le correcteur accepte les fractions numériques simples équivalentes à leur écriture décimale (ex. `1/2`, `0,5`, `2/4`).
- Prise en charge dans les réponses numériques et dans les réponses mathématiques courtes.
- Les dénominateurs nuls, les formats ambigus et les conversions implicites d’unités ou de pourcentages ne sont pas acceptés.
- Tolérance numérique conservée ; aucun barème ni réponse attendue modifié.
- Cache hors ligne renouvelé.

## V17.62.84 – Tolérance contrôlée aux expressions algébriques équivalentes
- Ajout d’une canonicalisation limitée aux sommes de monômes du premier degré, pour reconnaître le réordonnancement et la décomposition de termes semblables.
- Exemples acceptés : `2a+b`, `b+2a`, `a+a+b`, `3x-2y` et `-2y+3x`.
- Exemples distincts toujours refusés : `2a+b` et `2a-b`, `2a+b` et `2a+2b`, `a+b` et `ab`.
- La ponctuation finale ne pénalise plus une expression correcte. Les expressions complexes non reconnues restent évaluées par les règles existantes ; aucune équivalence générale non démontrée n’est supposée.
- Barèmes et réponses attendues inchangés. Cache hors ligne renouvelé.

## V17.62.83 – Conseils méthodologiques adaptés à chaque question
- Suppression du recours automatique au conseil méthodologique global du chapitre dans la rétroaction de chaque question : ce conseil pouvait être hors sujet (ex. équation dans une question de réduction d’expression).
- Ajout d’une fonction de conseil contextualisé selon le type de réponse (numérique, rédigée, texte, tableau/construction, classement/association ou réponse standard).
- Priorité conservée aux conseils spécifiques définis au niveau de la question.
- Aucun barème, réponse attendue, exercice, audio ou manifeste modifié.
- Cache hors ligne renouvelé.

## V17.62.83 – Correction de l’évaluation des expressions littérales
- Reconnaissance d’un résultat mathématique correct placé sur la dernière ligne d’une réponse développée (ex. « Donc 2a+b »).
- Conseil méthodologique spécifique à la réduction d’expressions littérales pour la question officielle CE1D 2024 Q9A ; suppression du conseil hors sujet relatif aux deux membres d’une équation.
- Amélioration du conseil et de la remédiation associés à cette question.
- Cache hors ligne renouvelé.

## V17.62.81 – Correction affichage du module Sciences

- Remplacement du paragraphe contenant les liens par un conteneur flex dédié avec `gap` et retour à la ligne contrôlé.
- Boutons en `inline-flex`, hauteur automatique, largeur bornée et comportement mobile en colonne.
- Correction du chevauchement des liens dans le sélecteur de questionnaires.
- Cache du service worker renouvelé ; version, README et footer synchronisés.
- Audit : `Audit/AUDIT_AFFICHAGE_LIENS_SCIENCES_V17.62.81.md`.

## V17.62.80 – Autonomie des productions écrites en français
- Correction des questions FR-Q043 et FR-Q044 : ajout d’un récit-support autonome directement dans chaque question.
- Suppression de la référence à une nouvelle lue dans un bloc antérieur.
- Adaptation des indices et remédiations pour qu’ils renvoient au texte fourni dans la question.
- Conservation des barèmes sur 15 points et des critères d’évaluation.
- Cache hors ligne renouvelé ; aucun audio ni contenu antérieur supprimé.
- Audit : `Audit/AUDIT_AUTONOMIE_QUESTIONS_REDACTION_FR_V17.62.80.md`.

# CHANGELOG – Cap CE1D 2027

## V17.62.79 – Mesures atypiques et traitement des données en Sciences

- Ajout d’un atelier interactif sur les mesures atypiques et les répétitions expérimentales.
- Dossier documentaire : protocole, tableau de résultats et note de laboratoire décrivant un courant d’air lors d’un essai.
- Calcul comparé des moyennes avec et sans l’essai perturbé ; l’exclusion est justifiée par une information documentée et non par la seule apparence de la valeur.
- Quatre activités avec corrections et rétroactions ; conclusion scientifique prudente et méthode transférable au CE1D.
- Ressource reliée aux leçons de Sciences et ajoutée au cache hors ligne.
- Synchronisation de VERSION.txt, README, footer et cache. Aucun MP3, manifeste audio ou exercice existant modifié.
- Audit : `Audit/AUDIT_MESURES_ATYPIQUES_SCIENCES_V17.62.79.md`.

## V17.62.78 – Activation pédagogique des écoutes NL48–NL62 et FR10–FR12

- Raccordement de 18 nouveaux documents audio à la banque active : 15 écoutes néerlandaises et 3 reportages français.
- Six questions rédigées en français par écoute, soit 108 questions nouvelles.
- Barème détaillé de 2 points par question et 12 points par écoute, avec critères issus des corrigés préparatoires.
- Consignes rappelant que les reformulations fidèles sont acceptées ; distinction explicite entre faits, hypothèses et informations à confirmer.
- FR09 et ses six questions existantes conservés sans modification.
- Aucun MP3 antérieur, manifeste TTS ou exercice existant remplacé.
- Audit : `Audit/ACTIVATION_ECOUTES_NL48_62_FR10_12_V17.62.78.md`.

## V17.62.77 – Intégration des derniers fichiers audio

- Ajout des 15 MP3 néerlandais NL48 à NL62 et des 4 MP3 français FR09 à FR12.
- Enregistrement des 19 ressources dans le manifeste audio central et le cache hors ligne.
- FR09 dispose déjà de ses six questions actives ; les autres nouveaux audios restent inactifs jusqu’au raccordement de leurs questions et barèmes.
- Aucun ancien MP3 ni exercice existant remplacé.


## V17.62.76 – Variables contrôlées et validité expérimentale

- Nouvel atelier de Sciences sur les variables et la validité expérimentale.

# V17.62.75 – Analyse croisée de documents scientifiques

- Ajout d’un dossier original combinant protocole expérimental, tableau de mesures et graphique comparatif.
- Quatre activités interactives : interprétation des résultats, calcul de variations, critique d’une généralisation et amélioration du protocole.
- Corrections détaillées et méthode de conclusion scientifique ; données fictives explicitement signalées.
- Ressource autonome reliée à l’espace de leçon Sciences et ajoutée au cache du service worker.
- Aucun exercice existant, audio, manifeste TTS ou résultat d’élève modifié.
- Audit : `Audit/AUDIT_ANALYSE_CROISEE_SCIENCES_V17.62.75.md`.

# V17.62.74 – Lecture et interprétation de graphiques en Sciences

- Ajout de `lire-graphiques-sciences.html` : axes et unités, lecture de données, analyse d’une tendance et prudence dans les conclusions.
- Ajout d’un accès depuis les ressources et le contenu de leçon Sciences.
- Ajout au pré-cache du service worker et renouvellement du nom de cache.
- Données pédagogiques fictives clairement identifiées ; aucun audio ou contenu actif existant remplacé.
- Audit : `Audit/AUDIT_LECTURE_GRAPHIQUES_SCIENCES_V17.62.74.md`.

# V17.62.73 – Fiabilité des mesures en Sciences

- Ajout d’un atelier interactif : répétitions, dispersion, valeurs atypiques et interprétation prudente.
- Intégration dans les accès pédagogiques Sciences et le cache du service worker.
- Aucun contenu de banque de questions, résultat élève, audio ou progression modifié.
- Jeux de données explicitement fictifs ; aucune sauvegarde de réponses.

# V17.62.72 – Compréhension fine et fiabilité des informations

- Ajout des écoutes préparatoires NL60 à NL62 : conditions et intentions, confrontation de témoignages, hiérarchie des sources et consignes actualisées.
- Ajout de FR12 : reportage à trois voix distinguant témoignage, résultat vérifié et interprétation, avec analyse des limites d’une mesure.
- Six questions et barème analytique de 12 points par écoute ; paraphrases sémantiquement correctes acceptées.
- Scripts ajoutés aux manifestes TTS NAS uniquement : aucun MP3 généré, aucun exercice audio non validé activé.
- Aucun ancien MP3 ni exercice actif remplacé.
- Audit : `Audit/PREPARATION_ECOUTES_NL60_62_FR12_V17.62.72.md`.

## V17.62.71 — Préparation NL57–NL59 et FR11
- Trois écoutes néerlandaises préparées sur les inférences, les messages ambigus et les sources contradictoires.
- FR11 : débat radiophonique à trois voix pour distinguer faits, opinions, arguments et conditions.
- 24 questions avec corrigés et barèmes analytiques, 48 points au total.
- Ajout des quatre scripts aux manifestes TTS ; génération et validation MP3 en attente.
- Aucun ancien audio ni exercice actif remplacé.
- Synchronisation du pied de page, VERSION.txt, README, CHANGELOG et cache service worker.

## V17.62.70 — Préparation des écoutes NL54–NL56 et FR10
- Création de trois scripts néerlandais longs (NL54–NL56), avec questions de compréhension, corrigés et barèmes sur 12 points chacun.
- Création de FR10 : reportage français à trois interlocuteurs, six questions et barème sur 12 points.
- Ajout des quatre scripts aux manifestes TTS pour génération sur le NAS.
- Les MP3 restent à générer et valider ; les exercices restent hors de la banque active.
- Aucun ancien audio, exercice, compte, résultat élève ou donnée Supabase modifié.
- Synchronisation de VERSION.txt, pied de page, README, CHANGELOG et cache du service worker.

## V17.62.69 — Préparation des écoutes NL51–NL53 et FR09
- Création de trois scripts néerlandais longs (NL51–NL53), chacun avec six questions, corrigé et barème de 12 points.
- Ajout des scripts NL51–NL53 au manifeste `audio-manifest-nl-long.json` pour génération via le TTS NAS.
- Complément de FR09 : questions de compréhension, corrigé analytique, approfondissements et contrôles audio. L’entrée `fr-listening-09` existante est conservée.
- Aucun MP3 généré/remplacé ; aucun exercice publié dans la banque active ; aucune donnée élève/Supabase modifiée.
- Version du pied de page, VERSION.txt, README et cache du service worker synchronisés.

## V17.62.68 — Préparation pédagogique des écoutes NL48–NL50
- Création de trois dialogues néerlandais longs (NL48–NL50) avec trois interlocuteurs ou échanges multi-voix.
- Ajout de 18 questions de compréhension en français, réponses attendues, explications et barèmes critériés (12 points par écoute).
- Ajout des trois scripts au manifeste `audio-manifest-nl-long.json` pour génération via le TTS NAS.
- Les MP3 restent à générer et écouter ; les exercices ne sont pas encore intégrés à la banque active.
- Aucun ancien MP3, identifiant d'exercice, résultat élève ou donnée Supabase n'a été modifié.
- Préparation FR09 et futurs dialogues français longs à trois interlocuteurs maintenue comme chantier suivant.
- Version du pied de page, VERSION.txt et cache du service worker synchronisés.

# Changelog

## V17.62.67 — Correction du démarrage du mode démo
- Déplacement du branchement des boutons de démonstration après la déclaration des fonctions `startDemoMode` et `exitDemoMode`.
- Correction de l’erreur `ReferenceError: startDemoMode is not defined` causée par l’ordre d’exécution des scripts.
- Conservation de l’isolation mémoire du mode démo et du blocage des synchronisations automatiques pendant cette session.

## V17.62.66 — Première version du mode démo
- Ajout d’un accès « Découvrir l’application » depuis l’écran d’accueil.
- Création d’un profil fictif temporaire « Alex (démo) ».
- Mise en place d’un stockage mémoire isolé : les écritures de stockage navigateur sont conservées uniquement en mémoire pendant la démo.
- Désactivation des points d’entrée de synchronisation Supabase pendant le mode démo.
- Ajout d’un bandeau permanent et d’une sortie explicite du mode démo.
- Les données réelles déjà présentes dans le navigateur ne sont pas lues ni modifiées pendant la démo.


## V17.62.65 — Correction du JavaScript de connexion
- Correction d'une accolade manquante dans la banque de questions d'écoute néerlandaise, après NL32.
- Cette erreur empêchait l'analyse de tout le script principal et bloquait les gestionnaires des boutons de connexion.
- Conservation de tous les contenus, audios et données du projet.
- Cache du service worker renouvelé.


## V17.62.64 — 18 décembre 2026
- Correction de l'écran d'accueil : le formulaire de connexion élève est désormais présent directement dans le HTML de l'espace de connexion, sans dépendre d'un déplacement JavaScript tardif.
- Renforcement du branchement du bouton « Ouvrir l’espace parent ».
- Conservation de l'ensemble des contenus et ajouts précédents.
- Incrément du cache du service worker pour forcer le chargement de la nouvelle version.


## V17.62.63 — 18 décembre 2026
- Ajout d'un document de préparation contenant 15 questions de compréhension pour NL45–NL47, avec réponses attendues et barèmes.
- Les exercices restent hors de la banque active jusqu'à validation de la correspondance entre les MP3 et les scripts.
- Conservation des audios NL45–NL47 dans `assets/audio/`.
- Rappel du chantier des audios longs de français dans le suivi du projet.


## V17.62.62 — 18 décembre 2026
- Intégration des MP3 générés NL45, NL46 et NL47 dans `assets/audio/`.
- Ajout des trois fichiers au pré-cache du service worker.
- NL09 reçu à nouveau : fichier identique à celui déjà présent dans le projet, conservé sans duplication.
- Les scripts et le manifeste TTS long restent synchronisés ; aucune question nouvelle n'est intégrée avant validation pédagogique des audios.


## V17.62.61 — 18 décembre 2026
- Ajout des scripts NL45 à NL47 au manifeste TTS néerlandais long (voix Piper belge, vitesse 0,88).
- Progression : adaptation d’un programme sportif, évaluation critique de sources documentaires et organisation d’une collecte avec solution de remplacement.
- MP3 non générés ; questions proposées dans les fiches de conception, sans intégration à la banque avant validation audio.
- Ajout d’un plan de suivi dédié aux longs audios de compréhension française : FR09 à générer/valider, puis création progressive de FR10 et suivants.

## V17.62.60 — 18 décembre 2026
- Intégration de 72 questions de compréhension pour les écoutes NL33 à NL44.
- Questions adaptées au contenu réel des scripts, avec réponses attendues, explications, aides, remédiations et barèmes critériés.
- Ajout des douze MP3 NL33–NL44 au pré-cache du service worker.
- Identifiants de questions : Q065 à Q136 ; banque existante conservée.


## V17.62.58 — 18 décembre 2026
- Ajout des scripts NL42 à NL44 au manifeste de génération TTS NAS.
- Progression : reconstruction d'événements à partir de témoignages, arbitrage entre contraintes et interprétation d'une intention dans un message ambigu.
- MP3 non générés ; questions proposées dans les fiches de conception, sans intégration à la banque d'exercices.


## V17.62.56 — 18 décembre 2026
- Ajout des scripts NL36 à NL38 au manifeste de génération TTS NAS.
- Progression : objet perdu et vérification d'identité, sortie avec scénario météo alternatif, arbitrage d'un budget collectif.
- MP3 non générés et exercices non publiés dans la banque avant écoute de validation.


## V17.62.55 — 17 décembre 2026
- Ajout des scripts d’écoute néerlandaise NL33, NL34 et NL35 au manifeste de génération TTS NAS.
- Progression : organisation d’une foire scientifique, rectification d’informations contradictoires, décision collective sous contraintes.
- Audios non générés ; questions non intégrées à la banque avant validation des MP3.


## V17.62.54 — 17 décembre 2026
- Synchronisation de la version dans le README, le manifeste web, le pied de page et le service worker.
- Contrôle de cohérence de la série d'écoute néerlandaise NL30–NL32 : trois MP3 présents et questions associées avec barèmes détaillés.
- Aucun changement apporté aux contenus pédagogiques déjà intégrés dans V17.62.53.


## V17.62.53 — 17 décembre 2026
- Intégration des audios néerlandais NL30, NL31 et NL32 dans les ressources locales.
- Ajout de 10 questions ouvertes corrigées et barémées pour NL31 et NL32 (Q055–Q064), avec attribution des points par élément attendu.
- Conservation des questions déjà présentes pour NL30 (Q051–Q054) ; audio et scripts NL30–NL32 conservés.
- Les audios restent associés directement aux exercices ; aucune transcription n'est affichée à l'élève.
- Mise à jour de la version de l'application.

# CHANGELOG — Cap CE1D 2027

## V17.62.52 — Préparation de l’audio FR09

- Ajout du script FR09 « Le journal de l’école » au manifeste français et à sa documentation.
- Ajout de six questions ouvertes Q058–Q063, avec barèmes détaillés et points partiels. L'audio FR09 sera disponible après génération sur le NAS.
- Correction du générateur français : ligne `FORCE` valide et contrôle de la seule voix Kokoro configurée.


## V17.62.51 — Simulation d’audition française FR08

- Ajout d'une simulation dédiée : 6 questions, 15 points, 30 minutes.
- Bouton d'accès depuis les évaluations de français.
- Retrait du script de l'audio des consignes destinées aux élèves afin d'éviter de révéler les réponses avant l'écoute.


## V17.62.50 — Intégration audio français 08 et questions

- Intégration de `fr-listening-08.mp3` dans `assets/audio`.
- Ajout de six questions ouvertes fr-ecoute-q052 à fr-ecoute-q057, avec barèmes analytiques et points partiels.
- Les huit fichiers audio français FR01–FR08 sont intégrés aux ressources.


## V17.62.49 — Lecture : intention, inférence et comparaison

- Ajout des questions lezen-a2-q046 à lezen-a2-q051 avec six documents courts inédits.
- Compétences : comprendre la fonction d'une consigne, identifier le public cible, distinguer les informations explicites et implicites, comparer deux avis et déduire le but d'une action.
- Barèmes analytiques de 2 points avec sous-critères et formulations acceptées en français et en néerlandais.


## V17.62.48 — Lecture fonctionnelle : quatre nouveaux documents

- Ajout des questions lezen-a2-q038 à lezen-a2-q045 : bibliothèque, entraînement sportif, livraison/retour et perturbation ferroviaire.
- Huit réponses construites de 2 points avec barèmes analytiques, sous-critères et points partiels.
- Variantes de réponses acceptées en français et en néerlandais.


## V17.62.47 — Compréhension écrite : réponses construites et barèmes partiels

- Ajout des questions lezen-q048 à lezen-q051 sur les documents « Herstelmiddag ».
- Barèmes analytiques avec sous-critères et points partiels.
- Variantes de réponses acceptées en français et en néerlandais.


## V17.62.46 — 14 décembre 2026
- Amélioration des barèmes des questions d'audition NL Q039–Q046 utilisées dans l'épreuve intégrée.
- Décomposition des critères composites en sous-critères pondérés afin de permettre un crédit partiel explicite.
- Ajout d'exemples de formulations équivalentes en français et en néerlandais ; ces exemples guident l'IA sans limiter les synonymes acceptables.
- La fonction Supabase `correct-writing` transmet les sous-critères et formulations acceptées, contrôle leur cohérence et demande une évaluation séparée des éléments.
- Les scores IA restent indicatifs et les auto-évaluations par cases à cocher restent provisoires.

## V17.62.45 — 14 décembre 2026
- Ajout d'une épreuve intégrée de néerlandais combinant compréhension à l'audition et compréhension écrite.
- Partie audition : 8 questions Q039–Q046 liées aux audios NAS 27 et 28, avec barèmes existants.
- Partie lecture : 8 questions Q036–Q043 du dossier fonctionnel « Herstelmiddag ».
- Format : 16 questions, 40 points, 60 minutes. Les simulations séparées restent disponibles.

## V17.62.44 — 14 décembre 2026
- Ajout d'un second dossier de lecture néerlandaise plus exigeant, construit autour d'un e-mail, d'une affiche et d'un court article informatif.
- Ajout de 12 activités Q036 à Q047 : compréhension globale, repérage, inférence, consignes de sécurité et croisement d'informations.
- Nouvelle simulation accessible depuis Évaluations > Néerlandais : 12 questions, 24 points, 45 minutes.
- La première simulation de lecture fonctionnelle et la simulation d'audition restent disponibles.

## V17.62.43 — 14 décembre 2026
- Création d'une simulation de compréhension écrite néerlandaise : 12 questions, 24 points, 40 minutes.
- La simulation s'appuie sur trois documents fonctionnels (e-mail, affiche et règlement) et demande de croiser les informations.
- Ajout des activités Q032 à Q035 ; la banque de lecture compte désormais 35 questions.
- Ajout d'un accès direct à la simulation dans la rubrique Évaluations – Néerlandais.
- Aucun MP3 n'est requis pour cette simulation de lecture.

## V17.62.42 — 14 décembre 2026
- Néerlandais – compréhension écrite : ajout de huit activités Q024 à Q031 basées sur trois documents fonctionnels complémentaires (e-mail, affiche et règlement).
- Compétences : repérage d’informations, échéances, coûts, consignes, autorisations et croisement d’informations entre plusieurs documents.
- Les documents sources sont intégralement intégrés aux questions ; consignes, explications et remédiations restent en français.
- Les 23 activités précédentes et les autres contenus sont conservés.

## V17.62.41 — 14 décembre 2026
- Néerlandais – compréhension écrite : ajout de huit activités Q016 à Q023 basées sur deux documents complets (avis de bibliothèque et récit de sortie scolaire).
- Compétences : repérage d’informations, cause-conséquence, échéances, vocabulaire en contexte, point de vue et inférence.
- Chaque question contient le document complet, une consigne en français, des choix, une correction et une remédiation ciblée.
- Les 15 activités précédentes et les autres matières sont conservées.


## V17.62.40 — 14 décembre 2026
- Mise à jour de la simulation de compréhension à l’audition néerlandaise : 16 questions fixes (Q039–Q054), couvrant les écoutes 27 à 30.
- Durée indicative portée à 60 minutes ; les quatre supports audio sont annoncés explicitement dans le parcours.
- La sélection vérifie la présence des 16 questions avant de démarrer, afin d’éviter une simulation partielle ou incohérente.
- Aucun énoncé, corrigé, barème ou identifiant d’exercice n’est modifié ; aucune question liée aux audios 31 et suivants n’est incluse avant validation des MP3.


## V17.62.39 — 14 décembre 2026
- Préparation de l'écoute néerlandaise 32 « De bibliotheek verandert » : dialogue à trois voix, accès à la bibliothèque, horaires temporaires et réservations.
- Préparation de l'écoute française 08 « Organiser la journée portes ouvertes » : dialogue long à trois voix, chronologie, contraintes, budget et échéances.
- Ajout des deux scripts et des entrées correspondantes dans les manifestes TTS NAS. Les MP3 ne sont pas encore générés et les questions ne sont pas intégrées avant contrôle audio.
- Le générateur français conserve désormais les MP3 existants par défaut ; `--force` est requis pour les remplacer.
- Aucun exercice existant, historique élève, audio existant ou ressource officielle n'est modifié.
- Rapport : `Audit/PREPARATION_ECOUTES_NL32_FR08_V17.62.39.md`.


## V17.62.38 — 14 décembre 2026
- Préparation de l’écoute néerlandaise 31 « De schoolpodcast » : déplacement d’un enregistrement, répartition des tâches, échéances et distinction entre décision confirmée et option soumise à autorisation.
- Ajout du script `audio-scripts-nl-31.md`, de questions proposées et de l’entrée `nl-listening-31` dans le manifeste TTS NAS.
- Le MP3 n’est pas encore généré ; aucune question n’est ajoutée à la banque avant écoute et contrôle du fichier.
- Les audios 27 à 30, les exercices existants, les progressions et les ressources officielles sont conservés.
- Rapport : `Audit/PREPARATION_ECOUTE_NL_31_V17.62.38.md`.

## V17.62.37 — 14 décembre 2026
- Intégration de l’audio néerlandais 30 et de quatre activités (12 points).
- Conservation des contenus antérieurs.

## V17.62.36 — 13/12/2026
- Ajout de l’écoute longue néerlandaise 30 au manifeste TTS NAS.
- Correction du générateur : il traite désormais toutes les entrées du manifeste (27 à 30) et conserve les MP3 déjà présents ; seul le fichier 30 manquant sera généré.
- Synchronisation de VERSION.txt, README, CHANGELOG, pieds de page, manifeste et cache service worker.

## V17.62.35 — 13/12/2026

- Préparation d’une quatrième écoute conversationnelle néerlandaise « De afspraak die verandert » : changement de salle et d’horaire, accès alternatif, distinction entre heure de début et heure limite, estimation et information confirmée.
- Script TTS NAS ajouté dans `audio-scripts-nl-30.md` et rapport de préparation dans `Audit/PREPARATION_ECOUTE_NL_30_V17.62.35.md`.
- Le MP3 n’est pas encore généré ; aucune question n’est ajoutée à la banque avant contrôle de l’enregistrement.
- Aucun exercice, audio existant, historique élève ou fichier de `assets/official/` n’est modifié.

## V17.62.34 — 13/12/2026

- Badges quantifiés : la progression chiffrée (nombre atteint / objectif et pourcentage) reste visible après déblocage, avec la date d’obtention si disponible.
- Les compteurs utilisent le nombre de résultats d’exercices enregistrés dans le profil ; les objectifs non quantifiés conservent leur affichage habituel.
- Aucun contenu pédagogique, exercice, audio ou donnée de progression n’est modifié.


- Intégration de l’écoute néerlandaise 29 « De schooltuin » avec quatre questions multi-informations et barèmes analytiques.
- Simulation d’audition étendue à 12 questions, 36 points et 45 minutes (écoutes 27 à 29).
- Affichage de la progression chiffrée des badges de traitement de questions (ex. 132/500 et pourcentage).
- Conservation des exercices et audios antérieurs, ainsi que de `assets/official/`.

## Nouveautés V17.62.32

- Préparation d’une troisième écoute néerlandaise originale (`nl-listening-29`) : conversation à trois autour d’un projet de jardin scolaire, avec changement de programme, contraintes horaires et décision encore à confirmer.
- Ajout du script détaillé `audio-scripts-nl-29.md` et de son entrée dans `audio-manifest-nl-long.json`, pour génération exclusivement via le TTS NAS du projet.
- Aucune nouvelle question n’est encore intégrée : le MP3 doit d’abord être généré puis contrôlé afin de garantir la concordance exacte entre l’audio, les questions et les réponses attendues.
- Les 46 activités néerlandaises existantes et les 28 MP3 néerlandais présents dans `assets/audio/` sont préservés.
- Rapport : `Audit/PREPARATION_ECOUTE_NL_29_V17.62.32.md`.

## Nouveautés V17.62.31

- Ajout d’une simulation ciblée de compréhension à l’audition néerlandaise : 8 questions fixes (Q39–Q46), les deux nouveaux audios, 24 points et 35 minutes indicatives.
- Les huit questions sont sélectionnées explicitement, dans l’ordre, et leurs barèmes analytiques de 3 points sont conservés.
- La simulation est distincte du format long néerlandais de 22 questions ; les réponses construites restent évaluées par grille.
- Rapport : `Audit/SIMULATION_AUDITION_NL_V17.62.31.md`.
- Les banques de questions et les fichiers audio ne sont pas modifiés.

## Nouveautés V17.62.30

- Intégration de deux nouveaux supports audio néerlandais fournis par Julien (`nl-listening-27.mp3` et `nl-listening-28.mp3`) dans `assets/audio/`.
- Ajout de huit questions de compréhension multi-informations (quatre par écoute), avec réponses attendues, explications et barèmes analytiques.
- Les 38 activités antérieures et les 26 anciens fichiers audio sont préservés.
- Rapport : `Audit/INTEGRATION_ECOUTES_NL_27_28_V17.62.30.md`.

## Nouveautés V17.62.29

- Audit transversal des 87 réponses construites en mathématiques : 74 grilles structurées valides, 3 absentes et 10 non conformes.
- Rapport détaillé ajouté dans `Audit/AUDIT_REPONSES_CONSTRUITES_MATHS_V17.62.29.md`.
- Aucune question, réponse attendue, grille existante, donnée ou progression n'a été modifiée. Les grilles officielles non conformes restent en saisie manuelle plutôt que d'être corrigées sans source.

- Correctif du contrôle des réponses construites en mathématiques comportant plusieurs résultats : le moteur reconnaît désormais les résultats finaux attendus lorsqu'ils sont écrits à la fin de lignes de calcul distinctes, même si l'élève a détaillé ses étapes.
- Le contrôle vérifie les résultats dans l'ordre et évite de confondre une valeur intermédiaire avec le résultat final. Les questions et leurs corrigés ne sont pas modifiés.
- Test de régression sur la réponse de l'épreuve CE1D 2025, Q4 : les deux résultats finaux `23/12` et `2` sont reconnus malgré les étapes de calcul présentes ; une réponse avec un résultat manquant ou faux reste refusée.
- Aucun contenu de banque, identifiant de question, barème, audio ou progression élève n'est modifié.

## Nouveautés V17.62.27
- Ajout d'un manifeste TTS dédié aux écoutes longues néerlandaises 27 et 28, avec deux interlocuteurs distincts et les chemins MP3 cibles.
- Ajout de `generate_nl_long_audio.py` : contrôle de santé et de disponibilité de la voix sur le NAS, attente des tâches, validation minimale du MP3 et conservation des fichiers déjà présents. Le remplacement nécessite explicitement `--force`.
- Les scripts et le générateur sont préparés, mais les MP3 ne sont pas générés dans cet environnement : le NAS privé n'est pas joignable depuis l'environnement de travail. Aucun audio n'est prétendu prêt ou intégré.
- Les 38 activités et les 26 MP3 NL existants sont conservés ; aucune question ni progression n'est modifiée.

## Nouveautés V17.62.26
- Préparation de deux scripts originaux d'écoutes longues néerlandaises à trois voix : sortie scolaire et activité au centre de jeunesse.
- Ajout des compétences visées, questions proposées, réponses attendues et barèmes indicatifs dans `Audit/PREPARATION_ECOUTES_LONGUES_NL_V17.62.26.md`.
- Les scripts sont prêts pour une génération audio avec le TTS NAS existant ; aucun MP3 n'a été généré ni intégré dans cette version. Les 38 activités actives et les 26 audios NL existants sont préservés.

## Nouveautés V17.62.25

- Néerlandais – compréhension à l’audition : ajout de trois activités (Q36 à Q38) ciblant l’intention du locuteur, la déduction d’une conséquence et la distinction entre ouverture des portes et début d’un événement.
- Chaque activité s’appuie sur un extrait audio néerlandais existant, avec consigne et correction explicative en français et barème analytique de 2 points.
- Ajout d’une méthode pour distinguer le sujet d’un message, son objectif, l’action attendue et les conséquences annoncées.
- Aucun fichier audio n’a été créé ou remplacé ; les 26 audios néerlandais sont conservés. Les questions précédentes restent inchangées.
- Rapport : `Audit/AUDIT_ECOUTE_NEERLANDAIS_INTENTION_V17.62.25.md`.

## Nouveautés V17.62.24

- Néerlandais – compréhension à l’audition : ajout de quatre activités originales (Q32 à Q35) construites à partir de quatre extraits audio néerlandais déjà présents dans la banque. Elles travaillent la distinction entre informations modifiées et inchangées, la chronologie, les dates limites et la sélection de plusieurs informations.
- Chaque nouvelle activité comporte une réponse de référence, une explication en français et un barème analytique de 2 à 4 points.
- Enrichissement de la méthode d’écoute : marqueurs d’opposition, échéances, chronologie et contrôle de complétude.
- Les 26 fichiers audio néerlandais existants sont conservés. Aucun nouvel audio n’a été généré.
- Les questions et données déjà présentes avant cette version sont conservées ; les nouvelles activités réutilisent des extraits audio existants.
- Rapport : `Audit/AUDIT_ECOUTE_NEERLANDAIS_V17.62.24.md`.

## Nouveautés V17.62.23

- Audit transversal des 337 réponses construites des quatre matières : Français 95, Sciences 84, Mathématiques 87, Néerlandais 71.
- Confirmation de 25 critères fractionnés en Français et 20 en Sciences ; toutes les sous-grilles contrôlées respectent le total de leur critère parent.
- Identification de 13 grilles historiques de Mathématiques non exploitables automatiquement (3 absentes et 10 mal structurées ou incohérentes) ; elles restent accessibles via l’estimation manuelle.
- Correctif : sauvegarde et restauration de la saisie manuelle des points dans les brouillons d’examens, y compris après interruption avant validation. Compatibilité conservée avec les anciens brouillons.
- Aucun énoncé, corrigé attendu, identifiant ou barème maximal de question n’a été modifié.
- Rapport : `Audit/AUDIT_TRANSVERSAL_BAREMES_QUATRE_MATIERES_V17.62.23.md`.

# V17.62.22 – Notation fractionnable des réponses construites en Français

- 25 critères de Français décomposés en 63 sous-critères pondérés.
- Couverture : dossier documentaire, interprétation de récits, synthèse, argumentation et productions écrites fonctionnelles.
- Conservation stricte des points maximaux des questions et des critères ; aucun énoncé ou corrigé attendu modifié.
- Aucun changement aux banques Mathématiques, Sciences ou Néerlandais.
- Rapport : `Audit/AUDIT_NOTATION_FRACTIONNABLE_FRANCAIS_V17.62.22.md`.

# V17.62.21 – Notation fractionnable des réponses construites

- 20 critères de Sciences explicitement décomposés en sous-éléments pondérés.
- Prise en charge des sous-critères dans les exercices et les examens chronométrés.
- Conservation des points maximaux et des sélections dans les brouillons.
- Aucun énoncé, corrigé attendu ou barème total modifié.
- Rapport : `Audit/AUDIT_NOTATION_FRACTIONNABLE_SCIENCES_V17.62.21.md`.

# V17.62.20 – Audit qualité des barèmes des réponses construites

- Audit des 179 réponses construites en Français et Sciences : 773 critères, 179 grilles dont le total correspond exactement au barème.
- Identification de 25 critères de Sciences qui annoncent explicitement un crédit partiel que l’interface à cases à cocher n’applique pas.
- Aucun énoncé, corrigé, identifiant, barème ou contenu de banque n’a été modifié.
- Rapport : `Audit/AUDIT_QUALITE_BAREMES_REPONSES_CONSTRUITES_V17.62.20.md`.

# V17.62.19 – Correction IA facultative et estimation provisoire locale

- Les réponses construites peuvent recevoir une estimation provisoire calculée localement à partir des critères cochés par l’élève.
- La validation de cette estimation déverrouille la progression sans appel à Supabase/OpenAI.
- Le commentaire IA devient facultatif et n’altère pas le score provisoire.
- Les résultats distinguent explicitement auto-évaluation provisoire et commentaire IA.
- Vérification de cohérence des barèmes avant tout calcul local.
- Aucun énoncé, corrigé, identifiant d’exercice ou contenu des banques n’a été modifié.

# V17.62.18 – Fiabilisation du chronométrage et de la reprise des examens

- Enregistrement d’une échéance absolue par bloc chronométré.
- À la reprise, le temps écoulé depuis la dernière sauvegarde est désormais déduit, même si l’élève n’a pas interagi juste avant de quitter la page.
- La pause entre les blocs reste hors chronomètre.
- Compatibilité avec les brouillons antérieurs et sauvegarde sur `pagehide` / changement de visibilité.
- Aucun exercice, identifiant, barème ou historique de progression modifié.

# V17.62.17 – Deuxième examen blanc Sciences à dossiers alternatifs

- Ajout de deux dossiers documentaires originaux : pollinisation et techniques de séparation des mélanges.
- Alternance automatique des deux paires de dossiers entre deux passations successives de l’examen blanc long Sciences.
- Conservation de la structure : 30 questions, 20 au bloc 1 et 10 au bloc 2, avec un dossier documentaire par bloc.
- Aucun exercice existant, identifiant historique, corrigé, barème ou progression n’a été modifié.
- Rapport : `Audit/AUDIT_EXAMEN_BLANC_SCIENCES_ALTERNATIF_V17.62.17.md`.

# V17.62.16 – Examen blanc Sciences structuré par dossiers

- L’examen long Sciences comprend systématiquement deux dossiers multi-documents distincts, répartis entre les deux blocs : isolation thermique (bloc 1) et qualité d’un ruisseau (bloc 2).
- Le générateur conserve un dossier déjà sélectionné et, sinon, remplace une question non rédigée du même chapitre et du même bloc. Le total reste de 30 questions.
- Les deux dossiers s’appuient sur les missions originales ajoutées en V17.62.15 ; aucune question historique n’est modifiée.
- Rapport : `Audit/AUDIT_EXAMEN_BLANC_SCIENCES_MULTI_DOSSIERS_V17.62.16.md`.

# V17.62.16 – Dossiers documentaires multi-documents en Sciences

- Ajout de deux missions originales multi-documents : qualité d’un ruisseau et comparaison de matériaux isolants.
- Chaque dossier combine trois documents, des données tabulaires, une analyse croisée, une conclusion argumentée et l’examen des limites du protocole.
- Le générateur des examens blancs Sciences privilégie désormais les missions explicitement balisées comme dossiers multi-documents et en intègre une par simulation.
- Les questions existantes, leurs identifiants, leurs corrigés et les progressions ne sont pas modifiés.
- Rapport : `Audit/AUDIT_DOSSIERS_DOCUMENTAIRES_SCIENCES_V17.62.16.md`.


## V17.94.0
- Sciences : correction pédagogique de l’analyse du protocole comparant l’éclairement de plants de haricot. Ajout des limites liées à la température et à l’absence de répétitions par niveau d’éclairement ; mise à jour de la réponse, de l’explication, de l’indice, de la remédiation et du barème.


## V17.94.0
- Audit ciblé de cohérence des données et résultats dans cinq exercices de sciences ; aucun défaut nécessitant une modification du contenu n'a été relevé. Rapport ajouté dans `Audit/`.


## V17.94.0
- Sciences : détail des crédits partiels dans trois barèmes écrits, sans modification des totaux ni des réponses attendues. Rapport dans `Audit/`.


## V17.94.0
- Sciences : précision des crédits partiels et correction d'un barème incohérent (7 points de critères pour une question sur 6). Rapport dans `Audit/`.

## V17.108.0 — Réparation audio FR/NL
- Les exercices d'écoute en français transmettent désormais leur fichier MP3 directement au lecteur, comme les exercices néerlandais.
- Le manifeste audio est résolu depuis l'emplacement réel du lecteur, et non depuis l'URL courante de la page.
- Les fichiers audio sont résolus depuis le même répertoire de base, y compris sur un hébergement GitHub Pages sous un sous-chemin.
- Les erreurs de chargement affichent un état explicite au lieu de laisser indéfiniment « Préparation de l'enregistrement… ».

## V17.108.0 — Correction transmission du fichier audio
- Le chemin MP3 transmis à `CE1DAudio.render()` est maintenant stocké dans `data-audio-file`.
- `initializeCard()` récupère ce chemin depuis `card.dataset.audioFile` avant de charger le MP3.
- Les erreurs d'initialisation sont interceptées et affichées au lieu de laisser le lecteur bloqué sur son état de préparation.

## V17.108.0 — Séparation des lecteurs audio FR/NL
- Le lecteur audio néerlandais est désormais conditionné à la matière `nl`.
- Les exercices de français ne reçoivent plus le second lecteur audio néerlandais.
- Aucun fichier MP3, manifeste ou contenu de question n'a été modifié.

## V17.108.0 — Complétude des filtres d’activités
- Ajout du niveau 4 « Inférence approfondie » au filtre de difficulté des activités.
- Ajout de la priorité « Complémentaire » au filtre de priorité CE1D.
- Les types d’exercice restent générés à partir des questions présentes dans chaque matière, y compris les deux types d’expression orale en néerlandais.

## V17.108.0 — Fiabilisation des corrections mathématiques
- Correction de la validation de la question officielle CE1D 2025, mathématiques, livret 2, Q9 : contrôle des effectifs et fréquences par métier, avec virgule décimale française et ordre des lignes variable.
- Ajout de la réponse de référence manquante pour la question officielle Q17b sur les priorités opératoires.
- Protection de l’affichage « Réponse attendue » : recours à une réponse acceptée ou à l’explication si le champ `answer` est absent.

## V17.108.0 — Correction du schéma de circuit électrique
- Correction du schéma de l’exercice de légendage : une seule pile à gauche, un interrupteur ouvert en haut, une lampe à droite et les fils de connexion.
- Les repères A à D correspondent désormais exactement aux composants demandés dans les choix et le corrigé.
- Aucun barème, aucune réponse attendue ni autre question n’a été modifié.

## V17.108.0 — Tolérance aux écritures numériques françaises
- Le parseur numérique ignore désormais les espaces de groupement des milliers (espace standard, insécable et insécable fine), sans supprimer les espaces entre la valeur et son unité.
- Ajout des conversions de volume entre cm³, dm³, m³ et litres (1 dm³ = 1 L).
- Les comparaisons restent limitées aux unités de même dimension ; aucune conversion de dimension différente n'est autorisée.


## V17.160.0 — Flèches à double pointe
- Ajout du réglage « Simple / Double » pour les flèches de l’éditeur de schémas.
- Le réglage s’applique aux nouvelles flèches et peut modifier une flèche sélectionnée.
- Conservation de la propriété dans les données du dessin et le contexte transmis à la correction IA.
- Export SVG/PNG compatible avec les deux pointes ; les anciennes flèches restent simples par défaut.
