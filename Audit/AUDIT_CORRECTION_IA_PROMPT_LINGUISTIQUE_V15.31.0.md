# Audit du prompt de correction IA — V15.31.0

## Constat

Le backend `correct-writing` définit `languageInstruction` pour deux contextes :
- français : correction en français au niveau CE1D ;
- néerlandais : évaluation au niveau CE1D A2-, retour pédagogique en français et exemples corrigés en néerlandais.

Avant cette version, cette instruction était interpolée dans le prompt du mode `writing`, mais pas dans celui du mode `rubric`. Or les réponses courtes avec barème utilisent précisément le mode `rubric`. Le routage `language: "nl"` arrivait bien au backend, mais n'avait pas d'effet sur les consignes système de ce mode.

## Correction

Le prompt système du mode `rubric` inclut désormais `${languageInstruction}`. Les exigences de contenu, d'analyse par critère, de preuve textuelle, d'acceptation des formulations équivalentes et de plafonnement des points sont conservées.

## Contrôle

Le script `scripts/rubric-language-instruction-audit.py` vérifie :
- la présence de l'instruction linguistique ;
- son injection dans le prompt `rubric` ;
- la référence explicite au niveau A2- ;
- la consigne de ne pas exiger un niveau supérieur.

Résultat : 0 anomalie.

## Limites

Il s'agit d'un contrôle statique du prompt. Aucune réponse étalon n'a encore été envoyée à une instance OpenAI/Supabase ; la qualité effective des notes doit encore être évaluée par des essais en environnement connecté.
