# Journal des versions — Cap CE1D 2027

## V8.2.0 — 4 décembre 2026

- Correction du rafraîchissement du tableau de bord parent lors du changement d’élève : statistiques, résultats par matière, compétences et historiques sont recalculés à partir du profil actif.
- Ajout de l’action « Réinitialiser le PIN » pour chaque accès élève activé. Le parent définit un nouveau PIN ; seul son hash est conservé côté serveur via la fonction `student-access`.
- Clarification de la navigation : « Vers l’espace enfant » depuis l’espace parent et « Retour à l’espace parent » depuis le profil élève consulté par un parent.
- Ajout d’une vue de profil en lecture seule lorsque le parent consulte l’espace élève.
- Ajout d’une synthèse de résultats officiels agrégés pour 2023 et 2024, avec les limites des données affichées et un lien vers les archives officielles.
- Ajout d’un récapitulatif des objectifs/chapitres de révision par matière, basé sur les contenus déjà présents dans l’application.
- Ajout du calendrier CE1D 2027 avec les dates officiellement confirmées à ce jour : mathématiques le 21 juin et français le 22 juin. Les autres dates restent explicitement à confirmer.
- Mise à jour du cache du service worker pour forcer le chargement de la nouvelle version.

## V8.1.1 — 4 décembre 2026

- Messagerie de groupe réellement intégrée.
- Réactions, signalements, blocage individuel et modération parentale/du responsable.

## V8.1.0 — 4 décembre 2026

- Communication encadrée dans les groupes privés.
- Modération, signalement et contrôle parental des fonctionnalités sociales.
