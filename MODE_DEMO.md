# Mode démo — V17.62.66

## Fonctionnement
- Accès depuis l'écran d'accueil avec « Découvrir Cap CE1D ».
- Profil fictif : Alex (démo).
- Les données applicatives en localStorage sont redirigées vers une mémoire JavaScript temporaire pendant le mode démo.
- Les synchronisations Supabase (`syncNow`, `scheduleSync`, `persistActiveStudent`) sont bloquées.
- « Quitter la démo » vide la mémoire temporaire et revient à l'écran d'accueil.
- Aucun compte ni profil Supabase n'est créé.

## Limites à valider
- Vérifier les modules d'exercices, examens, audio et correction IA.
- Vérifier les modules sociaux/groupes : leurs appels spécifiques doivent rester désactivés ou être masqués en mode démo avant ouverture publique.
- Vérifier l'absence de requêtes d'écriture réseau dans l'onglet Network.
- La correction IA peut dépendre d'un service externe ; elle n'est pas garantie hors authentification.
- Le stockage mémoire est temporaire : rechargement de page = fin de session de démonstration.

## Sécurité
Ce mode est une isolation côté client destinée à la démonstration. Les règles RLS Supabase restent indispensables pour protéger les données réelles. Ne jamais considérer un simple indicateur JavaScript comme une frontière de sécurité serveur.
