# V17.62.34 — Affichage de progression des badges

## Constat
Les cinq badges de jalons quantifiés disposaient déjà d’une valeur `progress` calculée à partir du nombre de résultats d’exercices enregistrés (`exerciseUnits.length`). Toutefois, le rendu n’affichait cette valeur que lorsque le badge était verrouillé. Une fois obtenu, seule la mention « Badge obtenu » et sa date apparaissaient.

## Correction
Le rendu affiche maintenant le statut et le compteur sur les badges quantifiés dans les deux états :
- verrouillé : `Progression · n/objectif · %` ;
- obtenu : `Badge obtenu · objectif/objectif · 100 %`, avec date si disponible.

Les badges non quantifiés conservent leur présentation antérieure. Aucun calcul de progression, critère de déblocage, résultat élève, exercice, audio ou contenu de la banque n’a été modifié.

## Limite de validation
Le rendu a été contrôlé statiquement dans le code. Aucun profil élève réel ni navigateur connecté à Supabase n’a été utilisé pour un test d’interface en direct.
