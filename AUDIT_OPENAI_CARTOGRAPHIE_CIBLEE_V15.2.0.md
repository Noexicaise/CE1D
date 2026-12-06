# Audit V15.2.0 — Migration OpenAI et cartographie éditoriale ciblée

Date : 06/12/2026

## 1. Migration du fournisseur IA

La fonction Edge `correct-writing` utilise désormais l’API OpenAI Responses (`/v1/responses`) avec une sortie `json_schema` stricte. Le modèle par défaut est `gpt-4.1-mini`, surchargeable via `OPENAI_MODEL`. La clé `OPENAI_API_KEY` reste dans les secrets Supabase et n’est jamais envoyée au navigateur. La validation de la session parent via Supabase est conservée. `store: false` est transmis à l’API.

Les champs de retour sont compatibles avec l’interface existante : appréciation générale, points forts, améliorations, prochaine étape, score indicatif, commentaires par critère et corrections ciblées. Les points sont bornés côté serveur au maximum global et aux maxima de critères.

La migration de code ne déploie pas la fonction dans le projet Supabase de l’utilisateur. Le propriétaire doit configurer le secret `OPENAI_API_KEY`, puis redéployer `correct-writing`. Après validation, l’ancien secret `GEMINI_API_KEY` peut être supprimé.

## 2. Information de confidentialité

L’interface identifie OpenAI comme fournisseur et Supabase comme relais serveur sécurisé. Elle indique que les données API ne sont pas utilisées par défaut pour entraîner les modèles et que des journaux de contrôle des abus peuvent être conservés jusqu’à 30 jours dans le cadre standard. Elle rappelle l’interdiction de transmettre des données personnelles et le caractère facultatif et indicatif du retour. Les garanties de rétention dépendent des paramètres et accords applicables au compte API.

## 3. Cartographie manuelle question par question

Les correspondances explicites sont ajoutées pour :

| Chapitre | Nombre de questions | Logique de ciblage |
|---|---:|---|
| Mathématiques — Calcul numérique et priorités | 24 | Relatifs, multiplication/division, décimaux, priorités et puissances |
| Mathématiques — Fractions | 22 | Lecture, équivalences, simplification, comparaison, opérations |
| Néerlandais — Compréhension à l’audition | 30 | Préparation, sens général, détails, réponses précises, indices sonores |
| Néerlandais — Interaction | 30 | Entrer en conversation, répondre, questionner, réagir, clôturer |
| **Total** | **106** | Correspondances explicites indexées par question |

Ces 106 correspondances remplacent le ciblage automatique pour ces chapitres. Les autres chapitres conservent les règles V15.1.0. Les index sont validés contre les sections réellement présentes.

## 4. Contrôles et limites

- 832 questions conservées.
- Aucune consigne, réponse attendue ou grille de points modifiée.
- Les quatre tableaux de correspondance ont exactement la longueur du nombre de questions de leur chapitre.
- Chaque index de section est un entier compris dans la plage des sections de cours.
- Les scripts JavaScript intégrés et la fonction Edge sont contrôlés statiquement.
- Aucun test de bout en bout avec Supabase/OpenAI n’a été réalisé dans l’environnement de préparation ; le déploiement et le test authentifié restent nécessaires.

## 5. Sources techniques

- OpenAI Responses API et sortie `json_schema` : https://developers.openai.com/api/reference/resources/responses/methods/create
- Structured Outputs : https://developers.openai.com/api/docs/guides/structured-outputs
- Traitement des données API : https://developers.openai.com/api/docs/guides/your-data
