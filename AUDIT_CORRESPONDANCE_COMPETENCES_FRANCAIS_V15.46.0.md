# Audit de correspondance des compétences de français — V15.46.0

## Périmètre et méthode

Analyse locale de la banque de français de Cap-CE1D 2027, version V15.45.0, sans appel à l'API OpenAI ni à Supabase. L'inventaire porte sur **199 questions**, **8 chapitres** et **25 identifiants de compétence**.

Le croisement utilise les domaines et formulations fonctionnelles documentés par la Fédération Wallonie-Bruxelles : lecture, écoute et écriture, avec notamment le prélèvement d'informations explicites, l'inférence, le sens global, les unités lexicales, la cohérence et la situation de communication. La page officielle des archives confirme que les sessions récentes mettent à disposition questionnaires, portefeuilles de documents, tâches d'écoute et guides de correction (2022–2026 et années antérieures). Les formulations détaillées de Socles citées dans les anciens documents officiels constituent un repère de correspondance, pas une preuve que chaque libellé interne soit une compétence officielle autonome.

## Résultats quantitatifs

- Questions inventoriées : **199**
- Identifiants de compétence : **25**
- Compétences isolées (1 question) : **0**
- Compétences à faible couverture (4 questions ou moins) : **4**
- Compétences non cartographiées : **0**

Aucune compétence n'est singleton. Les groupes de 4 questions ne sont pas automatiquement déficients : ils demandent toutefois une vigilance sur la variété des tâches et sur la consolidation des acquis. Le seuil de réussite par compétence introduit en V15.44.0 exige par ailleurs plusieurs questions distinctes avant de déclarer une maîtrise.

## Inventaire par chapitre

| Chapitre | Questions | Compétences |
|---|---:|---:|
| Comprendre un récit et un dossier documentaire | 35 | 5 |
| Grammaire, classes et fonctions | 23 | 1 |
| Conjugaison, accords et système des temps | 23 | 3 |
| Orthographe grammaticale, lexicale et ponctuation | 23 | 1 |
| Produire un texte : raconter, informer et argumenter | 35 | 5 |
| Compréhension à l’écoute | 30 | 4 |
| Organisation et cohérence des textes | 15 | 3 |
| Vocabulaire, lexique et intention des textes | 15 | 3 |

## Constats pédagogiques

1. **Lecture (35 questions)** : cinq compétences couvrent prélèvement explicite, inférence, justification, cohérence narrative et croisement documentaire. La couverture est équilibrée en volume, mais la qualité réelle dépend de la diversité des supports et du degré d'inférence exigé.
2. **Écoute (30 questions)** : le prélèvement explicite domine (15/30). Les trois autres groupes sont de 5 questions chacun. Il faudra vérifier dans un audit de contenu que les tâches ne se réduisent pas à repérer des détails et incluent bien compréhension globale, inférences et reformulation.
3. **Production écrite (35 questions)** : cinq compétences distinguent adaptation à la situation, élaboration des idées, organisation, cohésion et révision. Cette séparation est cohérente avec les dimensions décrites dans les guides officiels historiques.
4. **Grammaire (23 questions) et orthographe (23 questions)** : chaque chapitre utilise un identifiant unique. Les libellés de compétence varient à l'intérieur de ces groupes (analyse grammaticale / grammaire et syntaxe ; orthographe grammaticale / orthographe et lexique). C'est le principal défaut de granularité repéré : la taxonomie de suivi masque les sous-domaines. Une refonte d'identifiants doit être précédée d'un contrôle des questions et des réussites historiques ; aucun renommage automatique n'est appliqué ici.
5. **Organisation des textes** recoupe partiellement la cohésion en production écrite et la cohérence en lecture. Ce recouvrement est acceptable si la compétence est évaluée en compréhension ou en production selon la tâche, mais les tableaux de réussite doivent éviter de présenter ces compétences comme parfaitement indépendantes.
6. **Vocabulaire** distingue sens en contexte, formation des mots et intention/registre. Ce découpage est utile ; les deux derniers sont des correspondances fonctionnelles plutôt que des intitulés officiels autonomes.

## Décisions de cette version

- Aucune question, réponse attendue, explication, rubrique de correction, pondération ou valeur de points n'a été modifiée.
- Aucun identifiant de compétence n'a été fusionné : les groupes de français sont déjà suffisamment peuplés pour éviter les singletons, et les rapprochements possibles entre lecture, organisation et écriture risqueraient d'effacer la distinction entre compréhension et production.
- La correspondance officielle est qualifiée de **fonctionnelle** lorsqu'elle ne reprend pas exactement une formulation officielle.
- Les compétences grammaticales et orthographiques restent signalées comme trop larges pour une analyse fine des réussites. Une évolution devra préserver les identifiants historiques ou prévoir une migration contrôlée des résultats.

## Limites

La page officielle consultée donne accès aux questionnaires et guides 2026, 2025, 2024, 2023 et 2022, mais le présent audit n'a pas extrait chaque PDF de ces cinq sessions. La comparaison annuelle détaillée des consignes et barèmes reste donc à réaliser. Le document officiel historique de 2013 sert ici uniquement à expliciter les familles de processus (lecture, écoute, écriture) et ne remplace pas les consignes 2027. Les référentiels du tronc commun du primaire ne sont pas substitués aux attendus CE1D du secondaire.

## Contrôles techniques

- Extraction et comptage réalisés sur le JSON embarqué dans `index.html`.
- Vérification de couverture de la table de correspondance : tous les identifiants rencontrés sont cartographiés.
- Aucune requête OpenAI, Supabase ou autre service distant effectuée.
- Aucun test navigateur ou E2E réalisé dans le cadre de cet audit.
