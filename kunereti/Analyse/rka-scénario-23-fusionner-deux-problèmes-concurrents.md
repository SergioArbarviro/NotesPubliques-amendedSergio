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
titre: 'rKA Scénario 23 : Fusionner deux Problèmes concurrents'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario de fusion de deux Problèmes concurrents issus d''un ancêtre commun, publiés et se partageant les Jetons de Priorité : Émile ouvre un groupe de fusion à partir des deux dépôts ; les sections identiques sont reprises telles quelles, les sections divergentes deviennent des amendements concurrents attribués à leurs groupes d''origine, tranchés au jugement majoritaire lors de la première itération ; le Problème fusionné suit le cycle ordinaire, et les deux Problèmes d''origine restent consultables.'
schema_version: 1
uid: 01M9ZW7Y0KZS9XD5A2B4V6H8CQ
date_creation: 2026-12-09
langue: fr
date_modification: 2026-12-09
metadata_verifiees: false
---

# **Fusionner deux Problèmes concurrents**

## Résumé

Deux formulations de Problème concurrentes sur le stationnement des vélos, celle d'Alice et celle de Fatou, ont été publiées et se partagent les Jetons de Priorité. Émile propose de les réunir : il ouvre un groupe de fusion à partir des deux dépôts, qui ont un ancêtre commun. Les sections identiques sont reprises telles quelles ; les sections divergentes sont présentées côte à côte et deviennent des amendements concurrents, attribués à leurs groupes d'origine et tranchés par le vote au jugement majoritaire lors de la première itération. Le Problème fusionné suit ensuite le cycle ordinaire, jusqu'à la publication ; les deux Problèmes d'origine restent consultables.

## Acteurs en jeu

- **Émile, membre** : propose la fusion et ouvre le groupe de fusion.
- **Les deux groupes d'origine** : portent les Problèmes concurrents d'Alice et de Fatou ; leurs participants sont invités à rejoindre la fusion.
- **Application reteKuneAgi** : compare les deux dépôts depuis leur ancêtre commun et prépare le texte du groupe de fusion.
- **Dépôt du groupe de fusion** : porte le Problème fusionné en cours d'élaboration.
- **Participants du groupe de fusion** : tranchent les sections divergentes par le vote.

## Prérequis

- Deux formulations de Problème concurrentes ont été publiées et se partagent les Jetons de Priorité (scénarios 22 et 30a) ; leurs dépôts ont un ancêtre commun.
- Émile participe à moins de cinq groupes de travail : la charte limite chaque membre à cinq groupes.

## Étapes du scénario

1. Émile propose de réunir les deux Problèmes concurrents : il ouvre l'un des deux et désigne l'autre.
2. L'application compare les deux dépôts à partir de leur ancêtre commun.
3. Elle crée le dépôt du groupe de fusion : les sections restées identiques depuis l'ancêtre sont reprises telles quelles.
4. Pour chaque section divergente, elle garde le texte de l'ancêtre et présente les deux versions côte à côte, comme deux amendements concurrents, attribués à leurs groupes d'origine.
5. Le groupe de fusion est recensé dans le dépôt de communauté (scénario 14b) ; les participants des deux groupes d'origine sont invités à le rejoindre (scénario 15), dans la limite de douze.
6. Le groupe travaille en mode avec amendements : lors de la première itération, les amendements concurrents de chaque section divergente sont tranchés au jugement majoritaire, texte d'origine compris (scénarios 19 et 20).
7. Le Problème fusionné suit ensuite le cycle ordinaire, jusqu'aux votes de fin d'itération : publier ou continuer (scénario 21).
8. Les deux Problèmes d'origine restent consultables ; leurs groupes décident eux-mêmes de les archiver ou non.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant E as Émile
    participant A as Application reteKuneAgi
    participant D as Deux dépôts d'origine
    participant N as Dépôt du groupe de fusion
    participant P as Participants de la fusion
    E->>A: Propose de réunir les deux Problèmes concurrents
    A->>D: Compare les dépôts depuis l'ancêtre commun
    A->>N: Reprend les sections identiques
    A->>N: Crée deux amendements concurrents par section divergente
    P->>N: Rejoignent le groupe de fusion (scénario 15)
    P->>P: Tranchent les amendements concurrents au jugement majoritaire (scénarios 19 et 20)
    N-->>P: Problème fusionné, cycle ordinaire jusqu'aux votes de fin d'itération (scénario 21)
```

Ce scénario fait de la fusion une opération ordinaire entre deux dépôts : la recommandation de 2017 — plusieurs petits groupes en concurrence sur le même sujet, quitte à ce qu'un autre fusionne leurs propositions — est devenue un mécanisme. La machine prépare la comparaison depuis l'ancêtre commun ; ce sont les participants qui tranchent, au jugement majoritaire, chaque version divergente étant mise en concurrence avec l'autre et avec le texte d'origine. La fusion est le pendant de la duplication du scénario 22 : celle-ci laisse diverger librement, celle-là permet de réunir sans absorber, puisque les deux Problèmes d'origine restent consultables et que leurs groupes décident eux-mêmes de leur suite — divergence et convergence coexistent, sans qu'aucune n'ait le pouvoir de bloquer l'autre. Elle ne porte que sur les Problèmes : deux formulations concurrentes du même questionnement se partagent les Jetons de Priorité de la communauté (scénario 30a), et leur réunion évite d'éparpiller les soutiens ; les Propositions d'Action, qui répondent à un Problème et se départagent au jugement (scénario 30b), n'en sont pas l'objet.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].