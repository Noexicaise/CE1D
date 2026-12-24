# Audit ciblé des supports documentaires en Sciences — V17.85.0

## Périmètre

Relecture ciblée des exercices qui annoncent explicitement un schéma, un circuit ou une représentation à l’échelle, à partir de la banque Sciences intégrée à la V17.84.0.

## Constat et décision

| Identifiant | Support observé | Décision |
|---|---|---|
| `sci-mission-circuit-001` | Le texte renvoyait à un schéma simplifié et à des observations ; le support décrivait les deux défauts en texte et donnait un tableau des matériaux. | Ajout de deux schémas SVG : interrupteur ouvert et fil de retour débranché. |
| `sci-mission-force-echelle-001` | Le support donne la force, la direction, le sens, l’échelle et le point d’application. L’élève doit précisément construire/décrire le vecteur. | Pas d’image ajoutée : le tracé constitue la tâche demandée et les données nécessaires sont présentes. |
| `vivant-var07` | Le réseau alimentaire est déjà dessiné dans le texte de la question (SVG intégré). | Aucun changement. |
| `matiere-q012` | La courbe de chauffage est déjà présente dans le texte de la question (SVG intégré). | Aucun changement. |

## Modification V17.85.0

Dans `sci-mission-circuit-001`, le document textuel « Schéma décrit » a été remplacé par deux représentations visuelles des circuits. Le tableau cuivre/aluminium/plastique/bois sec est conservé.

Les schémas représentent uniquement les défauts déjà décrits dans le support et le corrigé :
1. interrupteur ouvert ;
2. fil de retour débranché de la borne de la pile.

## Éléments laissés inchangés

- Énoncé, corrigé, explication, barème, critères, indices et remédiation.
- Liens vers les ressources officielles et leur qualification de ressources d’approfondissement.
- Aucun fichier audio, aucune donnée élève, aucun examen blanc et aucune règle de sélection.

## Contrôles effectués

- Identifiant `sci-mission-circuit-001` trouvé une seule fois dans la liste des questions Sciences.
- Présence d’un SVG accessible (`role="img"` et `aria-label`) dans `supportHtml`.
- Objet `DATA` complet reparsé avec succès en JSON.
- Cache du service worker renouvelé et version déclarée synchronisée.
- Archive finale contrôlée CRC.

## Limites

Contrôle statique uniquement. Aucun test de rendu réel dans Safari iOS/iPadOS ou sur appareil mobile n’a été exécuté.
