---
statut: brouillon
para: projet
domaines:
- recherche
auteurs:
- Michaël Launay
- Sergio Arbarviro
confidentialite: publique
publication:
- notes-publiques
rag: true
titre: 'rKA Scénario 31 : Sélectionner une Proposition d''Action'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario de sélection d''une Proposition d''Action par la communauté : le vote sur la Proposition d''Action est permanent ; c''est la satisfaction des quatre conditions fixées dans le scénario (nombre de Jetons de Priorité sur le Problème supérieur ou égal à la valeur de seuil fixée par la Charte, arrivée en tête au Jugement Majoritaire parmi les Propositions d''Action concurrentes répondant à ce Problème, nombre de jugements supérieur ou égal au quorum défini dans la Charte, note médiane au seuil requis par la charte) qui le clôt ; dès qu''elle est constatée \[lors de l''exécution de la tâche de fond / *par un membre*\], le vote est clos, les jugements reçus sont figés, et les conséquences en sont tirées ; les résultats du Jugement Majoritaire s''affichent comme au scénario 20 et chacun peut refaire le calcul ; le résultat du dépouillement est co-signé par plusieurs membres, co-signatures nécessaires à l''enregistrement de la sélection ; les Jetons de Priorité du Problème sont restitués, les anciens participants du groupe sont appelés à rejoindre l''Équipe de mise en œuvre, qui travaille hors de reteKuneAgi ; si aucun n''accepte au terme de la durée fixée par la charte, la Proposition d''Action est désélectionnée puis archivée, et peut être dupliquée ultérieurement (scénario 22) ; la désélection ne déclenche aucun mouvement des Jetons de Priorité, déjà restitués à leurs propriétaires lors de la sélection.'
schema_version: 1
uid: 01M9ZZ9K2PYW7H3T8X5D4QRBMC
date_creation: 2026-12-11
langue: fr
date_modification: 2026-12-21
metadata_verifiees: false
---

# **Sélectionner une Proposition d'Action**

## Résumé

