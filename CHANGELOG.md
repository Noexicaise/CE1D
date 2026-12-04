## Version 6.4.4 — 04/12/2026

### Finitions de l’espace parent et création des profils
- Remplacement du lien codé en dur « Retour à l’espace Maya » par un libellé générique « Retour à l’accueil », adapté aux familles et profils multiples.
- Ajout d’une option lors de la création d’un profil pour activer immédiatement son accès élève.
- Si cette option est cochée, le parent définit puis confirme le PIN après la création du profil ; le code élève est ensuite communiqué à l’écran pour être transmis à l’enfant.
- L’activation reste facultative : le parent peut aussi créer le profil sans accès élève et l’activer ultérieurement depuis la liste des profils.
- Mise à jour du numéro de version et du cache du service worker.
- Aucun changement SQL ni Edge Function requis.

## Version 6.4.3 — 04/12/2026

### Parcours parent simplifié
- Suppression du bandeau technique mentionnant Supabase sur l'écran de connexion parent.
- Après création ou connexion, le parent arrive directement dans son espace de gestion.
- Pour une famille sans profil élève, seule la création du premier profil est présentée ; statistiques, rapports et paramètres avancés sont masqués.
- Après la création du premier profil, les outils de suivi parent sont déverrouillés.
- Texte du pied de page simplifié et référence technique à Supabase retirée de l'interface visible.
- Mise à jour du numéro de version et du cache du service worker.

## Version 6.4.2 — 04/12/2026

- Ajout d’un lien de contact administrateur sur l’écran de connexion parent.
- Ajout d’un rappel permanent invitant les parents à conserver leurs identifiants.
- Ajout d’un message de confirmation après création du compte, précisant l’absence d’e-mail et la procédure de contact en cas de perte du mot de passe.
- Mise à jour du numéro de version et du cache du service worker.

# Historique des versions — Cap CE1D 2027

## V6.4.1 — 04/12/2026
### Inscription parentale sans e-mail
- Inscription parentale autonome sans confirmation par e-mail, lorsque l'option « Confirm email » est désactivée dans Supabase.
- Connexion immédiate à l'espace parent si Supabase renvoie une session à la création du compte.
- Message explicite si la confirmation par e-mail est encore activée côté Supabase.
- Documentation simplifiée : aucun SMTP, nom de domaine ou modèle d'e-mail n'est requis.
- Les parents restent responsables de la création, du PIN et de la désactivation des accès élèves.
- Aucun changement SQL ni Edge Function requis depuis une installation V6/V6.1 opérationnelle.

Les changements ci-dessous sont établis à partir des fichiers et notes de versions disponibles dans le projet. Les versions antérieures à V6 ne sont pas détaillées lorsque leur contenu exact n'est pas documenté.

## V6.4.0 — 04/12/2026
### Comptes parents et confirmation e-mail
- La création d'un compte parent transmet explicitement l'URL publique GitHub Pages comme destination de retour après confirmation.
- Message de confirmation en français après création du compte.
- Détection des erreurs de redirection d'authentification et affichage d'un message lisible en cas de lien expiré ou invalide.
- Documentation des réglages Supabase `Site URL`, `Redirect URLs` et du modèle d'e-mail « Confirm signup ».

### Gestion des profils
- Le bouton de réinitialisation indique le prénom de l'élève actuellement sélectionné.
- La confirmation détaille les données effacées et celles qui sont conservées.
- Le texte d'information destiné aux parents ne mentionne plus Supabase ni de détails techniques.

### Déploiement
- Version du pied de page et cache du service worker mis à jour en 6.4.0.
- Aucun changement de schéma SQL ni de fonction Edge requis depuis une installation V6/V6.1 opérationnelle.

## V6.3.2 — 04/12/2026
### Interface et expérience élève
- Le prénom affiché dans le bloc « TON PARCOURS » suit le profil réellement actif au lieu d'afficher systématiquement Maya.
- Le bloc « TON PARCOURS » est remonté au début de l'espace élève.
- La gestion des profils indique si le profil utilise la photo de Maya, un avatar prédéfini ou une photo personnalisée.
- Le menu des avatars présélectionne l'avatar actuellement utilisé.
- Le message de connexion élève est reformulé.
- Ajout d'un bouton de déconnexion élève dans l'en-tête.

## V6.3.1 — 04/12/2026
- Ajustement de l'écran d'accueil avant connexion.
- Masquage du raccourci supérieur « Espace Parent » sur l'écran de connexion initial.
- Espacement et séparation plus clairs entre les accès élève et parent.
- Mise à jour du README et du guide de configuration Supabase.

## V6.3 — 04/12/2026
- Écran d'accueil avec choix entre connexion élève et accès parent.
- Accès à l'espace parent sécurisé par compte Supabase.
- Affichage de l'espace élève après authentification.
- Prise en charge de profils élèves et de leurs avatars dans l'interface.

## V6.1 — 03/12/2026 (date indiquée dans l'interface V6.1.0)
- Ajout de l'accès élève individuel activé par le parent.
- Authentification élève par code et PIN.
- PIN conservé sous forme de hash avec sel, et non en clair.
- Utilisateur Supabase Auth distinct pour chaque accès élève.
- Politiques RLS prévues pour limiter l'élève à son profil et à sa progression.
- Ajout de la gestion des tentatives de connexion.

## V6 — Multi-familles et profils élèves
- Introduction de la structure multi-familles dans Supabase.
- Gestion de plusieurs profils enfants par compte parent.
- Séparation des données et de la progression par famille et par élève.
- Synchronisation de la progression entre appareils via Supabase.

## Versions antérieures
Les versions antérieures ont posé les bases de l'application pédagogique (matières, chapitres, exercices, examens blancs et suivi de progression). Les fichiers disponibles ne permettent pas d'établir un historique version par version suffisamment fiable.
