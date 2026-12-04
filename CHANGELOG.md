# Historique des versions — Cap CE1D 2027

## V8.1.1 — 4 décembre 2026
- Intégration effective de la messagerie dans le détail des groupes.
- Réactions, signalements, blocage individuel et outils de modération du responsable.
- Réglage parental indépendant de la messagerie.
- Affichage des noms limité aux membres actifs du groupe.
- Mise à jour des politiques RLS et des fonctions RPC.

## V8.1.0
- Première migration SQL de communication et de modération.
- Tables de messages, réactions, blocages, signalements et journal de modération.

# Historique des versions

## V7.5.0 – Illustrations, fiches PDF et expérience utilisateur
- Ajout d’illustrations vectorielles pédagogiques dans les fiches de chapitre.
- Export PDF enrichi : objectif, compétences, théorie, conseil de méthode, trois exercices et corrigé.
- Améliorations de la lisibilité et de l’affichage mobile des illustrations et des examens.
- Préférence de réduction des animations respectée.

## V7.4.0 – Évaluations, examens blancs et bilans de compétences
- Évaluations chronométrées par matière (15 questions, 25 minutes).
- Examen blanc complet multi-matières (40 questions, 90 minutes).
- Bilan de l’examen par matière et par compétence.
- Corrigé détaillé et impression du bilan.
- Enregistrement des résultats dans l’historique de progression existant.
- Aucune migration Supabase requise.


## V7.3.0 – Banque de 300 exercices
- 15 exercices par chapitre pour les 20 chapitres, soit 300 exercices au total.
- Ajout de 220 nouvelles questions contextualisées en français, mathématiques, sciences et néerlandais.
- Progression de difficulté intégrée aux questions, avec davantage de situations d'application et de raisonnement.
- Chaque nouvelle question comporte une correction expliquée, un indice et une piste de remédiation.
- Conservation du format QCM actuel, des identifiants de compétences et du stockage de progression existant.
- Aucune migration Supabase requise.


## V7.2.0 – Banque enrichie et suivi par compétence
- Identification explicite des compétences travaillées dans chaque chapitre et chaque question.
- Indices facultatifs avant réponse.
- Corrections avec pistes de remédiation ciblées en cas d'erreur.
- Résultats détaillés par compétence dans le bilan d'entraînement.
- Conservation des réponses et compétences dans l'historique de progression.
- Compatibilité avec les anciennes tentatives V7.0/V7.1.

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


## Version 7.1.0 — Moteur adaptatif et suivi des compétences

- Remplacement du simple raccourci vers le chapitre le moins bien noté par un véritable entraînement personnalisé.
- Ajustement du niveau de difficulté (1 à 3) après chaque réponse : progression en cas de réussite, retour à un niveau plus accessible en cas d'erreur.
- Sélection du chapitre prioritaire à partir des résultats récents ; les chapitres non encore travaillés sont proposés en premier.
- Conservation du détail des réponses, du niveau de difficulté et du caractère adaptatif dans l'historique des tentatives.
- Corrections enrichies à chaque question : explication, réponse attendue et rappel de la méthode.
- Suivi des compétences par chapitre à partir des trois dernières tentatives. La maîtrise nécessite au moins deux tentatives et une moyenne récente d'au moins 80 %.
- Nouveau tableau parent « Suivi des compétences ».
- Aucune modification du schéma Supabase : les informations sont conservées dans les données de progression existantes.

Limite pédagogique : les questions existantes restent celles de la V7.0. Le moteur adapte leur ordre et leur niveau, mais ne crée pas encore de nouvelles questions. Les compétences sont suivies au niveau du chapitre, car les questions de la base actuelle ne comportent pas encore de tags de compétences plus fins.


## V8.0.0 — Badges, groupes privés et défis
- Badges de progression enrichis : régularité, volume d'exercices, maîtrise des chapitres, polyvalence et objectif hebdomadaire.
- Création de groupes privés et partage par code d'invitation.
- Possibilité de rejoindre un groupe avec validation parentale facultative (désactivée par défaut).
- Paramètres parentaux par profil : activer/désactiver les fonctions sociales et exiger une approbation.
- Demandes d'adhésion en attente et validation/refus par le parent lorsque cette option est activée.
- Défis collectifs dans les groupes : objectif, unité, durée et suivi individuel de progression.
- Tables, fonctions contrôlées et politiques RLS dédiées dans `supabase-v8.0-social.sql`.
- Aucun chat, profil public, recherche d'élèves, photo ou partage de fichier dans cette version.


## V8.0.1 — Refonte de l'interface élève
- Navigation hybride : menu latéral sur ordinateur et barre fixe inférieure sur mobile.
- Accueil simplifié avec raccourcis vers les principales activités.
- Pages dédiées aux matières, examens blancs, progrès, réussites et groupes/défis.
- Espace d'activité séparé pour les leçons, exercices et examens en cours.
- Page profil élève et navigation cohérente depuis les raccourcis.
- Conservation des identifiants DOM et des fonctions pédagogiques et Supabase existantes.


## V8.0.2 — Finitions de l'interface
- Renforcement de l'adaptation mobile : espacements, formulaires, cartes, exercices et navigation inférieure.
- Transitions discrètes entre pages et activités, avec prise en compte de `prefers-reduced-motion`.
- Amélioration des états de focus clavier pour les principaux contrôles.
- Navigation précédent/suivant entre chapitres depuis les leçons et les bilans d'entraînement.
- Ajustements des largeurs et débordements sur petits écrans.
- Aucun changement de schéma Supabase ni de données pédagogiques.


## V8.0.3 — Progression réelle par matière et globale
- Ajout d'un indicateur global de couverture des exercices.
- Ajout d'un pourcentage de progression dans chaque matière, distinct du taux de réussite.
- La progression compte les questions différentes traitées au moins une fois.
- Les répétitions d'une même question ne gonflent pas la progression.
- Les examens blancs restent séparés de la couverture des exercices.
- Les chapitres maîtrisés et les statistiques de réussite restent affichés.
- Aucun changement de schéma Supabase : les réponses déjà enregistrées sont utilisées.


## V8.1.0 — Communication encadrée et modération
- Messagerie textuelle dans les groupes privés, réservée aux membres actifs.
- Limite de 500 caractères et refus des liens, adresses e-mail et numéros de téléphone.
- Réactions prédéfinies : 👍 👏 💪 ⭐ 😊.
- Signalement d'un message avec motif et précision facultative.
- Blocage individuel : les messages du membre bloqué ne sont plus affichés au demandeur.
- Outils du responsable de groupe : retrait de messages, retrait de membres et traitement des signalements.
- Réglage parental indépendant pour activer/désactiver la messagerie.
- Aucun média, fichier joint, recherche publique ou message privé entre élèves.
- Nouvelle migration SQL `supabase-v8.1-communication.sql`.
