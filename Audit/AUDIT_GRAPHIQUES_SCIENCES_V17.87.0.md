# Audit ciblé des graphiques scientifiques — V17.87.0

## Périmètre
Contrôle des exercices de Sciences comportant des graphiques, des courbes ou des consignes de construction/interprétation. Vérifications réalisées : cohérence des valeurs et des réponses modèles, axes et unités lorsqu'ils sont explicités, échelles particulières, et concordance entre le graphique visible et son texte alternatif accessible.

## Correction appliquée
Dans l'exercice « Interpréter la courbe de chauffage de l’eau pure », le texte alternatif annonçait une hausse de température après le palier à 100 °C. Or, la portion dessinée se termine sur le palier à 100 °C. Le texte alternatif a été corrigé pour décrire uniquement ce qui est effectivement représenté.

## Contrôles de cohérence relevés
- Refroidissement de l’eau : temps en heures, températures 70, 60, 50 et 40 °C ; échelle verticale de 10 °C par graduation et coordonnées attendues cohérentes.
- Construction du graphique de refroidissement : temps en minutes, températures 80 à 40 °C ; l'échelle verticale divisée par 10 est explicitement annoncée et les coordonnées attendues correspondent.
- Refroidissement d'une boisson : tableau de mesures et consigne de préparation d'un graphique cohérents ; unités min et °C demandées.
- Perméabilité des sols : 80 mL/min pour le sable grossier et 20 mL/min pour la terre argileuse ; graduation 0–100 mL/min cohérente.
- Qualité du ruisseau : graphique 40, 9 et 23 larves pour amont, zone polluée et aval ; concordance avec le tableau de phosphates 1, 8 et 4 mg/L et interprétation prudente.
- Courbe de chauffage : graduations de −20 à 100 °C et paliers à 0 °C et 100 °C cohérents avec l'eau pure à pression normale et la correction du texte alternatif.

## Limites
Audit ciblé des contenus identifiés dans la banque de Sciences. Il ne constitue pas un test fonctionnel complet de l'application ni une validation sur Safari/iOS. Aucun changement n'a été apporté aux données, réponses ou barèmes des exercices.

## Fichiers modifiés
- `index.html` : texte alternatif du graphique de chauffage.
- `VERSION.txt`, `README.md`, `CHANGELOG.md`.
- `service-worker.js` : cache `cap-ce1d-2027-v17-87-0`.
- `assets/audio/audio-manifest.json` : version synchronisée, fichiers audio inchangés.
- `supports-visuels-officiels.html` : pied de page synchronisé.
