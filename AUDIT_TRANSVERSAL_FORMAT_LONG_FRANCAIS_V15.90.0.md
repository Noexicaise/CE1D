# Audit transversal du format long de français — V15.90.0

## Périmètre
Audit statique du générateur de l’examen blanc français de 40 questions et des banques de questions qui alimentent sa sélection. Il ne s’agit pas d’une reproduction certifiée d’une session officielle.

## Répartition confirmée par le générateur
- Bloc 1 (20 questions) : 10 questions d’écoute, 6 questions d’un récit de fiction, 4 questions de lecture générale.
- Bloc 2 (20 questions) : 6 questions d’un dossier documentaire (dont les deux tâches de vérification et de sélection de source), 4 questions de langue, 1 tâche longue de rédaction et 9 questions d’entraînement à la rédaction.
- Les deux blocs disposent chacun de 100 minutes ; la pause entre les blocs n’est pas comptabilisée.
- Les réponses de type `written` restent soumises à l’analyse IA obligatoire avant validation.

## Analyse des banques de questions
| Banque | Questions disponibles | Niveau 1 | Niveau 2 | Niveau 3 | Réponses rédigées (`type=written`) |
|---|---:|---:|---:|---:|---:|
| ecoute | 30 | 5 | 17 | 8 | 3 |
| lecture | 35 | 8 | 17 | 10 | 1 |
| organisation | 15 | 5 | 9 | 1 | 2 |
| vocabulaire | 15 | 5 | 6 | 4 | 1 |
| redaction | 38 | 7 | 15 | 16 | 17 |

La banque de rédaction contient 21 questions non rédigées et 17 questions de type `written`. Le générateur peut donc sélectionner 9 exercices non rédigés et une tâche longue parmi les questions rédigées, sans épuiser la banque.

## Points de vigilance pédagogiques
1. La sélection est aléatoire : la difficulté globale d’une session varie d’une passation à l’autre. Les niveaux 1, 2 et 3 sont disponibles dans les banques, mais le générateur ne garantit pas une progression strictement croissante question après question.
2. Le bloc 2 est dense : 20 questions en 100 minutes, dont un dossier multi-documents et une production écrite. Le temps réellement nécessaire dépend du rythme de lecture et de rédaction de l’élève.
3. Les 9 exercices non rédigés de la partie rédaction sont des tâches préparatoires ou ciblées ; ils ne remplacent pas la tâche longue.
4. Les deux tâches documentaires de vérification et de sélection de source sont imposées dans chaque dossier sélectionné. Les autres questions du dossier varient.
5. Les 100 minutes par bloc sont un choix de simulation de l’application et ne sont pas présentées ici comme un minutage officiel certifié.

## Conclusion
Le format est structurellement équilibré en deux blocs de 20 questions et couvre écoute, fiction, lecture, dossier documentaire, langue et écriture. La principale limite restante est la variabilité de difficulté due au tirage aléatoire. Une amélioration pertinente serait de garantir une composition minimale par niveau de difficulté et une vérification automatique des temps de lecture/rédaction, sans modifier les contenus ni les barèmes avant validation pédagogique.

## Contrôles automatisés
- OK — 40 questions structurelles\n- OK — bloc1 20 questions
- OK — bloc2 20 questions
- OK — taches documentaires obligatoires\n- OK — correction ia obligatoire\n- OK — pause et second bloc 100min\n- OK — ecoute audio masque en examen\n- OK — histoire recent examen\n
Banque de récits : 14 identifiants de questions fiction détectés. Banque de dossiers : 16 identifiants de questions documentaires détectés.

Limites : audit statique ; aucun navigateur, session authentifiée, appel OpenAI, Supabase ou test E2E n’a été exécuté.
