# Audit profils, synchronisation et restauration — V15.70.0

## Périmètre
Analyse du stockage local (`localStorage`), du cache des profils, des sessions parent/élève et des échanges `student_progress` avec Supabase. Aucun compte réel, aucune base Supabase distante et aucune clé API n'ont été utilisés.

## Défaut corrigé
Avant V15.70.0, `syncNow()` remplaçait le cache local par les données distantes après connexion. Une progression enregistrée hors-ligne sur un appareil, puis conservée dans le cache d'un profil cloud déjà connu, pouvait donc être écrasée au prochain chargement depuis Supabase.

## Correction
- Le cache local n'est rapproché des données distantes que si l'identifiant UUID du profil élève correspond exactement à celui renvoyé par Supabase. Aucun rapprochement par prénom ou nom.
- Les tentatives sont fusionnées en conservant les identifiants d'essai lorsqu'ils existent ; à défaut, la clé de dédoublonnage inclut les réponses et le type entraînement/examen pour réduire les collisions entre tentatives distinctes.
- Les critères de réussite et validations humaines conservent leur logique de priorité par `updatedAt`.
- Les données d'utilisation sont réunies sans additionner deux fois les totaux ; les sessions sont dédoublonnées et limitées à 200.
- Si une progression locale correspondante apporte des données absentes du cloud, la fusion est réécrite dans `student_progress` avant de reconstruire le profil actif.
- Les caches d'un autre profil ou d'un autre compte ne sont jamais fusionnés par simple ressemblance de nom.

## Contrôles
Le script `scripts/audit-sync-recovery-v15.70.0.py` vérifie les points de sécurité de rapprochement, les chemins parent et élève, les écritures distantes, les métadonnées et les fonctions de fusion.

## Limites et risques résiduels
- Pas de test réel avec Supabase, ses politiques RLS ou deux appareils connectés simultanément.
- Le mécanisme ne constitue pas un verrou transactionnel : deux appareils qui écrivent simultanément peuvent encore provoquer une course entre lecture et écriture.
- Les champs `chapters` sont fusionnés par clé, sans horodatage individuel par chapitre ; en cas de modifications concurrentes du même chapitre, la valeur du dernier objet fusionné prévaut.
- L'import manuel d'une sauvegarde locale reste une opération locale ; il ne faut pas la confondre avec une restauration cloud vérifiée.
- La récupération nécessite que le cache du profil cloud soit encore présent sur l'appareil. Une progression uniquement locale sur un profil anonyme ne peut pas être associée automatiquement à un compte sans procédure explicite de migration.

## Conclusion
Le risque d'écrasement au chargement d'un profil cloud déjà connu est réduit par une fusion fondée sur l'identifiant stable du profil et une réécriture distante. Les conflits simultanés entre appareils et la restauration réelle doivent encore être validés en environnement Supabase de test.

Aucun appel OpenAI ou Supabase n'a été effectué ; aucun crédit API consommé.
