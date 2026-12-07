# Audit des tableaux de bord et statistiques — V15.67.0

## Périmètre
Audit statique des indicateurs de l’accueil élève, des graphiques, des tableaux de bord parent et des rapports PDF global/hebdomadaire. Aucun profil réel n’a été modifié. Aucun appel OpenAI/Supabase et aucun test navigateur n’ont été exécutés.

## Constat
Après harmonisation des compteurs globaux en V15.66.0, l’accueil élève conservait une moyenne par matière calculée par tentative. Le graphique de résultats mélangeait entraînement et examens blancs. Le bilan PDF utilisait encore une moyenne simple par tentative. Le graphique des types pouvait aussi compter deux sources de métadonnées lorsqu’elles coexistaient.

## Corrections V15.67.0
- Moyennes par matière de l’accueil élève pondérées par les points possibles, au niveau des réponses individuelles.
- Évolution des résultats recentrée sur les huit dernières réponses d’entraînement ; les examens blancs restent séparés.
- Types d’exercices calculés uniquement sur les activités d’entraînement ; `answers` est prioritaire et `questionTypes` sert de repli, jamais les deux à la fois.
- Rapport PDF global et hebdomadaire fondé sur les mêmes unités-réponses et moyennes pondérées ; les examens blancs sont comptés séparément.
- Les tentatives anciennes sans détail `answers` sont conservées comme unités historiques de substitution, sans prétendre reconstituer les données absentes.

## Vérification arithmétique
Deux réponses : 2/2 points puis 1/4 point. La moyenne correcte est 3/6 = 50 %. La moyenne simple des pourcentages (100 % et 25 %) donnerait 62,5 %, ce qui surpondère la petite question. Le calcul pondéré est donc nécessaire.

## Limites
Contrôle statique et fixture arithmétique ; pas de test dans un navigateur, pas de test sur un compte Supabase réel, pas de validation humaine. Les historiques sans détail individuel restent moins précis que les données récentes.

## Contrôles automatisés
- [ ] **version metadata** — Pied de page, VERSION.txt et manifeste synchronisés
- [ ] **service worker cache** — Cache applicatif actualisé
- [x] **home per-subject weighted average** — Accueil élève : moyenne par matière pondérée sur les réponses
- [x] **home unit count** — Libellé du volume exprimé en réponses
- [x] **exercise type chart excludes exams** — Types d’exercices : entraînement seulement
- [x] **no type double count** — Priorité au détail answers ; questionTypes seulement en absence de détail
- [x] **trend uses individual response units** — Évolution fondée sur les huit dernières réponses d’entraînement
- [x] **trend excludes exam results** — Examens non mélangés à la série d’entraînement
- [x] **PDF report uses response units** — Rapport global et hebdomadaire filtrés sur les réponses
- [x] **PDF report weighted mean** — Moyenne pondérée par points obtenus / possibles
- [x] **PDF report separates mock exams** — Nombre d’examens blancs distinct, non inclus dans les moyennes d’entraînement
- [x] **legacy data caveat** — Limite des données historiques explicitée
- [x] **parent weighted mean retained** — Tableau de bord parent : pondération identique
- [x] **subject reports use units** — Rapports par matière fondés sur les réponses
- [x] **weighted arithmetic fixture** — Exemple 2/2 + 1/4 = 3/6 = 50 %, et non moyenne simple 62 %

## Conclusion
Les tableaux de bord et rapports utilisent maintenant une même base de calcul pour les exercices : réponses individuelles et pondération par points. Les examens blancs demeurent une catégorie séparée.
