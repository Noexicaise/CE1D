> **Document historique :** cette migration Gemini a été remplacée en V15.2.0 par l’intégration OpenAI. Ne pas appliquer ses étapes de configuration ; suivre `SUPABASE_SETUP.md`.

# V10.19.2 — Migration de la correction IA vers Gemini

## Changements
- `correct-writing` appelle Google Gemini `generateContent` côté serveur.
- Réponse JSON structurée selon le même contrat consommé par l’interface.
- Authentification Supabase conservée ; validation de longueur et plafonds conservés.
- Erreurs fournisseur journalisées sans texte de production ni secret.
- L’interface avertit explicitement que l’offre gratuite peut utiliser les contenus pour améliorer les produits Google et que certains échanges peuvent être examinés ; confirmation demandée avant chaque envoi.

## Configuration requise
- Secret Supabase `GEMINI_API_KEY`.
- Secret optionnel `GEMINI_MODEL` (défaut `gemini-3.8-flash`).
- Déploiement : `supabase functions deploy correct-writing`.

## Confidentialité et limites
Le niveau gratuit Gemini API n’offre pas les mêmes garanties de traitement que le niveau payant. Ne pas transmettre de données personnelles ou sensibles. Pour des élèves mineurs, obtenir l’accord approprié et vérifier les règles de l’établissement et les obligations applicables. L’offre gratuite a des quotas et Google peut modifier les conditions.

## Hors périmètre
Aucun changement SQL, aucune migration, aucun changement de schéma et aucune remise à zéro de données. Le secret `OPENAI_API_KEY` n’est plus lu par cette version.
