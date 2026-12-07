# Audit du format long de français — V15.89.0

## Constat initial
Le générateur du format long sélectionnait 10 questions d’écoute et 10 questions génériques de lecture au premier bloc. Malgré le libellé « récit de fiction », aucun support narratif n’était nécessairement associé à ces questions. Le second bloc sélectionnait un dossier documentaire, des questions de langue et des tâches de rédaction.

## Correction appliquée
- Le bloc 1 conserve 10 questions d’écoute.
- Il intègre désormais 6 questions liées à l’un des récits de fiction originaux, avec le récit complet affiché comme support.
- Il conserve 4 questions de lecture générale pour diversifier les opérations de compréhension.
- Le bloc 2 est explicitement présenté comme « Dossier informatif et écriture » : dossier multi-documents, tâches de langue et questions de rédaction.
- La sélection conserve 40 questions au total et le découpage 20 + 20, avec pause entre les blocs.
- Les questions rédigées restent de type `written` : l’auto-évaluation est informative et la validation reste conditionnée à la correction IA obligatoire.

## Limites et points de vigilance
- La durée de 100 minutes par bloc est un paramétrage de simulation de l’application ; cet audit ne la présente pas comme une reproduction certifiée du minutage officiel.
- La sélection aléatoire du récit et du dossier documentaire reste en place.
- Aucun compte, profil, progression, barème source, corrigé, endpoint, Supabase ou politique RLS n’a été modifié.
- Aucun test de navigateur, appel réel à OpenAI, test authentifié Supabase ou test E2E n’a été exécuté.

## Conclusion
Le contenu affiché correspond maintenant au découpage annoncé : écoute et récit au premier bloc, dossier informatif et écriture au second. La répartition du premier bloc est explicitée pour éviter de laisser croire que les 10 questions de lecture portent toutes sur le récit.