La Proposition d'Action « Louer un garage à vélos mobile à la municipalité », publiée et jugée par la communauté, est sélectionnée : le Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité » a reçu un nombre de Jetons de Priorité supérieur ou égal à la valeur de seuil fixée par la charte, la Proposition d'Action arrive en tête au Jugement Majoritaire parmi toutes les Propositions d'Action concurrentes qui y répondent, elle a reçu un nombre de jugements supérieur ou égal au quorum défini dans la charte, et sa note médiane atteint la note médiane requise par cette même charte. Le vote sur la Proposition d'Action est permanent : tant qu'une seule de ces conditions manque, les membres continuent de porter ou de modifier leurs jugements et d'allouer ou de retirer leurs Jetons de Priorité, et c'est la satisfaction des quatre qui le clôt ; dès qu'elle est constatée \[lors de l'exécution de la tâche de fond / *par un membre*\], le vote est clos, les jugements reçus sont figés, et les conséquences en sont tirées. Les résultats du Jugement Majoritaire sont affichés de la même manière que dans le scénario 20, et tout membre peut refaire le calcul sur son téléphone ou son ordinateur. Le résultat du dépouillement est co-signé par plusieurs membres : leurs co-signatures sont nécessaires pour valider l'enregistrement de la sélection. La Proposition d'Action est enregistrée comme sélectionnée, tous les membres en sont informés, les Jetons de Priorité attribués au Problème sont restitués à leurs propriétaires, et les membres qui étaient participants du groupe de travail à la publication sont appelés à rejoindre l'Équipe de mise en œuvre. Émile, Fatou et Gerhard l'acceptent : leurs pseudonymes sont inscrits dans la liste des membres de l'Équipe de mise en œuvre, qui travaille dans un cadre autre que reteKuneAgi. Si aucun ancien participant n'accepte au terme de la durée fixée par la charte, la Proposition d'Action est désélectionnée, puis archivée : elle pourra être dupliquée ultérieurement (scénario 22). La désélection ne déclenche aucun mouvement des Jetons de Priorité : restitués à leurs propriétaires lors de la sélection, ils restent à leur disposition.

## Acteurs en jeu

- **Émile, Fatou et Gerhard** : membres qui étaient participants du groupe de travail autour de la Proposition d'Action « Louer un garage à vélos mobile à la municipalité » lorsque celle-ci a été publiée.
- **Driss** : membre de la communauté.
- **Application reteKuneAgi** : constate les conditions de sélection, informe, enregistre, archive.
- **Dépôt de communauté** : porte le Problème, la Proposition d'Action, les Jetons de Priorité, les jugements et la liste de l'Équipe de mise en œuvre.

## Prérequis

- La Proposition d'Action a été publiée par son groupe de travail (scénario 21) et validée par le contrôle de conformité (scénario 47).
- Les membres ont priorisé le Problème par leurs Jetons de Priorité (scénario 30a) et jugé les Propositions d'Action concurrentes au Jugement Majoritaire (scénario 30b).
- La charte fixe la valeur de seuil de Jetons de Priorité sur le Problème, le quorum de jugements, la note médiane requise, le nombre de co-signatures nécessaires pour valider l'enregistrement de la sélection et la durée laissée aux anciens participants du groupe de travail pour rejoindre l'Équipe de mise en œuvre (valeurs par défaut du Glossaire métier).

## Étapes du scénario

1. Le vote sur la Proposition d'Action (scénario 30b) est permanent : c'est la satisfaction des quatre conditions fixées dans ce scénario qui le clôt. Ces quatre conditions sont : (1) le Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité » a reçu un nombre de Jetons de Priorité supérieur ou égal à la valeur de seuil fixée par la Charte de la communauté (valeur par défaut du Glossaire métier) ; (2) la Proposition d'Action « Louer un garage à vélos mobile à la municipalité » arrive en tête au Jugement Majoritaire parmi toutes les Propositions d'Action concurrentes pour répondre à ce Problème ; (3) elle a reçu un nombre de jugements supérieur ou égal au quorum défini dans la Charte (valeur par défaut du Glossaire métier) ; et (4) elle a reçu une note médiane supérieure ou égale à la note médiane requise par cette même Charte (valeur par défaut du Glossaire métier). Tant qu'une seule de ces conditions manque, le vote reste ouvert : les membres continuent de porter ou de modifier leurs jugements (scénario 30b) et d'allouer ou de retirer leurs Jetons de Priorité (scénario 30a).
2. Dès que la satisfaction de ces quatre conditions est constatée \[lors de l'exécution de la tâche de fond / *par un membre*\], le vote est clos, les jugements reçus sont figés, plus aucun ne pouvant être porté ni modifié (scénario 30b), les résultats du Jugement Majoritaire sont affichés de la même manière que dans le scénario 20, et tout membre peut refaire le calcul sur son propre téléphone ou ordinateur.
3. Le résultat du dépouillement est co-signé par plusieurs membres de la communauté, au nombre fixé par la charte (3 par défaut, Glossaire métier) : leurs co-signatures sont nécessaires pour valider l'enregistrement de la sélection. Le système réalise alors les opérations suivantes : il enregistre la Proposition d'Action comme sélectionnée ; il informe tous les membres de la communauté de ce résultat ; il informe les membres qui étaient participants du groupe de travail lorsque celui-ci a publié cette Proposition d'Action qu'ils ont l'option de participer à son Équipe de mise en œuvre ; il restitue à son propriétaire chacun des Jetons de Priorité qui avaient été attribués au Problème.
4. Émile, Fatou et Gerhard, qui faisaient partie du groupe de travail lorsque la Proposition d'Action a été publiée, acceptent de participer à cette Équipe de mise en œuvre. Leurs pseudonymes sont inscrits dans la liste des membres de l'Équipe de mise en œuvre.
5. L'Équipe de mise en œuvre travaille dans un cadre autre que reteKuneAgi, par exemple un espace de travail partagé comme NextCloud : l'unique objet de reteKuneAgi est d'élaborer et de sélectionner les actions engageant les ressources d'un collectif, pas de les réaliser une fois sélectionnées. L'Équipe utilise également un autre canal pour diffuser l'information sur la réalisation ultérieure de la Proposition d'Action.
6. \[Le système compare la date actuelle fournie par l'horloge commune avec la date où la Proposition d'Action a été sélectionnée et, la différence étant supérieure à la durée fixée dans la charte, constate qu'aucun ancien participant au groupe n'a accepté de faire partie de l'Équipe de mise en œuvre / *Si aucun ancien participant au groupe n'accepte de faire partie de l'Équipe de mise en œuvre au terme de la durée fixée par la Charte (7 jours par défaut, Glossaire métier), Driss demande à désélectionner la Proposition d'Action. Le système vérifie que les conditions de désélection sont bien satisfaites. Si c'est le cas,*\] le système : (1) enregistre la Proposition d'Action comme désélectionnée ; (2) informe tous les membres de la communauté de ce résultat ; (3) archive la Proposition d'Action. Elle pourra être dupliquée ultérieurement (scénario 22). La désélection ne déclenche aucun mouvement des Jetons de Priorité : restitués à leurs propriétaires lors de la sélection, ils restent à leur disposition.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant S as Application reteKuneAgi
    participant C as Dépôt de communauté
    participant M as Membres de la communauté
    participant EFG as Émile, Fatou et Gerhard
    participant Dr as Driss
    S->>C: Constate les quatre conditions (jetons sur le Problème, meilleure médiane, quorum de jugements, seuil requis)
    C-->>M: Vote clos, jugements figés, résultats affichés comme au scénario 20
    M->>C: Co-signent le résultat du dépouillement, validant l'enregistrement de la sélection
    C->>EFG: Proposent de rejoindre l'Équipe de mise en œuvre
    C->>M: Restituent les Jetons de Priorité du Problème à leurs propriétaires
    EFG-->>C: Acceptent, pseudonymes inscrits dans la liste de l'Équipe de mise en œuvre
    alt Aucun ancien participant n'a rejoint l'Équipe au terme de la durée fixée par la charte
        Dr->>S: Demande la désélection de la Proposition d'Action
        S->>C: Vérifie les conditions, enregistre la désélection, archive la Proposition d'Action
        C-->>M: Proposition d'Action désélectionnée et archivée, Jetons de Priorité inchangés, duplicable ultérieurement (scénario 22)
    end
```

Ce diagramme illustre le mécanisme complet de la sélection : aucune personne ne décide, le vote est permanent et la sélection est la conséquence vérifiable de la satisfaction des quatre conditions posées par la charte, les résultats du Jugement Majoritaire s'affichant comme au scénario 20 et chacun pouvant refaire le calcul sur son téléphone ou son ordinateur. Le résultat du dépouillement est ensuite co-signé par plusieurs membres, leurs co-signatures étant nécessaires à l'enregistrement de la sélection. La restitution des Jetons de Priorité ferme la boucle ouverte au scénario 30a : le Problème étant tranché, ses jetons reviennent à leurs propriétaires pour d'autres priorités. L'Équipe de mise en œuvre marque la frontière du logiciel : reteKuneAgi s'arrête à la sélection de l'action, sa réalisation se fait ailleurs, dans un cadre et sur un canal choisis par l'Équipe. Et l'échec est prévu : sans Équipe de mise en œuvre au terme de la durée fixée par la charte, la Proposition d'Action est désélectionnée et archivée, son contenu restant duplicable (scénario 22) : rien ne se perd, tout peut recommencer. Et la désélection ne déclenche aucun mouvement des Jetons de Priorité : restitués lors de la sélection, ils restent acquis à leurs propriétaires.

Cas d'utilisation : « Soutenir et sélectionner ». Retour à l'analyse : [[rKA Analyse]].