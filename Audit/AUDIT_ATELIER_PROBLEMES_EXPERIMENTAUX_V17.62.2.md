# Audit – Atelier de résolution de problèmes expérimentaux – V17.62.2

## Périmètre
Nouvelle ressource autonome `atelier-problemes-experimentaux-sciences.html`, ajoutée au portail Sciences. Le contenu couvre deux situations guidées : comparaison de croissance de jeunes plants et comparaison de perméabilité de sols.

## Objectifs pédagogiques
- Décomposer une investigation en question, hypothèse, protocole, résultats, interprétation et conclusion.
- Distinguer facteur étudié et variables contrôlées.
- Lire des données chiffrées et comparer des résultats.
- Limiter une conclusion à ce que le protocole et les données permettent réellement d'affirmer.
- Structurer une réponse écrite avec observation, interprétation et nuance.

## Statut des données
Toutes les valeurs numériques des deux tableaux sont des données simulées à des fins d'apprentissage. Elles sont signalées dans l'interface et ne sont pas présentées comme des résultats expérimentaux réels ou des valeurs officielles CE1D.

## Fonctionnement et limites
- Choix interactifs à sélection simple ou multiple avec retours explicatifs.
- Auto-vérification locale du texte de conclusion : repérage de marqueurs de méthode seulement. Elle ne constitue pas une correction sémantique ou une évaluation complète.
- Les réponses ne sont ni envoyées à un service externe ni enregistrées dans le profil élève.
- Aucun suivi Supabase ni score persistant n'est ajouté.

## Préservation
Le changement du portail se limite à l'ajout d'un lien vers la nouvelle ressource et à la mise à jour des références de version. Aucune banque d'exercices, aucun identifiant, corrigé, barème ou historique de progression n'a été édité.

## Contrôles effectués
- Contrôle syntaxique du JavaScript inline avec Node.js.
- Vérification de la présence des identifiants DOM référencés et des deux situations.
- Contrôle du lien depuis le portail et de la référence dans le service worker.
- Vérification des références de version, README et CHANGELOG.
- Test d'intégrité de l'archive ZIP.

## Contrôles non effectués
Pas de test navigateur E2E, de test sur appareil mobile réel, de validation par un enseignant ni de test d'intégration Supabase.
