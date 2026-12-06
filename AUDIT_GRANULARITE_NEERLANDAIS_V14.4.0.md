# Audit de granularité des réussites en néerlandais – V14.4.0

## Périmètre et méthode

Audit des 226 exercices des 10 chapitres de néerlandais de la banque intégrée à Cap-CE1D. L'analyse porte sur les objectifs réels des questions, leurs consignes, les types de réponse et les exigences d'évaluation. Le type technique d'une question ne suffit pas à définir une compétence.

## Inventaire

| Chapitre | Exercices | Types dominants | Décision |
|---|---:|---|---|
| Werkwoorden in de tegenwoordige tijd (`present`) | 15 | 12 QCM, 3 réponses construites | Global |
| Woordenschat – dagelijks leven (`woordenschat`) | 15 | 12 QCM, 3 réponses construites | Global |
| Zinsbouw en ontkenning (`zinsbouw`) | 15 | 12 QCM, 3 réponses construites | Global |
| Tekstbegrip (`lezen`) | 15 | 12 QCM, 3 réponses construites | Global |
| Schrijven – phrases et documents simples (`schrijven`) | 15 | 12 QCM, 3 réponses construites | Global |
| Luisteren (`luisteren`) | 30 | 15 réponses rédigées, 10 réponses courtes, 5 QCM | Global |
| Lezen A2 (`lezen-a2`) | 36 | 16 associations, 15 réponses courtes, 5 QCM | **2 compétences** |
| Schrijven A2 (`schrijven-a2`) | 30 | 20 productions écrites, 5 réponses courtes, 5 QCM | Global |
| Spreken (`spreken`) | 25 | 20 réponses construites, 5 QCM | Global |
| Interactie (`interactie`) | 30 | 13 jeux de rôle, 5 associations, 7 QCM, 5 réponses courtes | Global |

## Décision de granularité

### Chapitre `lezen-a2` : suivi détaillé activé

Les 36 exercices présentent deux ensembles suffisamment représentés et pédagogiquement distinguables :

1. **Comprendre des documents et prélever les informations** – 15 exercices.
   - Compréhension de messages, annonces, courriels et textes brefs.
   - Repérage d'informations explicites : dates, heures, lieux, prix, consignes et changements.
2. **Comprendre le vocabulaire et les repères fonctionnels** – 21 exercices.
   - Sens des mots et expressions.
   - Repères temporels et quantités.
   - Connecteurs, types de documents, directions, lieux, commerces, panneaux et mots interrogatifs.

Chaque groupe comporte au moins 15 exercices. Les deux compétences sont distinctes sans être artificiellement fragmentées en micro-catégories.

Les questions conservent leur identifiant source de chapitre dans `competencySourceId`. Les nouveaux résultats d'entraînement sont enregistrés avec les deux nouveaux `competencyId`.

### Neuf autres chapitres : suivi global conservé

- **Présent, vocabulaire, construction de phrase et lecture initiale (15 questions chacun)** : les banques sont trop courtes et les sous-thèmes ne disposent pas tous d'un nombre suffisant d'items pour une maîtrise indépendante fiable. Le chapitre du présent est déjà centré sur une compétence grammaticale unique.
- **Écoute (30 questions)** : les questions alternent stratégies d'écoute, repérage d'informations pratiques et réponses longues. Une séparation fondée uniquement sur la longueur de réponse confondrait la forme de l'exercice avec la compétence évaluée. Les supports utilisent des textes/scripts intégrés ; ce suivi ne prouve pas à lui seul une compétence d'écoute sur un enregistrement audio natif.
- **Schrijven A2 (30 questions)** : les tâches de production sont variées (invitation, récit, courriel, demande, commentaire), mais la maîtrise de la production écrite doit être appréciée transversalement par la qualité linguistique, la pertinence et l'organisation. Les cinq questions de langue/stratégie ne constituent pas une compétence séparée suffisamment équilibrée. Le chapitre conserve la validation humaine obligatoire.
- **Spreken (25 questions)** : les tâches demandent de parler à voix haute, mais une réponse saisie dans l'application ne permet pas de mesurer la prononciation et la fluidité. La validation humaine reste nécessaire ; aucune réussite orale détaillée n'est inférée de la seule réponse textuelle.
- **Interactie (30 questions)** : les jeux de rôle couvrent des situations variées, mais une interaction réelle dépend de l'écoute et de la réaction à un interlocuteur. Des réponses préparées ou écrites ne permettent pas de mesurer séparément cette capacité. Validation humaine maintenue.

## Règles de calcul inchangées

- Les examens blancs restent exclus du calcul des réussites.
- Les trois dernières tentatives d'entraînement contenant réellement la compétence sont prises en compte, avec pondération 1, 2, 3.
- Les seuils de 75 % / 85 % et les minima de 2 / 3 tentatives restent configurables au niveau du chapitre et s'appliquent aux deux compétences.
- Le chapitre `lezen-a2` n'est confirmé que lorsque ses deux compétences sont confirmées.
- Les anciennes tentatives au niveau `nl_lezen-a2` sont conservées mais ne sont pas redistribuées artificiellement entre les deux nouvelles compétences. Les prochaines tentatives alimentent le suivi détaillé.
- Aucun profil, progrès, badge ou donnée Supabase n'a été supprimé.

## Vérifications techniques

Contrôles prévus sur cette livraison : intégrité du JSON pédagogique, conservation des 226 exercices de néerlandais et des 832 exercices au total, présence des deux groupes (15 et 21 questions), cohérence des identifiants de compétence, syntaxe JavaScript intégrée et intégrité de l'archive ZIP.

Aucun test navigateur complet ni test réel de synchronisation Supabase n'est revendiqué.
