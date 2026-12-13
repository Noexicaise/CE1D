# Audit – Chronométrage et reprise des examens – V17.62.18

## Défaut identifié

Les brouillons d'examen stockaient le temps restant au moment de la dernière interaction. Si l'élève quittait l'application puis revenait plus tard, la valeur sauvegardée n'avait pas diminué pendant l'interruption. La reprise pouvait donc restituer du temps déjà écoulé.

## Correctif

- Chaque brouillon enregistre maintenant `deadlineAt`, l'échéance absolue du bloc courant.
- À la reprise, le chronomètre repart de cette échéance, et non du dernier `remainingMs` enregistré.
- Les anciens brouillons (format `version: 1`) restent lisibles : leur échéance est reconstruite avec `savedAt + remainingMs`.
- Un brouillon en pause entre les blocs conserve `atBreak: true` et n'a pas d'échéance active ; la pause reste hors chronomètre.
- Sauvegarde supplémentaire lors de `pagehide` et du changement de visibilité, en plus des événements `input`, `change`, `click` et `beforeunload` déjà présents.

## Périmètre préservé

Aucun exercice, identifiant, corrigé, barème ou historique de progression n'a été modifié. Seuls le mécanisme de sauvegarde/reprise, la documentation de version et la clé de cache ont changé.

## Vérifications

Les tests automatisés du mécanisme de brouillon vérifient :
1. la sauvegarde d'une échéance absolue ;
2. la déduction du temps écoulé pendant une interruption ;
3. la compatibilité avec un brouillon antérieur sans `deadlineAt` ;
4. la conservation d'une pause hors chronomètre.

Les contrôles syntaxiques JavaScript, le service worker et l'intégrité de l'archive sont également vérifiés.

## Limites

Pas de test réel sur navigateur mobile/desktop, pas de test Supabase/OpenAI en production et pas de déploiement GitHub. Les événements `pagehide`/`visibilitychange` améliorent la persistance, mais la garantie principale repose sur l'échéance absolue.
