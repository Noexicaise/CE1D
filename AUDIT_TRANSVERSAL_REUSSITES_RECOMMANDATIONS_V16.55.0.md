# Audit transversal réussites, recommandations et pied de page — V16.55.0

Date : 08/12/2026

## Périmètre
Audit statique du calcul des 50 badges, des critères de maîtrise des chapitres, des recommandations adaptatives et de la structure finale HTML. Aucun profil réel, score, historique ou compte Supabase n'a été utilisé ni modifié.

## 1. Pied de page
La capture de la V16.54.0 montrait deux pieds de page dans l'application. L'inspection du HTML a confirmé qu'un second fragment `<footer>Cap-CE1D 2027 · Version 16.51.0</footer>` était ajouté après la fermeture du script principal, juste avant `</body></html>`. Ce fragment parasite est supprimé. Le pied de page principal unique est conservé et synchronisé en V16.55.0. Le pied de page contenu dans le document imprimable des fiches de théorie est un élément distinct, utilisé uniquement dans le document généré à l'impression.

## 2. Badges et temporalité
La collection comporte 50 badges prédéfinis, aux identifiants uniques. « La régularité paie » ne reconnaissait que les cinq questions effectuées aujourd'hui. La condition recherche désormais une journée de l'historique avec au moins cinq questions : une journée passée reste donc reconnue. « Objectif hebdo » est volontairement un défi renouvelé chaque semaine ; son libellé précise qu'il porte sur la semaine en cours. Le badge « Le temps fait la différence » s'appuie maintenant sur le compteur cumulatif `usage.seconds`, et non sur la somme des seules 100 dernières sessions conservées.

## 3. Couverture des compétences et maîtrise
L'audit a détecté quatre groupes de compétence en sciences qui ne contenaient qu'une seule question distincte. La règle de maîtrise exige deux questions distinctes parmi les tentatives récentes ; ces groupes ne pouvaient donc jamais être confirmés, même avec des réponses correctes :
- `sci_dem_variables` dans « La démarche scientifique » ;
- `sci_vivant_classification` dans « Le vivant » ;
- `sci_energie_lumiere` dans « Énergie, chaleur et électricité » ;
- `sci_energie_son` dans « Énergie, chaleur et électricité ».

Quatre exercices originaux de transfert ont été ajoutés, un par groupe. Les règles de maîtrise (seuils, tentatives minimales, diversité de deux questions et validation humaine éventuelle) ne sont pas affaiblies. Les nouveaux items disposent d'identifiants de question et de taxonomie uniques, de réponses attendues, d'explications, d'indices et de remédiations ; les réponses construites disposent d'un barème analytique.

## 4. Recommandations
La fonction `weakChapterCandidates()` continue d'exclure les compétences confirmées par défaut. Les compétences non commencées passent avant les compétences commencées et faibles ; les scores plus faibles sont ensuite prioritaires. `startAdaptive()` ne comporte pas de repli vers une compétence maîtrisée : si toutes les compétences suivies sont confirmées, l'élève reçoit un message d'entretien des acquis.

## 5. Contrôles effectués
- 50 badges prédéfinis ; 50 titres uniques.
- 4 groupes de compétence auparavant sous-dotés disposent maintenant d'au moins deux questions distinctes.
- 904 questions au total dans les quatre matières.
- 249 sections de leçons conservées.
- Un seul pied de page principal dans le DOM de l'application.
- Trois blocs JavaScript soumis à `node --check`.
- JSON des quatre banques parsé et contrôlé.
- Intégrité de l'archive ZIP vérifiée.

## 6. Limites
Les tests sont statiques et ciblés. L'authentification Supabase réelle, la synchronisation multi-appareils, les badges sur un profil de test, le rendu des quatre nouveaux exercices dans le navigateur, l'impression des fiches et les parcours sur appareils mobiles restent à valider après déploiement. Aucun appel au correcteur OpenAI n'a été effectué.
