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
resume: 'Scénario de fusion de deux Problèmes concurrents publiés et se partageant les Jetons de Priorité : Émile ouvre un groupe de fusion à partir des deux dépôts ; les sections identiques sont reprises telles quelles, les sections divergentes deviennent des amendements concurrents attribués à leurs groupes d''origine, tranchés au jugement majoritaire lors de la première itération ; le Problème fusionné suit le cycle ordinaire, et les deux Problèmes d''origine restent consultables.'
schema_version: 1
uid: 01M9ZW7Y0KZS9XD5A2B4V6H8CQ
date_creation: 2026-12-09
langue: fr
date_modification: 2026-12-30
metadata_verifiees: false
---

# **Fusionner deux Problèmes concurrents**

## Résumé

Deux formulations de Problème concurrentes sur le stationnement des vélos, celle d'Alice et celle de Fatou, ont été publiées et se partagent les Jetons de Priorité. Émile propose de les réunir : il ouvre un groupe de fusion, dont il est le premier participant, à partir des deux dépôts. Les sections identiques sont reprises telles quelles ; les sections divergentes sont présentées côte à côte et deviennent des amendements concurrents, attribués à leurs groupes d'origine et tranchés par le vote au jugement majoritaire lors de la première itération. Le Problème fusionné suit ensuite le cycle ordinaire, jusqu'à la publication ; les deux Problèmes d'origine restent consultables, sans être modifiés par la fusion.

La fusion ne crée pas automatiquement un domaine de quorum propre au groupe. Les Jetons de Priorité et une éventuelle sélection restent coordonnés dans le domaine de leur communauté, avec son registre de copies, selon [[rKA Coordination des vues et certificats de quorum]]. Les votes d'amendements des scénarios 19 et 20 ne basculent dans un domaine de groupe que si celui-ci est explicitement déclaré et possède son propre registre.

## Acteurs en jeu

- **Émile, membre** : propose la fusion et ouvre le groupe de fusion.
- **Les deux groupes d'origine** : portent les Problèmes concurrents d'Alice et de Fatou ; leurs participants sont invités à rejoindre la fusion.
- **Application reteKuneAgi** : compare les textes des deux Problèmes, prépare le texte du groupe de fusion, inscrit Émile comme premier participant, recense le nouveau groupe et invite les participants des deux groupes d'origine.
- **Dépôt du groupe de fusion** : porte le Problème fusionné en cours d'élaboration.
- **Participants du groupe de fusion** : tranchent les sections divergentes par le vote.

## Prérequis

- Deux formulations de Problème concurrentes ont été publiées et se partagent les Jetons de Priorité (scénario 30a) ; l'une des deux peut provenir de la duplication de l'autre (scénario 22).
- Émile est membre de la communauté et participe à moins de groupes de travail que la limite de la charte : la charte limite le nombre de groupes de travail auxquels chaque membre peut participer, un nombre qu'elle définit (cinq par défaut, la valeur du Glossaire métier).

## Étapes du scénario

1. Émile propose de réunir les deux Problèmes concurrents : il ouvre l'un des deux et désigne l'autre.
2. L'application compare les textes des deux Problèmes.
3. Elle crée le dépôt du groupe de fusion : les sections identiques dans les deux textes sont reprises telles quelles.
4. Pour chaque section divergente, elle présente les deux versions côte à côte, comme deux amendements concurrents, chacun référencé au dépôt et au groupe d'origine dont provient sa version.
5. L'application inscrit Émile comme premier participant et recense le groupe de fusion dans le dépôt de communauté (scénario 14b) ; elle informe les participants des deux groupes d'origine et les invite à le rejoindre (scénario 15), dans la limite de douze. Le groupe devient actif quand il atteint son quorum (scénario 14b).
6. Le groupe travaille en mode avec amendements : lors de la première itération, les amendements concurrents de chaque section divergente sont tranchés au jugement majoritaire (scénarios 19 et 20).
7. Le Problème fusionné suit ensuite le cycle ordinaire, jusqu'aux votes de fin d'itération : publier ou continuer (scénario 21).
8. Les deux Problèmes d'origine restent consultables, sans être modifiés par la fusion ; leurs groupes décident eux-mêmes de les archiver ou non.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant E as Émile
    participant A as Application reteKuneAgi
    participant D as Deux dépôts d'origine
    participant N as Dépôt du groupe de fusion
    participant P as Participants de la fusion
    participant C as Dépôt de communauté
    E->>A: Propose de réunir les deux Problèmes concurrents
    A->>D: Compare les textes des deux Problèmes
    A->>N: Reprend les sections identiques
    A->>N: Crée deux amendements concurrents par section divergente, référencés à leurs dépôts d'origine
    A->>N: Inscrit Émile comme premier participant
    A->>C: Recense le groupe de fusion (scénario 14b)
    A-->>P: Invite les participants des deux groupes d'origine (scénario 15)
    P->>N: Rejoignent le groupe de fusion, actif à son quorum (scénario 14b)
    P->>P: Tranchent les amendements concurrents au jugement majoritaire (scénarios 19 et 20)
    N-->>P: Problème fusionné, cycle ordinaire jusqu'aux votes de fin d'itération (scénario 21)
```

Ce scénario fait de la fusion une opération ordinaire entre deux dépôts : la recommandation de 2017 — plusieurs petits groupes en concurrence sur le même sujet, quitte à ce qu'un autre fusionne leurs propositions — est devenue un mécanisme. La machine prépare la comparaison des deux textes ; ce sont les participants qui tranchent, au jugement majoritaire, chaque version divergente étant mise en concurrence avec l'autre. La fusion est le pendant de la duplication du scénario 22 : celle-ci laisse diverger librement, celle-là permet de réunir sans absorber, puisque les deux Problèmes d'origine restent consultables et que leurs groupes décident eux-mêmes de leur suite — divergence et convergence coexistent, sans qu'aucune n'ait le pouvoir de bloquer l'autre. Elle ne porte que sur les Problèmes : deux formulations concurrentes du même questionnement se partagent les Jetons de Priorité de la communauté (scénario 30a), et leur réunion évite d'éparpiller les soutiens ; les Propositions d'Action, qui répondent à un Problème et se départagent au jugement (scénario 30b), n'en sont pas l'objet.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].