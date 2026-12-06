# Audit du générateur de mathématiques et de l’évaluation IA — V15.12.0

Date : 6 décembre 2026  
Base de travail : Cap-CE1D V15.11.0, corrigée en V15.12.0.  
Références officielles utilisées : guides de correction CE1D Mathématiques 2025 et 2026, en particulier la répartition des Socles/domaines et les modalités des trois livrets. Les guides attribuent 53/130 points à Nombres, 39/130 à Solides et figures, 18/130 à Grandeurs et 20/130 au Traitement de données. Les livrets durent 15, 85 et 100 minutes ; le premier est sans calculatrice, porte sur Nombres et représente au maximum 15 % des points.

## 1. Défaut découvert dans le parcours d’examen

Dans le mode examen, les questions `written` étaient encore notées à partir des cases cochées par l’élève. La correction IA était facultative et n’était pas utilisée dans le résultat. Cela contredisait le changement de règle adopté en V15.9.0 pour les exercices du parcours normal.

Correctif V15.12.0 :
- la grille d’auto-évaluation reste visible, mais n’attribue aucun point ;
- une analyse IA réussie est nécessaire pour passer à la question suivante ;
- le score IA est plafonné au barème de la question et utilisé dans le résultat ;
- modifier la réponse après l’analyse invalide le score et impose une nouvelle analyse ;
- le score IA est conservé dans le brouillon local de l’examen ;
- la question et la réponse sont capturées au début de l’appel : une réponse tardive ne peut pas être attribuée à une autre question ni à une réponse modifiée ;
- si Supabase/OpenAI est indisponible, la question reste non validée et ne reçoit aucun point.

La fonction de correction IA reste protégée par l’authentification parent et la clé OpenAI reste côté serveur. Les tests de cette version n’incluent pas un appel réel à Supabase/OpenAI.

## 2. Rectification du classement des fractions

La taxonomie de 22 questions du chapitre Fractions indiquait `taxonomy.socleDomain = Nombres`, alors que les guides officiels de correction 2025 et 2026 classent les fractions dans le domaine « Grandeurs », compétence G2 (« Opérer, fractionner »). Les champs historiques `soclesDomain` indiquaient déjà « Les grandeurs » : le champ récent et prioritaire avait donc inversé la classification.

Les 22 questions ont été reclassées en `Grandeurs`. Les autres domaines directs ont été conservés. Le classement du générateur repose désormais sur cette taxonomie corrigée.

### Couverture de la banque après rectification

| Domaine | Questions | Points dans la banque | Part des points de la banque | Part officielle 2025–2026 |
|---|---:|---:|---:|---:|
| Nombres | 73 | 119 | 27,0 % | 40,8 % |
| Solides et figures | 80 | 145 | 32,9 % | 30,0 % |
| Grandeurs | 48 | 79 | 17,9 % | 13,8 % |
| Traitement de données | 57 | 98 | 22,2 % | 15,4 % |
| **Total** | **258** | **441** | **100 %** | **100 %** |

Ces pourcentages décrivent les points disponibles dans la banque, pas la répartition d’un examen officiel. La banque reste sous-dotée en Nombres et sur-dotée en Traitement de données par rapport au poids officiel.

## 3. Livret 1 : calcul rédigé et domaines admissibles

Ajout d’une question originale de 2 points : « Calcule sans calculatrice : 48 ÷ 6 + 3 × 5. Écris les étapes de ton calcul et donne le résultat. » Le corrigé attendu est 23 ; le barème distingue l’application des priorités opératoires et l’addition finale.

Le générateur impose cette question au livret 1, puis sélectionne quatre autres questions dans les chapitres `nombres` et `calcul`, tous rattachés au domaine Nombres. Le livret comporte donc cinq questions, n’autorise pas la calculatrice et reste sous le plafond de 15 % des points de l’examen. Ce choix répond également à la recommandation de l’audit transversal de prévoir un calcul avec étapes dans le livret 1.

## 4. Correction de la pondération et diversité des modèles

La sélection pondérée soustrayait deux fois les points initiaux du livret 1 dans le calcul du déficit de chaque domaine. Les cibles sont maintenant exprimées comme des totaux de points par domaine et comparées directement aux points déjà sélectionnés.

Un identifiant de modèle de consigne est calculé en normalisant la consigne (minuscules, accents, nombres et ponctuation). Le générateur pénalise la répétition d’un même modèle dans l’examen, sans exclure définitivement un modèle si le pool ne permet pas de compléter les 41 questions.

### Simulation de 1 000 examens

| Contrôle | Résultat |
|---|---:|
| Examens complets | 1 000 / 1 000 |
| Répartition des questions | 5 + 16 + 20, dans 1 000 / 1 000 |
| Livret 1 réservé à Nombres / chapitres Nombres et Calcul | 1 000 / 1 000 |
| Calcul rédigé obligatoire présent | 1 000 / 1 000 |
| Part des points du livret 1 | moyenne 9,26 % ; minimum observé 8,00 % ; maximum observé 11,32 % |
| Examens avec répétition d’un même modèle de consigne | 0 / 1 000 |

Répartition agrégée des points des 41 questions sur les 1 000 examens simulés :

| Domaine | Générateur simulé | Cible officielle |
|---|---:|---:|
| Nombres | 41,31 % | 40,8 % |
| Solides et figures | 28,97 % | 30,0 % |
| Grandeurs | 14,16 % | 13,8 % |
| Traitement de données | 15,57 % | 15,4 % |

Les écarts restants sont liés aux valeurs discrètes des barèmes et aux exercices disponibles. Le générateur est proche des proportions officielles, sans prétendre reproduire exactement un barème de 130 points.

## 5. Limite pédagogique à traiter dans le prochain audit

Le guide officiel 2026 répartit les points par nature de tâche : ressources 75/130 (57,7 %), tâches simples 27/130 (20,7 %), tâches complexes 14/130 (10,8 %), justification/argumentation 14/130 (10,8 %). La banque de l’application possède des types techniques (`choice`, `numeric`, `text`, `written`, `table`, `multi`, `construction`), mais ces types ne correspondent pas automatiquement aux catégories officielles. Il serait incorrect de présenter une proportion QCM comme équivalente à une proportion de tâches de ressources.

La prochaine étape devra donc auditer les 258 questions mathématiques et leur attribuer, lorsque c’est justifié, une catégorie officielle de tâche (ressource, tâche simple, tâche complexe, justification/argumentation), puis utiliser cette information pour contrôler la sélection de l’examen. Il faudra également vérifier visuellement les graphiques et schémas associés aux questions retenues, car un audit textuel ne suffit pas à valider leur lisibilité.

## 6. Contrôles techniques exécutés

- Contrôle qualité de la banque : 835 questions, 258 mathématiques, 439 QCM contrôlés, identifiants uniques ; deux consignes identiques globales signalées en avertissement non bloquant.
- Simulation du générateur : 1 000 examens, invariants de structure et de domaine vérifiés.
- Syntaxe JavaScript des scripts intégrés : vérification Node.js.
- Cohérence de `VERSION.txt`, pied de page, manifeste et cache service worker : contrôlée.
- Intégrité de l’archive ZIP : contrôlée.

Non effectué : test navigateur complet, test réel de l’authentification parent, appel réel à la fonction Edge Supabase et appel réel à OpenAI.
