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
titre: 'rKA Scénario 30b : Porter un jugement sur une Proposition d''Action'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario de jugement d''une Proposition d''Action publiée pour un couple (Problème, Proposition d''Action) : Driss, membre, porte un avis mitigé sur la Proposition d''Action « Louer un garage à vélos mobile à la municipalité », qui répond au Problème des vélos, car il a une mauvaise expérience de ces garages à vélos mobiles ; au Jugement Majoritaire, il lui attribue la mention « Passable », l''une des sept mentions, d''« Excellent » à « À rejeter » ; le jugement, un fichier signé par Driss, est stocké sur le compte de Driss et sur le document de la Proposition d''Action ; il peut remplacer son jugement pour ce couple par un nouveau fichier signé jusqu''à la clôture du vote dans le processus de sélection de ce couple (scénario 31a) ; un jugement porté pour un Problème n''est jamais réutilisé pour un autre. Les jugements réels courants sont distingués des mentions synthétiques de R dans les vues du scénario 31a pour le même couple. Ils restent provisoires hors ligne et ne produisent un effet dans le décompte effectif de ce couple que dans une vue de sélection certifiée ; le vote se clôt par le certificat `3X > 2C`, sous l''hypothèse `3B < C`, et non par le seul dossier candidat ; chaque jugement ou remplacement accepté a un reçu signé et une entrée de journal, avec recours et correction des omissions prouvées par le scénario 31a.'
schema_version: 1
uid: 01M9ZZ8F5NXR2K9C7T4WQ3HBDM
date_creation: 2026-12-11
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Porter un jugement sur une Proposition d'Action**

## Résumé

La Proposition d'Action « Louer un garage à vélos mobile à la municipalité », qui répond au Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité », a été publiée par son groupe de travail et est soumise au jugement de la communauté pour ce Problème. Driss a un avis mitigé sur cette Proposition d'Action pour répondre à ce Problème, car il a une mauvaise expérience de ces garages à vélos mobiles. Il la juge au Jugement Majoritaire et lui attribue la mention « Passable ». Le jugement de Driss est propre au couple `(Problème, Proposition d'Action)` et stocké sur son compte et sur le document de la Proposition d'Action. Il peut remplacer son jugement pour ce couple par un nouveau fichier signé jusqu'à la clôture certifiée du vote dans le processus de sélection de ce couple (scénario 31a). Tant que cette clôture n’a pas eu lieu, le jugement et ses remplacements sont échangeables hors ligne avec le statut provisoire. Un remplacement postérieur à la constitution d’un dossier candidat pour ce couple alimente une nouvelle vue et une nouvelle époque sans modifier ce dossier.

