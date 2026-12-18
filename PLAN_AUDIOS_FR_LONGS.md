# Plan de production — audios longs de compréhension française

## État au 18 décembre 2026

- Le manifeste `audio-manifest-fr.json` contient actuellement FR01 à FR09.
- FR09 (« Le journal de l’école ») est un script long avec plusieurs interlocuteurs ; sa présence dans le manifeste ne signifie pas que son MP3 a été généré ou validé.
- La génération et l’écoute de contrôle des audios longs français restent à réaliser sur le serveur TTS NAS de Julien.

## Suite à produire

1. Générer FR09 via `generate_fr_audio.py` sur le NAS et vérifier durée, alternance des interlocuteurs, débit, intelligibilité et qualité des voix.
2. Concevoir FR10 et les suivants comme de véritables documents oraux longs adaptés à la compréhension CE1D : reportage, interview, chronique, annonce complexe ou échange argumenté.
3. Viser environ 2 à 3 minutes par audio, avec plusieurs informations à relier, des reformulations, des nuances et quelques inférences accessibles au niveau CE1D.
4. Rédiger les questions, réponses attendues, justifications et barèmes en français ; ne les intégrer à la banque qu’après validation du MP3.
5. Préserver les audios français courts existants : les longs audios constituent un complément spécifique à l’épreuve de compréhension, pas un remplacement.

## Génération NAS

```bash
cd ~/Documents/GitHub/CE1D
python3 generate_fr_audio.py https://tts-dev.noexicaise.synology.me ./assets/audio
```

**Règle de projet :** utiliser exclusivement l’application TTS hébergée sur le NAS de Julien. Ne pas basculer vers un autre service ou une synthèse intégrée.
