# Audit — Validation humaine des compétences (V10.34.0)

## Périmètre

Les compétences suivantes ne peuvent pas être déclarées maîtrisées sur la seule base de résultats d’exercices :

- Français : production écrite (`fr:redaction`).
- Néerlandais : production écrite (`nl:schrijven-a2`).
- Néerlandais : expression orale (`nl:spreken`) et interaction orale (`nl:interactie`), déjà soumises à vérification humaine.

## Règles fonctionnelles

1. Le calcul du score candidat reste inchangé : dernières tentatives, seuil personnalisé et minimum de tentatives.
2. Le bouton de validation n’est proposé que si la compétence atteint les critères configurés.
3. La validation parent transforme alors la compétence en « Validée par un adulte ».
4. Toute tentative enregistrée après la validation rend celle-ci obsolète et impose une nouvelle vérification si le seuil est de nouveau atteint.
5. Le parent peut retirer une validation.
6. Les validations sont enregistrées dans `humanValidations`, propriété du document JSON de progression existant, indexée par `matiere:chapitre`.
7. La fusion cloud conserve l’enregistrement dont `updatedAt` est le plus récent.

## Compatibilité et limites

- Aucune migration SQL et aucun changement du schéma Supabase.
- Aucune suppression ni réinitialisation de progression.
- Les données historiques restent compatibles : l’absence de `humanValidations` équivaut à aucune validation humaine.
- La validation est attribuée au profil parent actif ; l’application ne collecte pas de signature ni d’identité juridique du validateur.
- L’application demeure en environnement de test.
