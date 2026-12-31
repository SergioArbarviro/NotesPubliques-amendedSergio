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
resume: 'Scénario de jugement d''une Proposition d''Action publiée : Driss, membre, porte un avis mitigé sur la Proposition d''Action « Louer un garage à vélos mobile à la municipalité », qui répond au Problème des vélos, car il a une mauvaise expérience de ces garages à vélos mobiles ; au Jugement Majoritaire, il lui attribue la mention « Passable », l''une des sept mentions, d''« Excellent » à « À rejeter » ; le jugement, un fichier signé par Driss, est stocké sur le compte de Driss et sur le document de la Proposition d''Action ; il peut remplacer son jugement par un nouveau fichier signé jusqu''à la clôture du vote dans le processus de sélection (scénario 31a). Les jugements réels courants sont distingués des mentions synthétiques de R dans les vues du scénario 31a. Ils restent provisoires hors ligne et ne produisent un effet dans le décompte effectif que dans une vue de sélection certifiée ; le vote se clôt par le certificat `3X > 2C`, sous l''hypothèse `3B < C`, et non par le seul dossier candidat.'
schema_version: 1
uid: 01M9ZZ8F5NXR2K9C7T4WQ3HBDM
date_creation: 2026-12-11
langue: fr
date_modification: 2026-12-30
metadata_verifiees: false
---

# **Porter un jugement sur une Proposition d'Action**

## Résumé

La Proposition d'Action « Louer un garage à vélos mobile à la municipalité », qui répond au Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité », a été publiée par son groupe de travail et est soumise au jugement de la communauté. Driss a un avis mitigé sur cette Proposition d'Action, car il a une mauvaise expérience de ces garages à vélos mobiles. Il juge cette Proposition d'Action au Jugement Majoritaire et lui attribue la mention « Passable ». Le jugement de Driss est stocké sur le compte de Driss et sur le document de la Proposition d'Action. Il peut remplacer son jugement par un nouveau fichier signé jusqu'à la clôture certifiée du vote dans le processus de sélection (scénario 31a). Tant que cette clôture n’a pas eu lieu, le jugement et ses remplacements sont échangeables hors ligne avec le statut provisoire. Un remplacement postérieur à la constitution d’un dossier candidat alimente une nouvelle vue et une nouvelle époque sans modifier ce dossier.

Chaque jugement porte un identifiant stable et, en cas de remplacement, la référence du jugement remplacé. Les vues du scénario 31a ne retiennent que le jugement courant de chaque couple `(membre, Proposition d'Action)`, selon [[rKA Dossiers de calcul et seuils entiers]]. Les mentions synthétiques éventuellement calculées ensuite par la règle R ne sont pas des jugements réels. Ce scénario ne définit aucun quorum local et n’exige aucun certificat individuel pour signer un jugement. Le jugement ne produit toutefois un effet dans le décompte effectif d’une sélection que lorsqu’il est inclus dans une vue de sélection certifiée selon [[rKA Coordination des vues et certificats de quorum]].

## Acteurs en jeu

- **Driss** : le membre qui juge la Proposition d'Action.
- **Application reteKuneAgi** : affiche la Proposition d'Action publiée, propose les mentions du Jugement Majoritaire, prépare le fichier signé.
- **Dépôt de communauté** : porte le compte de Driss et le document de la Proposition d'Action.

## Prérequis

- Driss est membre de la Coopérative des Tilleuls (scénarios 2, puis 3a ou 3b).
- La Proposition d'Action a été publiée par son groupe de travail (scénario 21) et validée par le contrôle de conformité (scénario 47).

## Étapes du scénario

