# Audit — Bilan intelligent des examens blancs V17.30.0

## Périmètre

Ajout dans « Mes progrès » d'une lecture comparative des deux dernières simulations terminées, sans modifier les examens enregistrés ni le schéma Supabase.

## Fonctionnement

- Compare le pourcentage global des deux derniers examens datés disponibles.
- Compare une matière uniquement lorsque les deux examens comportent un résultat exploitable pour cette matière.
- Calcule les écarts en points de pourcentage (et non en pourcentage relatif).
- Affiche un message neutre lorsque les données sont insuffisantes ou stables.
- Oriente vers la matière présentant la baisse la plus marquée parmi les matières comparables.
- Ne présente pas une tendance sur deux examens comme une prédiction ou une preuve de maîtrise.

## Limites

- Les matières absentes d'un examen ne sont pas comparées.
- Les examens de formats différents peuvent ne pas être strictement comparables ; le tableau indique uniquement une évolution descriptive.
- Le bilan n'infère pas de compétence précise à partir d'un score global.
- Les essais réels dans navigateur, les flux Supabase multi-profils et le correcteur IA restent à effectuer.

## Contrôles

À effectuer avant déploiement : syntaxe JavaScript, intégrité ZIP, parcours élève avec zéro/un/deux examens, examen avec matières manquantes, affichage mobile, vérification que l'historique reste inchangé.
