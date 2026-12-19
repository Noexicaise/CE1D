# Intégration des fichiers audio NL48–NL62 et FR09–FR12 — V17.62.77

## Fichiers reçus et installés

- Néerlandais : 15 fichiers, `nl-listening-48.mp3` à `nl-listening-62.mp3`.
- Français : 4 fichiers, `fr-listening-09.mp3` à `fr-listening-12.mp3`.
- Tous les fichiers sont présents dans `assets/audio/` et déclarés dans `assets/audio/audio-manifest.json`.
- Les 19 fichiers sont ajoutés au précache du service worker.

## Durées mesurées

Les durées sont comprises entre 68,1 et 121,8 secondes pour les fichiers NL et entre 162,1 et 202,3 secondes pour les fichiers FR. Les fichiers sont lisibles par FFprobe et décodables en PCM 44,1 kHz.

## État d’activation pédagogique

- FR09 : six questions existent déjà dans la banque active et référencent `assets/audio/fr-listening-09.mp3`.
- NL48–NL62 : scripts et questions préparatoires présents dans les fichiers de préparation, mais ces nouveaux audios ne sont pas encore raccordés à des objets-question actifs.
- FR10–FR12 : scripts et barèmes préparatoires présents, mais les questions ne sont pas encore raccordées à la banque active.

Les 18 nouveaux enregistrements (NL48–NL62 et FR10–FR12) sont donc disponibles dans les ressources et le cache, mais volontairement non proposés dans les parcours actifs avant raccordement et vérification des questions/barèmes. Cela évite de présenter un lecteur sans évaluation cohérente.

## Préservation et limites

Aucun MP3 antérieur n’a été écrasé ou supprimé. Les manifestes de génération TTS n’ont pas été modifiés. Les fichiers proviennent des enregistrements fournis par Julien ; aucune synthèse vocale externe n’a été utilisée. Contrôle technique des fichiers et de leur présence effectué ; aucune écoute humaine intégrale ni validation navigateur n’est revendiquée.
