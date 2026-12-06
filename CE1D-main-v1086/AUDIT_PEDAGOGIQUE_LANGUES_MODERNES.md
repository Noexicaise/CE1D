# Audit pédagogique — Langues modernes (néerlandais) · V10.18.0

## Corpus documentaire exploité

- Épreuve néerlandais 2026 : questionnaire écrit Livret 1 et Livret 2 (`2026_CE1D_LM_NL_quest.pdf`).
- Dossier d’expression orale 2026 : huit fiches élèves et leurs situations de communication (`2026_CE1D_LM_expr_orale.pdf`).
- Pistes audio néerlandaises 2024, 2025 et 2026, utilisées pour comprendre les formats et les thèmes ; les fichiers officiels ne sont pas copiés dans l’application.
- Questionnaires néerlandais 2023, 2024 et 2025.
- Guides de correction 2024 et 2025, notamment les critères d’évaluation des productions écrites et orales.

**Limites du corpus :** aucun document de langues modernes 2022 n’était présent dans les fichiers fournis ; le guide de correction 2023 et le guide de correction 2026 n’étaient pas disponibles. Le questionnaire 2023 est une référence complémentaire, sans barème officiel extrapolé. Les épreuves et tâches de l’application sont originales et ne reproduisent pas les livrets officiels.

## Attendus officiels retenus

Le guide de correction 2025 situe l’épreuve au niveau **A2-**. La phrase simple est la structure de référence. Les cinq compétences sont la compréhension à l’audition, la compréhension à la lecture, l’expression écrite, l’expression orale en interaction et l’expression orale sans interaction. Le barème global annoncé est de 30 points pour l’oral, 30 pour l’audition, 20 pour l’écrit et 20 pour la lecture (100 points au total).

Le guide 2025 décrit une partie écrite en deux blocs : 100 minutes pour audition et lecture, puis 50 minutes pour l’expression écrite, avec deux textes d’environ 60 mots chacun. L’oral est individuel : 10 minutes de préparation, puis 5 minutes de prestation comprenant une présentation sans interaction et une conversation simulée. Le dossier oral 2026 propose huit contextes familiers ; la tâche sans interaction demande plusieurs informations distinctes, tandis que l’interaction demande de répondre et de poser des questions.

## Banque intégrée

- **10 chapitres, 226 activités**.
- Répartition : 87 QCM (38.5 %), 50 réponses construites, 68 productions rédigées avec barème critérié et 21 associations.
- Les chapitres initiaux de présent, vocabulaire et construction de phrase sont conservés ; 15 anciens QCM ont été convertis en réponses courtes.
- Nouveaux modules : audition (30), lecture fonctionnelle (36), écriture (30), expression orale continue (25) et interaction (30).
- Les productions écrites sont auto-évaluées à l’aide de critères visibles ; elles ne sont pas automatiquement notées par simple comparaison de texte.

## Entraînement à l’audition

Trente scripts originaux sont lus par la synthèse vocale du navigateur en langue `nl-NL`. L’élève peut écouter deux fois avant de déverrouiller la transcription. La disponibilité d’une voix néerlandaise dépend du navigateur et du système. Ce dispositif est une aide d’entraînement, pas une piste audio officielle ni une reproduction de l’accent ou des conditions exactes de l’épreuve.

## Préparation à l’oral

Les modules « Spreken » et « Interactie » reprennent des situations familières et des thèmes observés dans le dossier 2026 : achats, objet perdu, activités, fête, invitation, journée sans écran, logement et voyage scolaire. L’élève prépare une réponse puis doit la prononcer à voix haute. **L’application ne capte pas la voix, ne reconnaît pas la parole et ne note pas la prononciation** ; l’évaluation orale demeure un entraînement guidé.

## Examen blanc écrit

Le format long comprend 22 activités originales : 10 d’audition, 10 de lecture et 2 productions écrites d’au moins 60 mots. Il suit une organisation en deux blocs de 100 et 50 minutes, avec pause non chronométrée. L’oral est préparé à part. Les points sont ceux des activités tirées au sort ; ils ne reproduisent pas les pondérations ou le barème officiel. Les pools d’audition (30), lecture (36) et écriture longue (6) permettent d’éviter les identifiants des deux examens précédents.

## Correction IA des productions

La fonction Edge `correct-writing` est fournie dans `supabase/functions/correct-writing/index.ts`. Depuis V10.19.2, elle utilise l’API Gemini, prend en charge `language: "fr"` et `language: "nl"`, évalue le néerlandais au niveau A2- et formule le retour en français. Elle vérifie la session Supabase côté serveur, conserve la clé `GEMINI_API_KEY` dans les secrets et utilise une sortie structurée. La demande n’est envoyée qu’après avertissement et confirmation explicite. Sur le niveau gratuit, Google peut utiliser les contenus pour améliorer ses produits ; ne pas transmettre de données personnelles. Le score reste indicatif et doit être vérifié.

Le déploiement de la fonction mise à jour et le secret `GEMINI_API_KEY` sont nécessaires. Sans eux, les grilles d’auto-évaluation restent disponibles. Aucun changement de schéma SQL n’est requis.

## Contrôles de cohérence

- 10 chapitres, 226 questions, identifiants de taxonomie uniques.
- Tous les formats utilisés sont pris en charge par le moteur de questions.
- Tous les barèmes des productions rédigées totalisent exactement le nombre de points annoncé.
- Les cinq compétences sont représentées explicitement.
- Aucune piste audio officielle n’est distribuée dans l’archive.
