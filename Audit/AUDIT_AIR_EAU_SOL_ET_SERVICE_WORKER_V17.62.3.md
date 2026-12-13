# Audit et corrections V17.62.3 — Air, eau, sol et service worker

## 1. Différenciation des leçons sur l’air

La section 7 traite désormais uniquement du volume de l’air enfermé, de sa compressibilité et de l’augmentation qualitative de pression lorsqu’on réduit le volume disponible dans une seringue fermée. Elle précise que cette expérience ne mesure pas directement la pression atmosphérique.

La section 8 traite de deux propriétés distinctes :
- la masse de l’air, mise en évidence en comparant un même ballon avant et après gonflage avec une balance ;
- la pression atmosphérique, illustrée qualitativement par le verre retourné recouvert d’une carte, avec précautions et supervision adulte.

L’exemple guidé et la méthode générale du chapitre ont été alignés sur cette distinction. Les identifiants des leçons et les questions existantes ne sont pas modifiés.

## 2. Diagnostic du service worker

Dans la base V17.62.2, le cache portait déjà le nom `cap-ce1d-2027-v17-62-2` : le nom obsolète `v16-72-0` cité dans le signalement ne correspondait donc plus au fichier de cette base. En revanche, la stratégie de récupération restait « cache d’abord » (`caches.match()` avant `fetch()`), ce qui pouvait servir une ancienne ressource tant qu’elle était présente dans le cache courant.

## 3. Correction appliquée

- Cache versionné `cap-ce1d-2027-v17-62-3`.
- Stratégie réseau d’abord pour les requêtes GET de même origine : le serveur est interrogé en premier ; une réponse réussie est mise en cache.
- En cas d’échec réseau, retour au cache ; pour une navigation, `index.html` sert de dernier recours hors ligne.
- Les requêtes non-GET et les ressources externes ne sont pas interceptées.
- Suppression des anciens caches CE1D à l’activation du nouveau worker.
- `skipWaiting()` et `clients.claim()` pour accélérer la prise en compte du worker actualisé.
- Enregistrement avec `updateViaCache: 'none'` et appel à `registration.update()` pour éviter qu’un cache HTTP intermédiaire retarde la vérification du script du service worker.
- Rechargement contrôlé de la page lors du changement de contrôleur.

## 4. Préservation des données

Aucun objet question n’a été modifié intentionnellement. Aucun identifiant, réponse, explication de correction, barème ou progression n’a été supprimé ou réécrit.

## 5. Contrôles effectués

Contrôles locaux prévus/réalisés dans le cadre de la préparation du paquet : comparaison des questions avant/après, syntaxe JavaScript du service worker et des scripts inline, vérification des versions dans VERSION/README/CHANGELOG/footer/manifest, test d’intégrité ZIP.

Limites : pas de déploiement GitHub effectué ; pas de test réel multi-navigateurs ni de test hors ligne sur appareil élève. Le comportement réseau doit être validé après déploiement sur le site hébergé.
