# Audit – Schémas scientifiques manipulables – V17.61.9

## Objet
Ajouter un support de compréhension active des schémas scientifiques, en complément des théories illustrées, fiches A4, ateliers pratiques et laboratoire interactif.

## Contenu livré
Nouveau fichier `schemas-manipulables-sciences.html`, autonome et sans dépendance externe :
- Circuit électrique simple : boucle fermée, générateur, fils conducteurs, lampe et effet d'une coupure.
- Cycle de l'eau : évaporation, condensation, précipitations, ruissellement et infiltration.
- Réseau alimentaire : lecture du sens des flèches et différence entre chaîne et réseau.
- Appareil respiratoire : trajet de l'air, poumons, alvéoles et échanges gazeux.

Chaque partie comprend un schéma SVG accessible avec texte alternatif, une courte explication, deux questions de compréhension et une rétroaction immédiate. Un score local à la page est affiché et peut être réinitialisé.

## Précautions scientifiques et pédagogiques
- Les schémas sont volontairement simplifiés et signalés comme tels dans le pied de page.
- Les flèches du réseau alimentaire vont de l'organisme consommé vers le consommateur.
- Le modèle respiratoire présente les échanges gazeux au niveau des alvéoles : le dioxygène diffuse vers le sang et le dioxyde de carbone en sens inverse.
- Le cycle de l'eau distingue évaporation, condensation et précipitations.
- Le circuit électrique représente une boucle fermée ; une coupure ouvre le circuit.

## Intégration
- Accès ajouté au bandeau de ressources de chaque leçon Sciences dans `index.html`.
- Ressource ajoutée au cache du service worker.
- Cache versionné `cap-ce1d-2027-v17-61-9`.
- `VERSION.txt`, `README.md`, `CHANGELOG.md`, manifeste et pieds de page actualisés.

## Préservation des données
Aucune donnée d'exercice, identifiant, réponse de référence, explication, barème ou progression élève n'a été volontairement modifiée. Les changements apportés à `index.html` sont limités au texte du bandeau de ressources et aux numéros de version des pieds de page.

## Contrôles effectués
- Syntaxe des six scripts inline de `index.html` : OK.
- Syntaxe JavaScript de la nouvelle page : OK.
- Manifeste JSON : OK, version 17.61.9.
- Présence de la nouvelle ressource dans le service worker : OK.
- Présence de l'accès depuis le bandeau Sciences : OK.
- Intégrité de l'archive ZIP : vérifiée.

## Limites
- Pas de test navigateur réel ni de test mobile automatisé.
- Les questions de cette ressource ne sont pas sauvegardées dans la progression Supabase : le score est local à la page.
- Les schémas ne proposent pas encore de glisser-déposer de légendes ; l'interactivité actuelle repose sur des questions de lecture et d'interprétation.
- Validation par un enseignant non réalisée.
