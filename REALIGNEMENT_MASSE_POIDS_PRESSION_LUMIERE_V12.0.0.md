# Réalignement du chapitre Énergie : masse, poids, pression et lumière — V12.0.0

## Périmètre et méthode

Base : archive complète V11.9.0. Périmètre : chapitre `energie`, ses 23 activités, les 8 sections théoriques existantes et les métadonnées associées. Les identifiants des activités ont été conservés. Les références CE1D historiques et le référentiel Socles ont été distingués des nouveaux référentiels du tronc commun : le guide officiel CE1D 2023 indique que l’épreuve certifie les compétences décrites dans les Socles ; le référentiel tronc commun S2 ne doit donc pas être substitué automatiquement au cadre CE1D de la cohorte visée.

## Conclusions documentaires

- Le référentiel Socles de troisième étape identifie les notions de forces, actions réciproques, relation masse/poids et pression force/surface. Les guides CE1D historiques et leur classement thématique confirment que la relation masse/poids et la pression sur les solides/pression atmosphérique ont déjà été évaluées.
- Les notions de lumière et de son figurent dans les documents de sciences, mais elles ne sont pas au cœur des items CE1D récents classés par le SeGEC. L’exercice lumineux a donc été conservé comme complément de culture scientifique, avec priorité basse.
- La réfraction n’est pas identifiée comme un attendu prioritaire explicite dans les documents consultés. Elle a été retirée de l’exercice de révision ciblé.
- La vitesse `v = d/t` ne constituait pas un attendu identifié dans la matrice Socles du chapitre Énergie. L’activité est réaffectée à la relation masse/poids, plus directement pertinente.

## Modifications pédagogiques

### Théorie
- Section 5 complétée : caractéristiques et représentation d’une force ; masse, balance, kg et invariabilité ; poids, dynamomètre, N, formule `G = m × g`, valeur terrestre `g = 9,81 N/kg`, variation du poids selon l’astre ; actions réciproques.
- Nouvelle section 9 : pression sur les solides (`p = F/S`, Pa = N/m², rôle de la surface de contact), pression atmosphérique, agitation moléculaire, baromètre, anticyclone/dépression et distinction météo/climat.
- Section 6 reformulée comme repère complémentaire sur la source lumineuse, l’objet éclairé, la propagation rectiligne, l’ombre et le son.
- Méthode, exemple guidé, erreur fréquente et vérification de fin de leçon mis à jour.

### Exercices
- `energie-var05` : le calcul de vitesse est remplacé par une réponse construite sur le poids d’une valise de 2 kg sur Terre (`G = 2 × 9,81 = 19,62 N`) et la distinction masse/poids sur la Lune. Barème d’autoévaluation de 5 points ; texte libre non corrigé automatiquement.
- `energie-q015` : le QCM redondant sur l’interrupteur est remplacé par un calcul numérique de pression (`100 N / 0,01 m² = 10 000 Pa`). L’interrupteur reste abordé dans `energie-q012` et la théorie du circuit.
- `energie-q010` : le QCM redondant sur la transformation électrique en lumière est remplacé par une vérification du caractère omnidirectionnel de la pression atmosphérique. La transformation électrique en lumière reste évaluée dans `energie-q002`.
- `energie-var07` : l’association optique ne demande plus la réfraction ; elle porte sur source lumineuse, objet éclairé, propagation rectiligne et ombre. Priorité basse, comme complément.
- Priorités internes des 23 activités rééquilibrées. Elles constituent un outil éditorial de révision et ne sont pas des priorités officielles de la FWB.
- Domaine taxonomique des 23 questions harmonisé sur `energie`.

## Inventaire après modification

- 23 activités conservées, 23 identifiants uniques.
- Formats : 14 QCM, 2 associations, 1 réponse numérique/textuelle et 6 réponses rédigées (les comptes sont établis sur les types déclarés après transformation).
- Répartition des priorités internes : 6 très hautes, 12 hautes, 4 moyennes, 1 basse.

## Limites et précautions

- Le référentiel officiel CE1D public le plus récent consulté confirme l’usage des Socles dans les guides de passation. Les consignes détaillées de la session CE1D 2027 ne sont pas encore disponibles au moment de cet audit ; le cadrage devra être revérifié dès leur publication.
- Les calculs de poids et de pression sont conçus sans conversion d’unités. Le texte de la question sur le poids précise la valeur de `g` et le calcul attendu ; aucune calculatrice n’est nécessaire pour `2 × 9,81`.
- Les réponses rédigées sont accompagnées d’une autoévaluation critériée ; elles ne sont pas présentées comme automatiquement corrigées.

## Intégrité

- Identifiants `energie-var05`, `energie-q015` et `energie-var07` conservés.
- 23 activités dans le chapitre Énergie.
- Aucun autre chapitre ni aucune autre matière modifiés dans `DATA`.
- Aucune modification Supabase ni donnée élève.
- Contrôles statiques à effectuer après sérialisation ; aucun test navigateur réel n’est revendiqué.
