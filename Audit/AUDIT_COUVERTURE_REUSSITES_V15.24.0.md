# Audit transversal — Couverture des réussites par compétence — V15.24.0

## 1. Périmètre

Analyse des 858 questions de la banque V15.23.0, réparties dans 35 chapitres et quatre matières.

## 2. Constat

Le suivi détaillé des réussites par compétence n'était activé que :
- en mathématiques : tous les chapitres ;
- en français : lecture, écoute, rédaction, organisation, vocabulaire et conjugaison ;
- en sciences : démarche, vivant, matière, énergie et corps ;
- en néerlandais : lecture A2 uniquement.

Les autres chapitres disposaient d'un suivi plus global au niveau du chapitre. Le résultat était donc une couverture inégale des réussites par compétence entre matières, sans justification pédagogique explicite dans le code.

## 3. Correction

V15.24.0 active le suivi par compétence pour chaque chapitre existant des quatre matières. Le système construit les compétences à partir des `competencyId` et libellés présents dans les questions du chapitre.

Aucun nouvel identifiant de compétence n'est inventé. Quand une section possède un seul identifiant global, le suivi reste global à cette compétence ; la modification ne crée pas artificiellement plusieurs sous-compétences.

## 4. Limites observées dans la banque

- Certaines compétences ne sont représentées que par une ou deux questions. Une réussite sur un petit échantillon doit être interprétée avec prudence.
- Quelques identifiants regroupent des libellés proches mais non identiques selon les questions. L'interface utilise le premier libellé rencontré pour nommer la compétence ; les identifiants restent inchangés.
- Les chapitres de néerlandais ont souvent une compétence globale par chapitre, alors que plusieurs chapitres de mathématiques sont plus finement découpés.
- Cet audit ne valide pas la conformité des libellés aux référentiels officiels. Il vérifie la cohérence interne de la banque et du mécanisme de suivi.

## 5. Règles conservées

- Calcul du taux par points obtenus / points possibles.
- Pondération des trois tentatives les plus récentes.
- Seuils configurables de 75 % ou 85 %.
- Minimum de deux ou trois tentatives selon le réglage.
- Validation humaine lorsqu'elle est requise.
- Distinction entre progression pédagogique et certification officielle.

## 6. Vérifications

Les contrôles de cette version portent sur la syntaxe JavaScript, la cohérence des versions, la structure de la banque, l'activation du suivi pour chaque chapitre et l'intégrité de l'archive. Ils ne remplacent pas un test complet dans un navigateur ni un test réel des services OpenAI et Supabase.
