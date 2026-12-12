# Audit des correctifs rapides — V15.5.0

Date : 06/12/2026  
Base de travail : archive Cap CE1D V15.4.0  
Source externe : `CE1D - Audit.pdf` (14 pages ; audit initialement effectué sur V12.9.0, avec un complément de comparaison 2025–2026 aux pages 10 à 14).

## Correctifs réalisés

### QCM
- Les propositions de type QCM et choix multiples sont mélangées à l'affichage, dans les entraînements et les examens blancs.
- L'index de réponse stocké reste celui de la banque d'origine ; le mélange ne modifie donc ni la bonne réponse, ni les réponses multiples, ni les corrigés.
- Les items dont les choix sont uniquement des lettres A–D, ou qui contiennent « Elles sont égales » / « Aucune de ces réponses », conservent leur ordre.
- QCM fractions `fractions-q003` : demande explicite d'une fraction irréductible ; le distracteur `6/9`, équivalent à `2/3`, est remplacé.
- QCM fractions `fractions-q007` : demande explicite du résultat irréductible ; la réponse attendue devient `2/5` et le distracteur `6/15` est remplacé.

### Réponses textuelles
- La normalisation accepte mieux les signes moins, les espaces, la ponctuation, les accents et les notations mathématiques usuelles.
- Les réponses alternatives déclarées dans `accepted` restent prioritaires.
- Pour les réponses textuelles explicatives ou les justifications, une tolérance lexicale conservatrice compare les notions centrales du modèle de réponse. Elle ne s'applique pas aux réponses courtes ou numériques.
- Cette tolérance est une règle locale et déterministe ; elle n'est pas présentée comme une validation sémantique parfaite par IA. Les productions écrites restent évaluées par leur grille et peuvent bénéficier de la correction IA.

### Examens interrompus
- Sauvegarde locale par profil : sélection d'examen, questions, ordre affiché des QCM, réponses, critères cochés, question courante et temps restant.
- Reprise proposée depuis la page Examens après rechargement ou retour ultérieur.
- Le chronomètre est suspendu pendant l'absence et reprend avec le temps restant enregistré.
- Avertissement `beforeunload` pendant un examen actif.
- Quitter un examen conserve le brouillon ; démarrer un nouvel examen demande confirmation avant de remplacer un brouillon existant.
- La fin normale d'un examen supprime le brouillon.

### PWA / service worker
- Enregistrement explicite de `service-worker.js` sur HTTPS.
- Cache versionné `cap-ce1d-2027-v15-5-0`.
- L'enregistrement ne s'effectue pas sur `file://` ou HTTP non sécurisé, conformément aux contraintes des service workers.

### Fonction Edge `correct-writing`
- CORS limité à l'origine exacte définie par `APP_ORIGIN` ; aucun wildcard.
- Quota journalier atomique par utilisateur (10 appels par défaut, configurable jusqu'à 50) via RPC PostgreSQL.
- Échec fermé si le service de quota est indisponible ; le texte n'est alors pas envoyé à OpenAI.
- Les critères sont identifiés par `criterion_id` stable ; la sortie du modèle est rattachée à l'identifiant reçu et les critères inconnus ou dupliqués sont écartés.
- La clé `SUPABASE_SERVICE_ROLE_KEY` est utilisée uniquement dans la fonction Edge et ne doit jamais être exposée au navigateur.

## Contrôles effectués

- Banque : 832 exercices, répartition 199 français / 255 mathématiques / 152 sciences / 226 néerlandais.
- 832 identifiants uniques.
- Deux consignes néerlandaises identiques sont signalées en avertissement (`Kies de juiste zin.` et `Wat betekent « morgen » ?`) ; elles ne bloquent pas la livraison et restent à vérifier éditorialement.
- 437 items QCM/choix multiples contrôlés.
- Aucun distracteur fractionnaire équivalent à la bonne réponse dans les QCM simples après correction.
- Simulation de 100 mélanges par item : distribution des positions de bonne réponse équilibrée par nombre d'options.
- Vérification des deux QCM corrigés dans la banque.
- `node --check` sur les trois blocs JavaScript intégrés à `index.html` : aucune erreur de syntaxe.
- Transpilation TypeScript de la fonction Edge : aucune erreur de syntaxe.
- Script `scripts/quality-check.py` : OK.
- Cohérence `VERSION.txt`, README, CHANGELOG, pied de page, manifeste et cache service worker : OK.

## Points nécessitant une action dans le projet Supabase

Le code Edge et la migration SQL sont livrés, mais ne peuvent pas être activés depuis l'archive seule :
1. Exécuter `supabase/migrations/20261206_correct_writing_quota.sql` dans le SQL Editor Supabase.
2. Définir `APP_ORIGIN` avec l'origine HTTPS exacte de l'application.
3. Définir `SUPABASE_SERVICE_ROLE_KEY` comme secret Edge (jamais côté client).
4. Vérifier `OPENAI_API_KEY`, conserver `OPENAI_MODEL=gpt-6-luna`, puis redéployer `correct-writing`.

Le contrôle dans un navigateur connecté au vrai projet Supabase et l'appel réel à OpenAI restent à effectuer après déploiement. L'audit externe n'ayant pas fourni dans ce fil les huit livrets complets, aucune correspondance officielle item par item n'est déclarée comme réalisée ici.

## Contrôle qualité pré-livraison

Lancer depuis la racine du projet :

```bash
python scripts/quality-check.py
```

Le script contrôle les volumes par matière, les identifiants, les indices de bonnes réponses, les doublons d'options, les équivalences fractionnaires qui rendent un QCM simple ambigu, la simulation des positions affichées et la cohérence des versions.

## État

Le Lot 1 est implémenté dans le code livré. L'activation de la sécurisation Edge dépend des opérations Supabase décrites ci-dessus. Aucun historique de progression n'a été réinitialisé.
