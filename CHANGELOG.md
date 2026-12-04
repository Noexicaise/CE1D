# Historique des versions — Cap CE1D 2027

## Version 7.0.0 — 04/12/2026

### Refonte pédagogique et organisation des chapitres
- Réorganisation des quatre matières en 12 domaines pédagogiques et 20 chapitres.
- Ajout, pour chaque chapitre, d'un objectif d'apprentissage, des compétences travaillées, d'une durée indicative et d'un conseil de méthode.
- Présentation des chapitres par domaine plutôt que sous la forme d'une liste uniforme.
- Ajout d'un parcours explicite au sein du chapitre : découvrir, comprendre, s'entraîner, vérifier.
- Distinction entre chapitre essayé, chapitre à consolider et chapitre maîtrisé.
- Le seuil de maîtrise est fixé à 80 % ; un résultat inférieur ne valide plus automatiquement le chapitre.
- Conservation des identifiants historiques des chapitres et des clés de progression pour préserver les données existantes.
- Mise à jour du numéro de version et du cache du service worker.
- Aucune migration SQL et aucun redéploiement de la fonction Edge requis depuis la V6.4.4.

### Périmètre et limites
- Les 20 chapitres existants et leurs 80 questions ont été conservés et mieux organisés.
- La V7.0 constitue la fondation de la refonte. Le moteur adaptatif complet, l'enrichissement important de la banque de questions, les cours illustrés et les examens blancs complets restent des évolutions ultérieures.

## Version 6.4.4 — 04/12/2026

### Finitions de l’espace parent et création des profils
- Remplacement du lien codé en dur « Retour à l’espace Maya » par un libellé générique « Retour à l’accueil », adapté aux familles et profils multiples.
- Ajout d’une option lors de la création d’un profil pour activer immédiatement son accès élève.
- Si cette option est cochée, le parent définit puis confirme le PIN après la création du profil ; le code élève est ensuite communiqué à l’écran pour être transmis à l’enfant.
- L’activation reste facultative : le parent peut aussi créer le profil sans accès élève et l’activer ultérieurement depuis la liste des profils.
- Aucun changement SQL ni Edge Function requis.

## Version 6.4.3 — 04/12/2026
- Suppression du bandeau technique mentionnant Supabase sur l'écran de connexion parent.
- Après création ou connexion parentale, ouverture directe de l'espace de gestion.
- Pour une famille sans profil élève, seule la création du premier profil est présentée ; statistiques, rapports et paramètres avancés sont masqués.
- Après la création du premier profil, les outils de suivi parent deviennent accessibles.

## Version 6.4.2 — 04/12/2026
- Ajout d’un lien de contact administrateur sur l’écran de connexion parent.
- Ajout d’un rappel invitant les parents à conserver leurs identifiants.
- Ajout d’un message après création du compte, précisant l’absence d’e-mail et la procédure de contact en cas de perte du mot de passe.

## Version 6.4.1 — 04/12/2026
- Inscription parentale autonome sans confirmation par e-mail lorsque l'option correspondante est désactivée dans Supabase.
- Connexion immédiate à l'espace parent si Supabase renvoie une session à la création du compte.
- Documentation des réglages d'authentification nécessaires.

## Version 6.4.0 — 04/12/2026
- Redirection d'authentification vers l'URL publique de GitHub Pages.
- Messages en français pour les erreurs de redirection et les liens expirés.
- Clarification de la réinitialisation du parcours de l'élève sélectionné.

## Version 6.3.2 — 04/12/2026
- Le prénom affiché dans « TON PARCOURS » suit le profil actif.
- Le bloc « TON PARCOURS » est remonté au début de l'espace élève.
- Indication du type d'avatar utilisé.
- Ajout d'un bouton de déconnexion élève dans l'en-tête.

## Version 6.3.1 — 04/12/2026
- Ajustement de l'écran d'accueil avant connexion.
- Masquage du raccourci supérieur « Espace Parent » sur l'écran initial.
- Espacement plus clair entre les accès élève et parent.

## Version 6.3 — 04/12/2026
- Écran d'accueil avec choix entre connexion élève et accès parent.
- Accès à l'espace parent sécurisé par compte Supabase.
- Prise en charge de profils élèves et de leurs avatars.

## Version 6.1 — 03/12/2026
- Ajout de l'accès élève individuel activé par le parent.
- Authentification élève par code et PIN.
- PIN haché côté serveur avec sel individuel.
- Utilisateur Supabase Auth distinct pour chaque accès élève.
- Politiques RLS et gestion des tentatives de connexion.

## Version 6 — Multi-familles et profils élèves
- Introduction de la structure multi-familles dans Supabase.
- Plusieurs profils enfants par compte parent.
- Séparation des données et de la progression par famille et par élève.
- Synchronisation de la progression entre appareils.

## Versions antérieures
Les fichiers disponibles ne permettent pas d'établir un historique version par version suffisamment fiable. Les versions antérieures ont posé les bases de l'application pédagogique : matières, chapitres, exercices, examens blancs et suivi de progression.
