# Audit des barèmes et réponses construites — V16.51.0

## Périmètre et méthode

Audit statique du JSON pédagogique embarqué dans `index.html`, sur les quatre matières. Les questions `written` sont contrôlées pour la présence d’une grille ; pour chaque grille, le contrôle vérifie que chaque critère possède un libellé non vide et un nombre de points strictement positif, et que la somme des points des critères correspond au total annoncé pour la question.

## Résultats

| Matière | Questions `written` | Grilles contrôlées | Critères contrôlés |
|---|---:|---:|---:|
| Français | 36 | 36 | 172 |
| Mathématiques | 48 | 48 | 173 |
| Sciences | 55 | 55 | 234 |
| Néerlandais | 68 | 68 | 194 |

**Résultat :** aucune somme de grille incohérente détectée ; aucune question `written` sans grille. Les 55 questions rédigées de sciences possèdent une grille dont le total correspond au barème annoncé. Les cinq critères de `environnement-var12` totalisent bien 6 points (2 + 1 + 1 + 1 + 1) : il s’agit de cinq critères, et non de cinq points.

## Réponses courtes hors grille

Les sciences comportent aussi 14 questions de type `text` sans grille. Elles sont traitées comme des réponses courtes à correspondance avec la réponse attendue ou les variantes `accepted`, et non comme des productions rédigées évaluées par IA. Parmi elles, `energie-q015` vaut 2 points et demande une valeur numérique seule ; son traitement est exact par variantes textuelles, sans crédit partiel ni tolérance numérique. Ce choix est à garder à l’esprit lors d’une future harmonisation des réponses numériques.

## Garde-fou ajouté

Avant toute transmission d’une réponse en mode `rubric` à la fonction de correction IA, le client vérifie désormais :
- qu’une grille existe ;
- que chaque critère a un libellé et un nombre de points strictement positif ;
- que la somme des points des critères est égale au total de la question.

En cas d’incohérence, la transmission est bloquée et aucun score n’est attribué par cette tentative. Ce contrôle est une protection côté client ; il ne remplace pas une validation dans la fonction Supabase `correct-writing`, dont le code serveur n’est pas inclus dans cette archive.

## Limites

- Audit statique des contenus et du code client uniquement.
- Aucun appel à OpenAI, aucune exécution réelle de `correct-writing`, aucun test Supabase, navigateur ou E2E.
- L’acceptation de formulations scientifiquement équivalentes, les crédits partiels et la pertinence disciplinaire des réponses restent à valider par un enseignant ; l’égalité des totaux ne suffit pas à démontrer la qualité d’une grille.
- Aucun score historique, profil, progression, contenu de question ou paramètre RLS n’a été modifié.

## Fichiers

- `MATRICE_BAREMES_REPONSES_CONSTRUITES_V16.51.0.csv` : détail des grilles contrôlées.
