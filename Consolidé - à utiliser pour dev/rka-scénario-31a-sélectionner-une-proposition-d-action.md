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
titre: 'rKA Scénario 31a : Sélectionner une Proposition d''Action'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario de sélection d''une Proposition d''Action par la communauté : le vote sur la Proposition d''Action est permanent ; c''est la satisfaction des cinq conditions fixées dans le scénario (nombre de Jetons de Priorité sur le Problème supérieur ou égal à la valeur de seuil fixée par la Charte, arrivée en tête au Jugement Majoritaire parmi les Propositions d''Action concurrentes répondant à ce Problème selon la règle R, qui retient le plus grand des nombres de jugements reçus par les Propositions d''Action en concurrence et affecte aux autres des abstentions valant mentions à rejeter à hauteur de la différence, nombre de jugements supérieur ou égal au quorum défini dans la Charte, note médiane au seuil requis par la charte, absence de désélection par manque d''Équipe de mise en œuvre (scénario 31b)) qui le clôt ; dès qu''elle est constatée \[lors de l''exécution de la tâche de fond / *par Driss, membre*\], le vote est clos, les jugements reçus sont figés, et les conséquences en sont tirées ; les résultats du Jugement Majoritaire, calculés selon la règle R, s''affichent comme au scénario 20 et chacun peut refaire le calcul ; le résultat du dépouillement est co-signé par plusieurs membres, co-signatures nécessaires à l''enregistrement de la sélection ; les Jetons de Priorité du Problème sont restitués à leurs propriétaires, les anciens participants du groupe sont informés de l''option de rejoindre l''Équipe de mise en œuvre (scénario 31b) ; le Problème reste ouvert à de nouveaux Jetons de Priorité et, si les cinq conditions sont réunies à nouveau pour une autre Proposition d''Action, le statut de sélectionnée lui est transféré.'
schema_version: 1
uid: 01M9ZZ9K2PYW7H3T8X5D4QRBMC
date_creation: 2026-12-11
langue: fr
date_modification: 2026-12-23
metadata_verifiees: false
---

# **Sélectionner une Proposition d'Action**

## Résumé

