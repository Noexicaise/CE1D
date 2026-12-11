# Audit du suivi des savoir-faire Sciences — V17.25.0

- Questions Sciences dans la banque : **197**.
- Identifiants de compétences distincts avec métadonnées : **34**.
- Les résultats d’examens sont agrégés par identifiant de compétence et pondérés par les points possibles.
- Le tableau parent distingue la disponibilité dans la banque de l’exposition réelle dans les examens.
- Une compétence absente des examens n’est pas interprétée comme non maîtrisée.
- Les examens déjà enregistrés conservent leur structure historique ; les nouvelles propriétés sont ajoutées aux détails des examens terminés avec V17.25.0.

## Limites

- Les compétences reflètent les métadonnées pédagogiques actuellement présentes dans la banque. Elles ne constituent pas une attribution officielle item par item du référentiel C1–C17.
- Le tableau analyse les examens blancs Sciences terminés. Les entraînements par chapitre restent consultables dans le suivi habituel des compétences.
- Les réponses construites corrigées par IA conservent leur caractère indicatif.
- Aucun test navigateur, test Supabase, test du correcteur IA ou déploiement distant n’a été effectué.

## Fichiers

- `index.html` : enregistrement enrichi et rapport parent Sciences.
- `MATRICE_SUIVI_COMPETENCES_SCIENCES_V17.25.0.csv` : inventaire des compétences déclarées et du volume de questions par compétence.
- `VERSION.txt`, `README.md`, `CHANGELOG.md` : version synchronisée.
