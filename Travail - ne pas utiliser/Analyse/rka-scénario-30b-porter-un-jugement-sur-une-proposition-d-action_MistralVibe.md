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
resume: 'Scénario de jugement d''une Proposition d''Action publiée : Driss, membre, porte un avis mitigé sur la Proposition d''Action « Louer un garage à vélos mobile à la municipalité », qui répond au Problème des vélos, car il a une mauvaise expérience de ces garages à vélos mobiles ; au Jugement Majoritaire, il lui attribue la mention « Passable », l''une des sept mentions, d''« Excellent » à « À rejeter » ; le jugement, un fichier signé, est stocké sur le compte de Driss et sur le document de la Proposition d''Action.'
schema_version: 1
uid: 01M9ZZ8F5NXR2K9C7T4WQ3HBDM
date_creation: 2026-12-11
langue: fr
date_modification: 2026-12-18
metadata_verifiees: false
---

# **Porter un jugement sur une Proposition d'Action**

## Résumé

La Proposition d'Action « Louer un garage à vélos mobile à la municipalité », qui répond au Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité », a été publiée par son groupe de travail et est soumise au jugement de la communauté. Driss a un avis mitigé sur cette Proposition d'Action, car il a une mauvaise expérience de ces garages à vélos mobiles. Il juge cette Proposition d'Action au Jugement Majoritaire et lui attribue la mention « Passable ». Le jugement de Driss est stocké sur le compte de Driss et sur le document de la Proposition d'Action.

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
4. L'application crée le fichier signé de son jugement.
5. Le jugement de Driss est stocké sur le compte de Driss et sur le document de la Proposition d'Action.
6. Chaque application recalcule, à partir des fichiers signés, la répartition des mentions reçues par la Proposition d'Action et sa mention médiane.
7. Le jugement des membres de la communauté guidera la sélection de la Proposition d'Action (scénario 31).

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Dr as Driss
    participant A as Application reteKuneAgi
    participant C as Dépôt de communauté
    Dr->>A: Ouvre la Proposition d'Action publiée
    A->>Dr: Affiche les mentions du Jugement Majoritaire
    Dr->>A: Attribue la mention Passable
    A->>A: Signe le jugement
    A->>C: Propose le fichier du jugement
    C-->>Dr: Jugement stocké sur son compte et sur le document
    A->>Dr: Répartition des mentions et mention médiane mises à jour
```

Ce diagramme illustre la rupture avec KuneReti : là-bas, un membre ne pouvait que soutenir ou rejeter une proposition, deux compteurs qui écrasaient les nuances ; ici, le Jugement Majoritaire accueille l'avis mitigé : Driss dit « Passable », sans approuver ni rejeter, et la mention médiane de chaque Proposition d'Action départagera celles qui répondent au même Problème (scénario 31). La dualité de KuneReti est devenue une répartition des tâches : les Jetons de Priorité hiérarchisent les Problèmes (scénario 30a), le Jugement Majoritaire qualifie les Propositions d'Action, et personne n'arbitre à la place des membres. Le jugement est un fichier signé, stocké à la fois sur le compte du membre et sur le document de la Proposition d'Action : le premier dit ce que Driss pense, le second dit ce que la Proposition d'Action vaut, et chaque application recalcule la mention médiane sans y croire sur parole.

Cas d'utilisation : « Soutenir et sélectionner ». Retour à l'analyse : [[rKA Analyse]].