Chaque jugement porte un identifiant stable, les références du membre, du Problème et de la Proposition d'Action et, en cas de remplacement, la référence du jugement remplacé. Les vues du scénario 31a ne retiennent que le jugement courant de chaque triplet `(membre, Problème, Proposition d'Action)`, selon [[rKA Dossiers de calcul et seuils entiers]]. Les jugements recueillis pour P ne servent pas à Q : un même membre porte un jugement distinct pour chaque couple, et une même Proposition peut recevoir des mentions différentes selon le Problème. Les mentions synthétiques éventuellement calculées ensuite par la règle R ne sont pas des jugements réels. Ce scénario ne définit aucun quorum local et n’exige aucun certificat individuel pour signer un jugement. Le jugement ne produit toutefois un effet dans le décompte effectif de la sélection de ce couple que lorsqu’il est inclus dans une vue de sélection certifiée selon [[rKA Coordination des vues et certificats de quorum]].

Chaque jugement ou remplacement accepté est inscrit dans le journal `rKA-journal-scrutin-v1` du couple et donne lieu à un reçu signé `rKA-recu-acte-v1`, selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. Ces reçus ne créent aucun certificat individuel. Le Vérificateur rapproche reçus, journal et jugements courants retenus dans la vue du scénario 31a. Une omission prouvée d'un jugement valide reçu dans les temps est corrigée par un nouveau dossier qui supplée l'ancien et, si une sélection a déjà été certifiée, par une nouvelle vue, une époque supérieure et un nouveau certificat du scénario 31a. Un remplacement réellement tardif alimente seulement une vue ultérieure.

## Acteurs en jeu

- **Driss** : le membre qui juge la Proposition d'Action pour le Problème considéré, indépendamment de tout autre Problème auquel elle répond.
- **Application reteKuneAgi** : affiche le couple `(Problème, Proposition d'Action)`, propose les mentions du Jugement Majoritaire et prépare le fichier signé portant les références des deux.
- **Dépôt de communauté** : porte le compte de Driss, le document de la Proposition d'Action et les jugements distingués par couple.

## Prérequis

- Driss est membre de la Coopérative des Tilleuls (scénarios 2, puis 3a ou 3b).
- La Proposition d'Action a été publiée par son groupe de travail (scénario 21) et validée par le contrôle de conformité (scénario 47).
- Le jugement est porté pour le couple `(Problème, Proposition d'Action)` examiné. Tout autre Problème Q auquel la même Proposition répond nécessite un jugement distinct, même pour le même membre.

## Étapes du scénario

1. Driss ouvre le couple formé par le Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité » et la Proposition d'Action « Louer un garage à vélos mobile à la municipalité », publiée et soumise au jugement de la communauté pour ce Problème.
2. Il a un avis mitigé sur cette Proposition d'Action pour répondre à ce Problème : il a une mauvaise expérience de ces garages à vélos mobiles. Son appréciation pour un autre Problème pourrait être différente.
3. Au Jugement Majoritaire, il lui attribue la mention « Passable » pour ce couple, l'une des sept que la charte définit (valeurs par défaut du Glossaire métier : Excellent, Très bien, Bien, Assez bien, Passable, Insuffisant, À rejeter), la même échelle que pour les amendements (scénario 19).
4. L'application crée le fichier du jugement, signé par Driss, avec un identifiant stable et les références du membre, du Problème, de la Proposition d'Action et du processus de sélection de ce couple. Le fichier peut être créé et échangé hors ligne avec le statut provisoire.
5. Le jugement de Driss pour ce couple est stocké sur son compte et sur le document de la Proposition d'Action ; signé, il est consultable par tous les membres de la communauté. Après acceptation, l'autorité ou la copie réceptrice ajoute l'événement au journal `rKA-journal-scrutin-v1` du couple et délivre un reçu signé `rKA-recu-acte-v1` portant les identifiants du couple, l'`acte_id`, la `revision_acte`, l'empreinte du jugement et celle de l'événement. Ces deux emplacements sont des projections de la même série signée du couple et l’affichage distingue le jugement provisoire de sa prise en compte dans une vue certifiée.
6. Tant que le vote de ce couple n'est pas clos par un certificat du scénario 31a, Driss peut remplacer son jugement pour ce couple : l'application crée un nouveau fichier, que Driss signe, stocké sur son compte et sur le document de la Proposition d'Action en remplacement du précédent pour ce couple. Le remplacement conserve le même `acte_id`, incrémente `revision_acte` et reçoit un nouvel événement de journal et un nouveau reçu signé, sans effacer les versions antérieures. Si un dossier candidat est déjà en examen pour ce couple, ce remplacement alimente une nouvelle vue et une nouvelle époque sans modifier le dossier existant ni le jugement porté pour un autre Problème.
7. Le jugement des membres de la communauté pour ce couple guidera la sélection du couple `(Problème, Proposition d'Action)` (scénario 31a), où les cinq conditions permettent d’abord un dossier candidat et où le vote ne se clôt que par le certificat strict `3X > 2C`, sous l’hypothèse `3B < C`. Il n'alimente aucun calcul pour un autre Problème. Après cette clôture certifiée, aucun remplacement réellement tardif ne modifie le dossier clos ; les actes ultérieurs pour ce couple alimentent seulement une vue ultérieure, indépendamment des autres couples. Seule une omission prouvée d'un jugement valide reçu dans les temps ouvre une correction déterministe dans le scénario 31a, avec un nouveau dossier suppléant l'ancien et, si nécessaire, une nouvelle vue, une époque supérieure et un nouveau certificat. Sans reçu ni preuve signée du journal, la réclamation est conservée sans changement automatique.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Dr as Driss
    participant A as Application reteKuneAgi
    participant C as Dépôt de communauté
    Dr->>A: Ouvre le couple Problème, Proposition d'Action
    A->>Dr: Affiche les mentions du Jugement Majoritaire pour ce Problème
    Dr->>A: Attribue la mention Passable pour ce couple
    A->>A: Signe le jugement provisoire pour ce couple
    A->>C: Propose le fichier du jugement pour ce couple
    C-->>Dr: Reçu signé liant couple, acte, révision et événement de journal
    C-->>Dr: Jugement du couple stocké sur son compte et sur le document
    C-->>Dr: Jugement distinct requis pour tout autre Problème
    A->>Dr: Répartition provisoire des mentions du couple mise à jour
    opt Remplacement avant le certificat de sélection du couple (scénario 31a)
        Dr->>A: Choisit une nouvelle mention pour ce couple
        A->>A: Signe le nouveau jugement pour ce couple
        A->>C: Propose le remplacement du couple pour une nouvelle époque
        C-->>Dr: Nouveau jugement du couple stocké aux deux endroits
    end
    opt Omission alléguée après clôture
        Dr->>C: Réclamation avec reçu ou preuve signée du journal
        C->>C: Transmet la preuve au scénario 31a pour recalcul et correction certifiée
    end
```

Ce diagramme illustre la rupture avec KuneReti : là-bas, un membre ne pouvait que soutenir ou rejeter une proposition, deux compteurs qui écrasaient les nuances ; ici, le Jugement Majoritaire accueille l'avis mitigé : Driss dit « Passable » pour ce couple, sans approuver ni rejeter, et la mention médiane de chaque Proposition d'Action pour un Problème départagera celles qui répondent au même Problème (scénario 31a). La dualité de KuneReti est devenue une répartition des tâches : les Jetons de Priorité hiérarchisent les Problèmes (scénario 30a), le Jugement Majoritaire qualifie les Propositions d'Action séparément pour chaque Problème, et personne n'arbitre à la place des membres. Le jugement est un fichier signé, stocké à la fois sur le compte du membre et sur le document de la Proposition d'Action : le premier dit ce que Driss pense de l'action pour ce Problème, le second dit ce qu'elle vaut pour ce Problème, et chaque application recalcule la mention médiane du couple sans y croire sur parole. Les jugements recueillis pour P ne servent pas à Q, même pour le même membre et la même Proposition. Le jugement n'est pas figé pour autant : tant que le vote de ce couple, permanent, n'est pas clos par le certificat de sélection (scénario 31a), Driss peut le remplacer par un nouveau fichier signé pour ce couple ; les calculs locaux restent provisoires et un remplacement postérieur au dossier candidat du couple alimente une nouvelle époque. Après la clôture certifiée, les jugements de cette vue sont figés pour ce couple et les remplacements réellement tardifs alimentent une vue ultérieure, sans figer les jugements des autres couples. Une omission prouvée d'un jugement valide reçu dans les temps reste corrigeable selon le §9 de [[rKA Dossiers de calcul et seuils entiers]] : le scénario 31a recalcule sur un nouveau dossier qui supplée l'ancien et obtient une nouvelle époque et un nouveau certificat lorsque la sélection doit être réexaminée. Les anciens jugements, reçus et dossiers restent conservés.

Cas d'utilisation : « Soutenir et sélectionner ». Retour à l'analyse : [[rKA Analyse]].