1. Driss ouvre la Proposition d'Action « Louer un garage à vélos mobile à la municipalité », publiée et soumise au jugement de la communauté.
2. Il a un avis mitigé sur cette Proposition d'Action : il a une mauvaise expérience de ces garages à vélos mobiles.
3. Au Jugement Majoritaire, il lui attribue la mention « Passable », l'une des sept que la charte définit (valeurs par défaut du Glossaire métier : Excellent, Très bien, Bien, Assez bien, Passable, Insuffisant, À rejeter), la même échelle que pour les amendements (scénario 19).
4. L'application crée le fichier du jugement, signé par Driss, avec un identifiant stable et les références du membre, de la Proposition d'Action et du processus de sélection. Le fichier peut être créé et échangé hors ligne avec le statut provisoire.
5. Le jugement de Driss est stocké sur le compte de Driss et sur le document de la Proposition d'Action ; signé, il est consultable par tous les membres de la communauté. Ces deux emplacements sont des projections de la même série signée et l’affichage distingue le jugement provisoire de sa prise en compte dans une vue certifiée.
6. Tant que le vote n'est pas clos par un certificat du scénario 31a, Driss peut remplacer son jugement : l'application crée un nouveau fichier, que Driss signe, stocké sur son compte et sur le document de la Proposition d'Action en remplacement du précédent. Si un dossier candidat est déjà en examen, ce remplacement alimente une nouvelle vue et une nouvelle époque sans modifier le dossier existant.
7. Le jugement des membres de la communauté guidera la sélection de la Proposition d'Action (scénario 31a), où les cinq conditions permettent d’abord un dossier candidat et où le vote ne se clôt que par le certificat strict `3X > 2C`, sous l’hypothèse `3B < C`. Après cette clôture certifiée, plus aucun jugement ne peut être modifié pour cette sélection ; les actes ultérieurs alimentent seulement une vue ultérieure.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Dr as Driss
    participant A as Application reteKuneAgi
    participant C as Dépôt de communauté
    Dr->>A: Ouvre la Proposition d'Action publiée
    A->>Dr: Affiche les mentions du Jugement Majoritaire
    Dr->>A: Attribue la mention Passable
    A->>A: Signe le jugement provisoire
    A->>C: Propose le fichier du jugement
    C-->>Dr: Jugement stocké sur son compte et sur le document
    A->>Dr: Répartition provisoire des mentions mise à jour
    opt Remplacement avant le certificat de sélection (scénario 31a)
        Dr->>A: Choisit une nouvelle mention
        A->>A: Signe le nouveau jugement
        A->>C: Propose le remplacement pour une nouvelle époque
        C-->>Dr: Nouveau jugement stocké aux deux endroits
    end
```

Ce diagramme illustre la rupture avec KuneReti : là-bas, un membre ne pouvait que soutenir ou rejeter une proposition, deux compteurs qui écrasaient les nuances ; ici, le Jugement Majoritaire accueille l'avis mitigé : Driss dit « Passable », sans approuver ni rejeter, et la mention médiane de chaque Proposition d'Action départagera celles qui répondent au même Problème (scénario 31a). La dualité de KuneReti est devenue une répartition des tâches : les Jetons de Priorité hiérarchisent les Problèmes (scénario 30a), le Jugement Majoritaire qualifie les Propositions d'Action, et personne n'arbitre à la place des membres. Le jugement est un fichier signé, stocké à la fois sur le compte du membre et sur le document de la Proposition d'Action : le premier dit ce que Driss pense, le second dit ce que la Proposition d'Action vaut, et chaque application recalcule la mention médiane sans y croire sur parole. Le jugement n'est pas figé pour autant : tant que le vote, permanent, n'est pas clos par le certificat de sélection (scénario 31a), Driss peut le remplacer par un nouveau fichier signé ; les calculs locaux restent provisoires et un remplacement postérieur au dossier candidat alimente une nouvelle époque. Après la clôture certifiée, les jugements de cette vue sont figés et peuvent être dépouillés sans modifier le certificat.

Cas d'utilisation : « Soutenir et sélectionner ». Retour à l'analyse : [[rKA Analyse]].