La Proposition d'Action « Louer un garage à vélos mobile à la municipalité », publiée et jugée par la communauté, est sélectionnée : le Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité » a reçu un nombre de Jetons de Priorité supérieur ou égal à la valeur de seuil fixée par la charte, la Proposition d'Action arrive en tête au Jugement Majoritaire, calculé selon la règle R, parmi toutes les Propositions d'Action concurrentes qui y répondent, elle a reçu un nombre de jugements supérieur ou égal au quorum défini dans la charte, sa note médiane atteint la note médiane requise par cette même charte, et elle n'a pas été désélectionnée par manque d'Équipe de mise en œuvre (scénario 31b). Le vote sur la Proposition d'Action est permanent : tant qu'une seule de ces conditions manque, les membres continuent de porter ou de modifier leurs jugements et d'allouer ou de retirer leurs Jetons de Priorité, et c'est la satisfaction des cinq qui le clôt ; dès qu'elle est constatée \[lors de l'exécution de la tâche de fond / *par Driss, membre*\], le vote est clos, les jugements reçus sont figés, et les conséquences en sont tirées. La règle R retient le plus grand des nombres de jugements reçus par les Propositions d'Action en concurrence ; chaque Proposition d'Action dont le nombre de jugements reçus est inférieur se voit affecter un nombre d'abstentions (et donc de mentions « à rejeter ») égal à la différence entre le nombre de jugements pris en compte et le nombre de jugements reçus par cette Proposition d'Action. Les résultats du Jugement Majoritaire, calculés selon cette règle, sont affichés de la même manière que dans le scénario 20, et tout membre peut refaire le calcul sur son téléphone ou son ordinateur. Le résultat du dépouillement est co-signé par plusieurs membres : leurs co-signatures sont nécessaires pour valider l'enregistrement de la sélection. La Proposition d'Action est enregistrée comme sélectionnée, tous les membres en sont informés, les Jetons de Priorité alloués au Problème sont restitués à leurs propriétaires, et les membres qui étaient participants du groupe de travail à la publication sont informés de l'option de rejoindre l'Équipe de mise en œuvre (scénario 31b). Le Problème reste ouvert à de nouveaux Jetons de Priorité, les Propositions d'Action qui lui sont rattachées conservent les jugements portés sur elles, et les cinq conditions de sélection restent valides : si elles sont réunies à nouveau pour une Proposition d'Action différente de celle précédemment sélectionnée, le statut de Proposition d'Action sélectionnée est transféré à la nouvelle, et le système réalise les mêmes opérations que lors de la sélection précédente.

## Acteurs en jeu

- **Driss** : membre de la communauté.
- **Membres de la communauté** : jugent les Propositions d'Action, allouent leurs Jetons de Priorité et co-signent le résultat du dépouillement.
- **Application reteKuneAgi** : constate les conditions de sélection, informe, enregistre.
- **Dépôt de communauté** : porte le Problème, la Proposition d'Action, les Jetons de Priorité et les jugements.

## Prérequis

- La Proposition d'Action a été publiée par son groupe de travail (scénario 21) et validée par le contrôle de conformité (scénario 47).
- Les membres ont priorisé le Problème par leurs Jetons de Priorité (scénario 30a) et jugé les Propositions d'Action concurrentes au Jugement Majoritaire (scénario 30b).
- La charte fixe la valeur de seuil de Jetons de Priorité sur le Problème, le quorum de jugements, la note médiane requise et le nombre de co-signatures nécessaires pour valider l'enregistrement de la sélection (valeurs par défaut du Glossaire métier).

## Étapes du scénario

1. Le vote sur la Proposition d'Action (scénario 30b) est permanent : c'est la satisfaction des cinq conditions fixées dans ce scénario qui le clôt. Ces cinq conditions sont : (1) le Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité » a reçu un nombre de Jetons de Priorité supérieur ou égal à la valeur de seuil fixée par la Charte de la communauté (valeur par défaut du Glossaire métier) ; (2) la Proposition d'Action « Louer un garage à vélos mobile à la municipalité » arrive en tête au Jugement Majoritaire parmi toutes les Propositions d'Action concurrentes pour répondre à ce Problème, en utilisant la règle R décrite ci-dessous ; (3) elle a reçu un nombre de jugements supérieur ou égal au quorum défini dans la Charte (valeur par défaut du Glossaire métier) ; et (4) elle a reçu une note médiane supérieure ou égale à la note médiane requise par cette même Charte (valeur par défaut du Glossaire métier) ; et (5) elle n'a pas été désélectionnée par manque d'Équipe de mise en œuvre (scénario 31b). Règle R : le nombre de jugements pris en compte est le plus grand des nombres de jugements reçus par les Propositions d'Action en concurrence ; chaque Proposition d'Action dont le nombre de jugements reçus est inférieur se voit affecter un nombre d'abstentions (et donc de mentions « à rejeter ») égal à la différence entre le nombre de jugements pris en compte et le nombre de jugements reçus par cette Proposition d'Action. Tant qu'une seule de ces conditions manque, le vote reste ouvert : les membres continuent de porter ou de modifier leurs jugements (scénario 30b) et d'allouer ou de retirer leurs Jetons de Priorité (scénario 30a).
2. Dès que la satisfaction de ces cinq conditions est constatée \[lors de l'exécution de la tâche de fond / *par Driss, membre*\], le vote est clos, les jugements reçus sont figés, plus aucun ne pouvant être porté ni modifié (scénario 30b), les résultats du Jugement Majoritaire sont calculés selon la règle R et affichés de la même manière que dans le scénario 20, et tout membre peut refaire le calcul sur son propre téléphone ou ordinateur.
3. Le résultat du dépouillement est co-signé par plusieurs membres de la communauté, au nombre fixé par la charte (3 par défaut, Glossaire métier) : leurs co-signatures sont nécessaires pour valider l'enregistrement de la sélection. Le système réalise alors les opérations suivantes : il enregistre la Proposition d'Action comme sélectionnée ; il informe tous les membres de la communauté de ce résultat ; il informe les membres qui étaient participants du groupe de travail lorsque celui-ci a publié cette Proposition d'Action qu'ils ont l'option de participer à son Équipe de mise en œuvre (scénario 31b) ; il restitue à son propriétaire chacun des Jetons de Priorité qui avaient été alloués au Problème.
4. Le Problème reste ouvert à de nouveaux Jetons de Priorité, les Propositions d'Action qui lui sont rattachées conservent les jugements portés sur elles, et les cinq conditions de sélection restent valides. Si elles sont réunies à nouveau et aboutissent à la sélection d'une Proposition d'Action différente de celle précédemment sélectionnée, le statut de Proposition d'Action sélectionnée est transféré de la précédente Proposition d'Action à la nouvelle, et le système réalise alors les mêmes opérations que lors de la sélection de la précédente.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant S as Application reteKuneAgi
    participant C as Dépôt de communauté
    participant M as Membres de la communauté
    participant EFG as Émile, Fatou et Gerhard
    S->>C: Constate les cinq conditions (jetons sur le Problème, classement selon la règle R, quorum de jugements, seuil requis, absence de désélection)
    C-->>M: Vote clos, jugements figés, résultats calculés selon la règle R et affichés comme au scénario 20
    M->>C: Co-signent le résultat du dépouillement, validant l'enregistrement de la sélection
    C->>EFG: Informent de l'option de rejoindre l'Équipe de mise en œuvre (scénario 31b)
    C->>M: Restituent les Jetons de Priorité du Problème à leurs propriétaires
```

Ce diagramme illustre le mécanisme complet de la sélection : aucune personne ne décide, le vote est permanent et la sélection est la conséquence vérifiable de la satisfaction des cinq conditions posées, les résultats du Jugement Majoritaire, calculés selon la règle R, s'affichant comme au scénario 20 et chacun pouvant refaire le calcul sur son téléphone ou son ordinateur. La règle R retient le plus grand des nombres de jugements reçus par les Propositions d'Action en concurrence, et celles qui en ont reçu moins reçoivent des abstentions, valant mentions « à rejeter », à hauteur de la différence. Le résultat du dépouillement est ensuite co-signé par plusieurs membres, leurs co-signatures étant nécessaires à l'enregistrement de la sélection. La restitution des Jetons de Priorité ferme la boucle ouverte au scénario 30a : le Problème étant tranché, ses jetons reviennent à leurs propriétaires pour d'autres priorités. Mais le Problème reste ouvert : de nouveaux Jetons de Priorité peuvent lui être alloués, les jugements portés sur les Propositions d'Action qui lui sont rattachées sont conservés et les cinq conditions restent valides ; si elles se réunissent à nouveau pour une autre Proposition d'Action, le statut de sélectionnée est transféré : c'est la communauté qui, par ses jugements et ses jetons, peut changer d'avis. La mise en œuvre de la Proposition d'Action sélectionnée, et sa désélection faute d'Équipe de mise en œuvre, font l'objet du scénario 31b.

Cas d'utilisation : « Soutenir et sélectionner ». Retour à l'analyse : [[rKA Analyse]].