# Historique des versions — Cap CE1D 2027

Ce document récapitule les évolutions connues du projet. Les versions antérieures à la V6 ne sont pas détaillées ici lorsque leur contenu exact n'est pas documenté dans les fichiers du projet ou dans l'historique disponible.

## V6.3.2 — 04/12/2026
### Interface et expérience élève
- Le prénom affiché dans le bloc « TON PARCOURS » suit désormais le profil réellement actif au lieu d'afficher systématiquement Maya.
- Le bloc « TON PARCOURS » est remonté au début de l'espace élève, avant les statistiques et les indicateurs de progression.
- L'espace de gestion des profils indique explicitement si le profil utilise la photo de Maya, un avatar prédéfini ou une photo personnalisée.
- Le menu des avatars présélectionne l'avatar actuellement utilisé lorsqu'il s'agit d'un avatar prédéfini.
- Le message de connexion élève est reformulé : il indique directement d'utiliser le code et le PIN transmis par le parent.
- Ajout d'un bouton de déconnexion élève dans l'en-tête de l'espace connecté, en complément du bouton présent dans le panneau de session.

### Documentation
- Ajout de cet historique des versions.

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
Les versions antérieures ont posé les bases de l'application pédagogique Cap CE1D 2027 (matières, chapitres, exercices, examens blancs et suivi de progression). Le détail version par version n'est pas suffisamment documenté dans les éléments disponibles pour établir un historique fiable sans inventer de changements.
