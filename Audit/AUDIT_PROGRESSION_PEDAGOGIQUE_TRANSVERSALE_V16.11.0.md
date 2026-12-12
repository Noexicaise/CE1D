# Audit transversal des progressions pédagogiques — V16.11.0

Date : 7 décembre 2026  
Périmètre : structure des cours, titres et contenus des sections, exemples/méthodes/vérifications et ordre actuel des chapitres dans `DATA` pour les quatre matières.

## 1. Résultat exécutif

Les quatre matières présentent des progressions internes généralement lisibles, mais l’ordre des chapitres n’est pas partout un parcours de prérequis strict. L’application ne déclare pas de graphe formel de dépendances entre chapitres : la présente revue établit donc des liens pédagogiques plausibles à partir des contenus visibles, sans prétendre mesurer la maîtrise réelle des élèves.

**Point prioritaire en mathématiques :** le chapitre Fractions apparaît après Grandeurs/proportionnalité alors que certaines applications de proportionnalité, de pourcentages et de partages peuvent mobiliser les fractions. Il faut au minimum un rappel/renvoi explicite vers les fractions avant ces applications. Le déplacement global du chapitre n’est pas effectué dans cette version, afin de ne pas bouleverser les habitudes de navigation sans validation de l’impact UX.

Autres points à traiter progressivement :
- Français : relier explicitement les outils de grammaire/conjugaison/orthographe à la relecture des productions ; maintenir le vocabulaire comme outil transversal.
- Sciences : réactiver la démarche scientifique dans chaque chapitre ; relier les états de l’eau au chapitre Matière ; clarifier la segmentation du chapitre Énergie, qui regroupe plusieurs domaines.
- Néerlandais : travailler vocabulaire et grammaire en spirale ; rendre visibles les renvois de zinsbouw et woordenschat dans les productions CE1D.

## 2. Lecture par matière

### Français
La compréhension de lecture, la grammaire et la conjugaison précèdent les chapitres de réinvestissement orthographique et rédactionnel : cette organisation est globalement cohérente. La compréhension à l’écoute peut progresser en parallèle de la lecture. Les chapitres Organisation et Vocabulaire sont transversaux : ils ne devraient pas être perçus comme des blocs à maîtriser uniquement en fin de parcours. Les accords du participe passé et les relatives demandent des rappels ciblés des notions de fonction, d’auxiliaire et d’accord.

### Mathématiques
Numération puis calcul puis algèbre constituent une base logique. Géométrie et solides sont cohérents, avec des retours de notions à l’intérieur de Géométrie qui méritent une vérification de séquençage. Grandeurs/proportionnalité est riche et mobilise calcul, fractions et conversions. Le placement actuel de Fractions après Proportion est le principal risque de dépendance inversée. Statistiques précède Probabilités de manière pertinente pour interpréter des fréquences, à condition de ne pas transformer le dénombrement en combinatoire formelle non enseignée.

### Sciences
La démarche scientifique en premier constitue un choix structurant, à condition qu’elle soit réinvestie dans les chapitres disciplinaires. Les chapitres Vivant, Matière, Air-eau-sol, Environnement et Histoire présentent une progression exploitable. Des liens doivent être rendus visibles entre Matière et Air-eau-sol (états, masse, volume) et entre Vivant et Corps humain. Le chapitre Énergie est particulièrement hétérogène (énergie, électricité, forces, lumière/son, chaleur, pression) : une segmentation en sous-parties ou des repères visuels peut améliorer la lisibilité sans nécessairement créer de nouveaux chapitres.

### Néerlandais
Les bases de conjugaison et de vocabulaire, puis l’ordre des mots, offrent un socle pour les compétences réceptives et productives. Le vocabulaire doit cependant être réactivé dès le début et dans toutes les tâches, pas seulement traité comme un chapitre isolé. Les chapitres CE1D de lecture et d’écriture sont cohérents après les bases, mais gagneraient à afficher des renvois explicites vers les structures de phrases, la négation et le lexique. Écoute, lecture, expression orale et interaction doivent aussi se développer en parallèle.

## 3. Décisions pour cette version

- Aucun déplacement de chapitre : l’ordre actuel peut aussi refléter les domaines de navigation et non un parcours obligatoire.
- Aucun exercice, corrigé, barème, score, compétence, profil, progression élève, configuration Supabase/RLS ou intégration OpenAI modifié.
- Création d’une matrice exhaustive des 35 chapitres et d’un script de contrôle reproductible.
- Les points de vigilance sont des recommandations de conception à valider avec les attendus effectivement enseignés ; ils ne sont pas assimilés à des erreurs certaines.

## 4. Limites et suites

Cet audit est une revue structurelle et didactique du contenu actuellement embarqué. Il ne remplace ni une validation par les enseignants, ni une comparaison complète avec les programmes officiels de chaque discipline, ni des tests auprès d’élèves. Il ne démontre pas qu’un élève maîtrise un prérequis.

Prochaine étape recommandée : rendre visibles dans l’interface les prérequis et les renvois entre chapitres, en commençant par Fractions → Proportion en mathématiques et par les rappels de langue dans les productions de français et de néerlandais. Ensuite, réaliser l’audit transversal des indicateurs de réussite demandé précédemment, pour vérifier qu’ils mesurent les compétences réellement travaillées.
