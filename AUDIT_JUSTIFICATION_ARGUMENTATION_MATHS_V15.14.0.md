# Audit ciblé — justification et argumentation en mathématiques — V15.14.0

Date : 6 décembre 2026
Base : Cap-CE1D V15.13.0.
Référence : guide officiel de correction CE1D Mathématiques 2026, tableau « Compétences évaluées » et ventilation des points par item (page 7).

## 1. Constat

La banque V15.13.0 comportait 28 points de justification/argumentation sur 441 points (6,3 %), contre 14/130 (10,8 %) dans le guide 2026. La lacune était donc nette. La revue a aussi distingué les consignes qui demandent réellement une justification de celles qui demandent seulement d’écrire des calculs ou de vérifier un résultat : ces dernières ne doivent pas automatiquement recevoir des points de justification.

## 2. Ajouts V15.14.0

Quatre réponses construites originales de 2 points ont été ajoutées, une par domaine :

| Identifiant | Domaine | Compétence de justification |
|---|---|---|
| math-nombres-justif-001 | Nombres | Démontrer qu’un multiple de 6 est multiple de 3 |
| math-geometrie-justif-001 | Solides et figures | Distinguer rectangle et carré à l’aide d’un contre-exemple |
| math-grandeurs-justif-001 | Grandeurs | Expliquer l’effet de deux variations successives en pourcentage |
| math-donnees-justif-001 | Traitement de données | Réfuter une conclusion à partir d’effectifs |

Chaque question est de type `written`, possède un barème critérié de 2 points et un profil entièrement affecté à la justification/argumentation. Elle passe donc par le parcours d’analyse IA obligatoire déjà en place ; l’auto-évaluation informative ne rapporte aucun point.

## 3. Règle de classification renforcée

Le format technique (`choice`, `text`, `written`, etc.) ne détermine pas la nature de la tâche. Une question ne reçoit des points de justification que si la consigne demande explicitement une explication, une preuve, un argument, une interprétation étayée ou un contre-exemple. Une simple demande de calculs dans l’ordre ou de résultat vérifié ne suffit pas à elle seule.

## 4. Limites et validation

Après ajout, le profil global de la banque passe de 28 à 36 points de justification/argumentation sur 449 points, soit 8,0 % (contre 10,8 % dans le guide 2026). La simulation de 1 000 examens produit 9,50 % de points de justification en moyenne. La banque et le générateur se rapprochent donc de la référence, sans l’atteindre encore.

La cartographie initiale de V15.13.0 reste une classification pédagogique de travail : les profils automatisés ne remplacent pas une validation enseignante de chaque item. Les quatre nouveaux exercices ont des réponses attendues et des critères explicités ; ils doivent encore être relus dans le contexte de progression réellement suivi en classe.

## 5. Contrôles

Le script `scripts/audit-math-task-profile.py` vérifie la présence des quatre composantes, l’absence de valeurs négatives et l’égalité entre somme du profil et barème. `scripts/quality-check.py` vérifie aussi l’existence des quatre nouveaux exercices, leur type `written`, leur barème et la cohérence de leur grille IA. La validation de la fonction IA dans un navigateur réel et avec Supabase/OpenAI n’est pas incluse dans les contrôles statiques.
