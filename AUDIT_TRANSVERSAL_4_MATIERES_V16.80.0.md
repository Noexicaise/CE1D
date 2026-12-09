# Audit transversal des quatre matières — V16.79.0

## Périmètre
Analyse statique de la banque pédagogique intégrée : couverture par matière, diversité des formats, niveaux de difficulté, présence des aides pédagogiques et cohérence des métadonnées. Cette analyse ne remplace pas une confrontation documentaire aux Socles et aux épreuves officielles, qui ne sont pas fournis dans cette archive.

## Répartition et qualité des données

| Matière | Chapitres | Questions | Formats | Difficulté 1 / 2 / 3 | Consignes manquantes | Remédiations manquantes | Sections de leçon manquantes |
|---|---:|---:|---|---|---:|---:|---:|
| Français | 8 | 211 | choice: 168, text: 7, written: 36 | 54 / 102 / 55 | 3 | 3 | 0 |
| Mathématiques | 9 | 285 | choice: 123, numeric: 44, multi: 10, text: 33, written: 48, table: 17, construction: 10 | 66 / 155 / 64 | 0 | 0 | 0 |
| Sciences | 8 | 182 | choice: 77, construction: 2, multi: 10, written: 57, ordering: 6, text: 13, matching: 14, numeric: 1, table: 2 | 53 / 73 / 56 | 0 | 0 | 0 |
| Néerlandais | 10 | 226 | text: 50, choice: 87, written: 68, matching: 21 | 79 / 138 / 9 | 0 | 0 | 0 |

## Constats transversaux
- La banque contient 904 questions réparties dans 35 chapitres : 211 en français, 285 en mathématiques, 182 en sciences et 226 en néerlandais.
- Les quatre matières disposent de sections de leçon structurées dans tous les chapitres de cette archive.
- Les formats sont plus diversifiés en mathématiques et en sciences ; le français et le néerlandais reposent davantage sur les formats à choix et les réponses construites. Cette différence est descriptive et ne prouve pas, à elle seule, un déséquilibre pédagogique.
- Les distributions de difficulté sont distinctes : le néerlandais comporte très peu de niveau 3 par rapport aux autres matières. Ce point mérite une revue pédagogique dédiée avant toute augmentation automatique de difficulté.
- Les métadonnées de compétence de mathématiques utilisent deux granularités : `competencyId` décrit parfois une compétence de chapitre, tandis que `taxonomy.competency` précise la compétence évaluée par l’item. Ces identifiants différents ne doivent pas être fusionnés sans examiner la table de correspondance et le moteur de suivi.

## Correction effectuée en V16.79.0
- Remplacement de 19 indices génériques en sciences par des aides contextualisées à la question : démarche expérimentale, vivant, matière, énergie et corps humain.
- Aucun énoncé, choix, réponse attendue, barème ou identifiant de question n’a été modifié.

## Points à approfondir
- **Néerlandais :** les consignes des questions ont été traduites en français en V16.77.0. Les huit fragments de consignes néerlandaises hérités dans les champs d’aide/remédiation ont été corrigés en V16.80.0. Les mots et phrases cibles restent en néerlandais lorsqu’ils sont l’objet de l’exercice.
- **Indices néerlandais :** le balayage a repéré huit occurrences héritées dans les champs d’aide/remédiation ; elles ont été examinées et reformulées en français en V16.80.0.
- **Sciences :** les 19 indices génériques identifiés ont été personnalisés. Les remédiations ont été conservées lorsqu’elles étaient déjà présentes.
- **Mathématiques :** la différence de granularité entre compétence de chapitre et compétence d’item demande une matrice de correspondance avant de conclure à une anomalie.
- **Conformité officielle :** sans les fichiers Socles et les questionnaires/consignes CE1D 2022–2026 dans l’espace de travail, aucune conclusion de conformité officielle ne peut être tirée de cette seule archive.

## Limites des vérifications
- Contrôle statique du contenu JSON et des scripts JavaScript ; aucun scénario réel n’a été exécuté dans un navigateur.
- Pas de test de login, Supabase, progression synchronisée, correction IA, audio, microphone, impression ou fonctionnement mobile.
- Les répartitions et constats décrivent la version intégrée ; ils ne constituent pas une validation externe des compétences ni des barèmes.

## Correctif complémentaire V16.80.0
- Reformulation en français des huit indices/remédiations néerlandais qui répétaient encore les anciennes consignes après la traduction des prompts.
- Les exemples linguistiques néerlandais indispensables à l’apprentissage restent conservés.
