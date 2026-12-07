# Audit qualité de la banque d’exercices de mathématiques — V16.4.0

## Périmètre

- 9 chapitres et 285 exercices examinés dans la banque intégrée à `index.html`.
- Contrôles automatisés : présence des consignes et explications, niveaux de difficulté, cohérence des index de réponses QCM, structure des réponses multiples et absence de propositions dupliquées.
- Répartition des formats : choice : 123, construction : 10, justification : 5, multi : 10, numeric : 44, table : 17, text : 30, written : 46.
- Les contenus de questions, réponses, barèmes et compétences sont conservés à l’identique dans cette version.

## Résultats des contrôles structurels

- **285/285** exercices possèdent une consigne, une explication et une difficulté comprise entre 1 et 3.
- **0** index de réponse QCM hors limites ou réponse multiple mal structurée.
- **0** série de propositions strictement dupliquées détectée.
- Les exercices multi-réponses utilisent bien une liste d’index ; les exercices numériques/tableaux peuvent légitimement utiliser des listes de valeurs. Le contrôle tient compte du type d’exercice pour éviter de les confondre.

## Points de vigilance pédagogiques identifiés

### 1. Indices et remédiations trop génériques

- 108 exercices utilisent encore l’indice générique « Repère les données utiles et applique la méthode du cours. »
- 108 exercices utilisent encore la remédiation générique « Reprends la méthode expliquée dans le cours, puis refais un exercice du même type. »
- Ces formulations ne sont pas erronées, mais elles n’aident pas suffisamment l’élève à identifier l’étape précise à revoir. Une prochaine passe devra les contextualiser par notion et erreur probable, sans dévoiler la réponse.

### 2. Usage de la calculatrice

- La banque ne porte pas encore de consigne structurée « calculatrice autorisée / non nécessaire / recommandée » au niveau de chaque exercice.
- Il ne faut donc pas laisser l’élève deviner la règle. Une passe dédiée devra distinguer calcul mental, calcul écrit et calculatrice, en tenant compte du type de tâche et des consignes officielles disponibles.
- Aucun exercice n’a été modifié sur la seule base d’une supposition concernant l’autorisation de la calculatrice.

### 3. Difficulté et progression

- Les niveaux 1, 2 et 3 existent dans les neuf chapitres. Le présent contrôle vérifie leur domaine de valeurs, mais ne prétend pas certifier la justesse pédagogique de chaque niveau.
- La calibration fine devra comparer la charge de lecture, le nombre d’étapes, l’autonomie attendue et le degré de transfert, pas uniquement la longueur du calcul.

### 4. Alignement théorie–exercices

- Chaque chapitre dispose de sections de théorie, d’exemples/méthodes et d’une vérification formative.
- Le présent contrôle confirme la présence de ces structures, mais une validation sémantique exercice par exercice reste nécessaire pour garantir que chaque question est préparée par une explication explicite.

## Limites de preuve

- Les contrôles automatisés ne prouvent pas à eux seuls l’exactitude mathématique de chaque solution.
- Aucun test E2E navigateur, rendu mobile, impression, intégration OpenAI ou connexion Supabase n’a été exécuté dans cette passe.
- Les documents officiels disponibles dans l’environnement de travail sont les épreuves de français 2022–2026 ; ils ne permettent pas une confrontation item par item avec les livrets officiels de mathématiques. Les pondérations temporelles déjà établies (2026 prioritaire, 2022 moins pondéré) restent inchangées.

## Décision de cette version

Cette version ajoute un audit reproductible et documente les chantiers qualitatifs sans réécrire arbitrairement les 285 exercices. Les défis Pythagore et espérance restent balisés comme approfondissements, et la comparaison tarifaire par tableau de V16.3.0 est conservée. Aucun profil, progrès, score, examen, module de correction IA, configuration Supabase ou politique RLS n’a été modifié.

## Script de contrôle

Exécuter depuis la racine du projet :

```bash
python3 scripts/audit-maths-exercises-v16.4.0.py
```
