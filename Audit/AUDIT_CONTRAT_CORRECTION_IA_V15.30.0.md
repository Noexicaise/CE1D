# Audit du contrat de correction IA — V15.30.0

## Défaut constaté

Le parcours d'entraînement appelait `correct-writing` avec le corrigé attendu (`expectedAnswer`) et l'explication pédagogique (`explanation`). Le parcours d'examen long utilisait un appel direct différent qui ne transmettait pas ces deux champs. Le backend les intègre pourtant explicitement dans le contexte envoyé au modèle.

En conséquence, dans les examens blancs, le modèle recevait la consigne, la réponse de l'élève et le barème, mais pas la référence de correction ni l'explication qui permet d'interpréter la démarche attendue et les réponses alternatives.

## Correction

L'appel des examens blancs transmet maintenant :
- `mode: rubric` ;
- la consigne et la réponse de l'élève ;
- la grille et le maximum de points ;
- la matière et la langue (`nl` pour le néerlandais, `fr` pour les autres matières) ;
- le corrigé attendu (`q.answer`) ;
- l'explication pédagogique (`q.explanation`).

Le parcours d'examen suit ainsi le même contrat fonctionnel que le parcours d'entraînement.

## Vérifications automatisées

Le nouveau script `scripts/written-ai-contract-audit.py` vérifie :
- les champs requis de l'appel direct des examens blancs ;
- la transmission du corrigé, de l'explication et de la langue dans le parcours d'entraînement ;
- la consommation des champs et les garde-fous de plafonnement dans la fonction Supabase ;
- l'unicité des identifiants de critères, y compris ceux générés à partir de leur libellé.

Résultat : **175 questions à réponse construite examinées, 0 anomalie**.

L'audit structurel des barèmes précédent reste applicable : **175 réponses construites et 626 critères**, sans anomalie de total, de description ou de valeur négative.

## Limites

Il s'agit de contrôles statiques et de scripts locaux. Aucun appel réel à OpenAI, aucune session Supabase réelle et aucun test navigateur n'ont été exécutés. La qualité sémantique des notes attribuées (réponses partielles, alternatives valides, raisonnements erronés mais proches) devra être testée avec un jeu de réponses étalon sur une instance de test connectée.
