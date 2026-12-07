# Audit des sauvegardes et de leur restauration — V15.71.0

## Constat de départ
L’export existant produisait un JSON de version 2 avec la progression et le temps d’utilisation du profil actif. L’import se contentait de vérifier `progress.attempts`, puis remplaçait les clés locales. Il ne contrôlait ni l’application source, ni la version, ni la cohérence des autres champs ; il n’offrait aucune copie de sécurité et ne mettait pas explicitement à jour le profil actif mémorisé.

## Corrections V15.71.0
- Nouveau format exporté version 3, avec nom du profil actif et périmètre explicite (`active-student-profile`).
- Compatibilité conservée avec les exports version 2 de Cap CE1D 2027.
- Validation de l’application, de la version, des tableaux/objets attendus, des compteurs et d’une taille maximale de fichier de 15 Mo.
- Confirmation contextualisée avant remplacement ; avertissement si le nom du profil sauvegardé diffère du profil actif.
- Copie de sécurité locale de la progression et de l’usage juste avant toute restauration.
- Mise à jour du profil actif en mémoire locale et déclenchement de la synchronisation cloud lorsqu’elle est disponible.
- Bouton de retour à l’état précédent, avec contrôle du profil pour éviter de restaurer la copie dans un autre profil.
- La copie de sécurité reste locale à l’appareil et est conservée jusqu’à une restauration ultérieure qui la remplace.

## Contrôles effectués
Le script `scripts/audit-backup-restore-v15.71.0.py` vérifie les protections d’import/export, le chemin de sauvegarde avant remplacement, la restauration de secours, les métadonnées et le maintien de la compatibilité version 2.

## Limites
- Pas de test réel sur navigateur mobile/desktop ni de téléchargement/import par interface utilisateur.
- Pas de test Supabase/RLS réel ; l’envoi cloud après restauration dépend de la session et des permissions déjà configurées.
- La copie de sécurité est stockée dans `localStorage` : elle disparaît si les données du site sont effacées et ne constitue pas une sauvegarde externe.
- Les sauvegardes exportées couvrent le profil actif uniquement, pas l’ensemble de la famille ni les comptes de connexion.
- Les brouillons d’examen en cours ne sont pas inclus dans le JSON d’export.

## Conclusion
L’import ne remplace plus des données sur la seule base de la présence d’un tableau `attempts`. Les fichiers sont contrôlés, l’utilisateur voit le profil et le nombre de tentatives concernés, et un retour arrière local est possible. La validation opérationnelle multi-appareils et cloud reste à effectuer.

Aucun appel OpenAI ou Supabase n’a été effectué pendant cet audit ; aucun crédit API consommé.
