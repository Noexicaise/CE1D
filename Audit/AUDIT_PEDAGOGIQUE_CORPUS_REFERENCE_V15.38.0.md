# Pré-audit pédagogique des annotations de correction IA — V15.38.0

## Bilan
Les 14 cas ont été relus par rapport au libellé exact des critères de leurs questions sources. Le pré-audit distingue :
- 7 cas **conformes** ;
- 4 cas **conformes sous réserve** ;
- 3 cas **à arbitrer**.

Ces statuts sont un contrôle interne de cohérence, pas une validation par un enseignant ni une étude de fidélité du modèle IA.

## Corrections apportées
Trois propositions ont été rendues plus prudentes :
- PGCD, une seule quantité calculée : le critère source exige les deux quantités. La demi-note non prévue est remplacée par 0/1 dans l'attente d'un éventuel barème de fractionnement.
- PGCD, résultats seuls : les critères demandent explicitement l'identification, le calcul du PGCD et le calcul/vérification des quantités. La proposition passe à 0/3 en lecture stricte ; l'acceptation des résultats seuls doit être arbitrée.
- Compréhension écrite de Mila : un seul indice est relié à l'interprétation ; le critère de lien parle des indices au pluriel. La proposition passe à 0 pour ce critère, sous réserve d'arbitrage.

## Points positifs confirmés
- Les méthodes alternatives en mathématiques ne sont pas pénalisées lorsqu'elles démontrent le même savoir.
- La proposition de protocole scientifique par sondes numériques répond aux critères de comparaison, de répétition et de conclusion prudente.
- Les notes de compréhension orale en néerlandais sont évaluées en français, conformément à la consigne de la question.
- Les réponses partielles ne reçoivent pas de points pour des éléments absents.

## Fichiers
- `fixtures/ai-grading-reference-cases-v15.38.0.json` : 14 cas, points proposés et justifications.
- `validation/grille-validation-humaine-correction-IA-v15.38.0.csv` : revue par critère.
- `validation/audit-pedagogique-cas-reference-v15.38.0.csv` : synthèse par cas.
- `validation/GRILLE-VALIDATION-HUMAINE-V15.38.0.md` : guide de validation.

## Limites
Les réponses fictives et leur barème proposé n'ont pas été soumis à un panel d'enseignants. Le test ne mesure pas la justesse réelle de l'IA et ne valide pas les notes produites en situation. Aucun appel API OpenAI/Supabase, aucune correction en production, aucun test navigateur ou E2E n'a été exécuté.
