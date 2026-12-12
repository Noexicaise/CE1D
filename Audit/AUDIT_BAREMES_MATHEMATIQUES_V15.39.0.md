# Audit approfondi des barèmes de mathématiques — V15.39.0

## Périmètre et méthode
Lecture des 44 questions de mathématiques à réponse construite et de leurs 156 critères. Les constats ci-dessous reposent sur le libellé de la question, la réponse attendue et le barème. Les contrôles automatisés vérifient la cohérence structurelle ; ils ne remplacent pas une validation par un enseignant.

## Résultats structurels
- 44 questions / 156 critères.
- Les points des critères correspondent au total annoncé pour chacune des 44 questions.
- Aucun critère manquant dans ce sous-ensemble.
- 26 questions portent explicitement `practice-only`. Les 18 autres n'ont pas de marqueur `examEligibility` dans leur taxonomie ; cela ne suffit pas à démontrer leur admissibilité à un examen blanc. Le filtre du générateur et les contraintes de livret doivent rester la source de décision.
- Les questions de cette banque couvrent calcul, algèbre, géométrie, grandeurs, fractions, données et probabilités.

## Corrections précises apportées

### 1. Rapport et partage proportionnel — `math-proportion-multi-001`
**Avant :** « Vérification de la somme et/ou du rapport ».
Cette formulation permettait de valider le critère en vérifiant seulement que les volumes totalisent 2,2 L, sans vérifier le dosage demandé.
**Après :** le critère demande les deux contrôles : somme de 2,2 L et rapport sirop/eau de 3/8 (0,6/1,6).
**Effet :** le point porte désormais sur la conservation du dosage, pas uniquement sur le volume total.

### 2. Interprétation statistique — `math-donnees-multi-001`
**Avant :** « Interprétation claire des résultats ».
Le terme « claire » ne définissait pas les éléments attendus.
**Après :** le critère nomme les deux interprétations à restituer : 1,8 livre en moyenne par élève et 65 % des 20 élèves ont lu au moins deux livres.
**Effet :** le point est ancré dans les résultats précis et leur contexte.

## Points de vigilance conservés pour une prochaine passe
- Certains critères réunissent plusieurs éléments sous un seul point (par exemple calcul + unité, ou résultat + justification). Leur découpage doit être décidé en fonction de l'intention pédagogique et du barème officiel, pas automatiquement.
- Les expressions « ou », « et », « cohérent », « pertinent » et « correctement » ne sont pas forcément problématiques : le contexte de la question et la réponse attendue peut les rendre suffisamment précis. La grille CSV fournit les libellés complets pour arbitrage.
- Les méthodes équivalentes doivent être reconnues lorsque le raisonnement est mathématiquement valide, même si les étapes ne reprennent pas exactement le corrigé.
- Une erreur initiale ne doit pas entraîner une double pénalité : les étapes suivantes correctement conduites à partir d'une valeur erronée peuvent conserver leurs points de méthode, sauf si le critère évalue précisément la valeur exacte.
- Les unités doivent être exigées lorsqu'elles sont pertinentes et demandées ; elles ne doivent pas être pénalisées deux fois si elles sont déjà évaluées dans un critère distinct.
- Les résultats seuls ne doivent pas recevoir les points explicitement consacrés à une démarche ou à une justification.

## Calculatrice et admissibilité aux examens
L'audit des barèmes ne modifie pas les règles d'utilisation de la calculatrice par livret. Les questions identifiées `practice-only` restent exclues des examens blancs. Pour les questions sans marqueur explicite, l'absence de ce marqueur ne vaut pas validation pédagogique ni autorisation automatique : la sélection reste soumise aux filtres du générateur et aux contraintes des livrets (premier livret sans calculatrice, autres livrets selon configuration).

## Validation technique
Les audits de structure des barèmes, du contrat IA, de la langue et des plafonds de notation sont rejoués dans cette version. Aucune API OpenAI ou Supabase n'est appelée. Aucun test de navigateur, E2E ou correction réelle par modèle n'est effectué.

## Conclusion
Deux imprécisions ont été corrigées sans changer les points des questions ni les réponses attendues. Les autres critères à plusieurs composantes sont conservés lorsqu'un changement aurait nécessité un arbitrage pédagogique. La matrice CSV permet de poursuivre cet arbitrage critère par critère.
