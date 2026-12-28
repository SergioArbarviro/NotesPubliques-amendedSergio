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
titre: 'rKA Scénario 27c : Envoyer un message privé à un autre participant de son groupe'
type: document
themes:
- genie-logiciel
- scenarios
- messagerie
- cryptographie
- kuneagi
resume: 'Scénario de message privé entre deux participants d''un même groupe de travail : le message porte uniquement sur ce qui relève du groupe : le contenu (Problème ou Proposition d''Action) sur lequel le groupe travaille, les amendements ou éditions en mode wiki apportés à ce contenu, les participants à ce groupe de travail ou les discussions de ce groupe ; chiffrement pour les clés publiques des deux parties, dépôt dans le dépôt du groupe, qui n''en révèle que l''existence du message, sa date-heure d’expédition, son destinataire et sa taille ; l''envoi et la lecture n''ont lieu qu''aux synchronisations, ce n''est pas une messagerie instantanée.'
schema_version: 1
uid: 01M9ZZ9H5QYW7J4T9Z6F4TSDPE
date_creation: 2026-12-23
langue: fr
date_modification: 2026-12-28
metadata_verifiees: false
---

# **Envoyer un message privé à un autre participant de son groupe**

## Résumé

Alice veut dire à Bob, sans que qui que ce soit ne lise le message, qu'elle trouve prématuré l'amendement de Bob au contenu sur lequel le groupe travaille. Le message porte uniquement sur ce qui relève du groupe : le contenu (Problème ou Proposition d'Action) sur lequel le groupe travaille, les amendements ou éditions en mode wiki apportés à ce contenu, les participants à ce groupe de travail ou les discussions de ce groupe. Son application chiffre le message pour la clé publique de Bob et pour la sienne, ce qui lui permet de relire plus tard ses propres messages, puis le dépose dans le dépôt du groupe, où il figure dans la liste des messages privés destinés à Bob. Le dépôt ne révèle que l'existence du message, sa date-heure d’expédition, son destinataire et sa taille ; l'envoi et la lecture n'ont lieu qu'aux synchronisations des appareils, ce n'est pas une messagerie instantanée.

## Acteurs en jeu

- **Alice** : l'expéditrice, participante du groupe.
- **Bob** : le destinataire, participant du même groupe de travail.
- **Applications** d'Alice et de Bob.
- **Dépôt du groupe** : porte le contenu travaillé par le groupe et, pour chaque participant, la liste des messages privés qui lui sont destinés.

## Prérequis

- Alice et Bob sont membres de la même communauté et participants d'un même groupe de travail ; leurs clés publiques de chiffrement figurent dans leurs fiches de membre, dans le dépôt de la communauté, et leurs clés privées ne quittent jamais leurs appareils.
- Le message cite l'objet dont il parle, qui doit relever spécifiquement du groupe : le contenu (Problème ou Proposition d'Action) sur lequel le groupe travaille, les amendements ou éditions en mode wiki apportés à ce contenu, les participants à ce groupe de travail ou les discussions de ce groupe. Il cite aussi, le cas échéant, le message auquel il répond.

## Étapes du scénario

1. Alice ouvre la fiche de Bob et touche « Message privé ».
2. Elle écrit son message en citant un objet propre au groupe : le contenu (Problème ou Proposition d'Action) sur lequel le groupe travaille, les amendements ou éditions en mode wiki apportés à ce contenu, les participants à ce groupe ou les discussions de ce groupe. Elle cite aussi, le cas échéant, le message auquel elle répond.
3. L'application lit dans leurs fiches de membre les clés publiques de chiffrement de Bob, le destinataire, et d'Alice, l'expéditrice.
4. Elle chiffre le message pour Bob et pour Alice, cette seconde clé permettant à Alice de retrouver et de relire les messages qu'elle a envoyés, puis signe l'ensemble, la signature attestant que le fichier vient d'Alice et n'a pas été modifié, et dépose le fichier chiffré dans le dépôt du groupe : il figure dans la liste des messages privés destinés à Bob ; le message en clair et les clés privées ne sont pas transmis au dépôt.
5. Le téléphone de Bob se synchronise et repère, dans la liste des messages qui lui sont destinés, un message chiffré.
6. Il vérifie la signature d'Alice, puis déchiffre le message avec la clé privée de Bob, qui n'a jamais quitté le téléphone.
7. Bob lit le message et répond de la même façon ; l'ensemble des messages qui citent le même objet forment un fil de discussion.
8. Les autres participants voient l'existence du message, sa date-heure d’expédition, son destinataire et sa taille ; ils ne peuvent pas le lire.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Al as Alice
    participant AA as Application d'Alice
    participant G as Dépôt du groupe
    participant AB as Application de Bob
    participant B as Bob
    Al->>AA: Écrit un message privé pour Bob (cite un objet propre au groupe)
    AA->>AA: Chiffre pour Bob et Alice, signe
    AA->>G: Dépose le fichier chiffré (liste des messages de Bob)
    Note over G: Métadonnées visibles : existence, date-heure d’expédition, destinataire et taille, pas le contenu
    AB->>G: Synchronise
    AB->>AB: Vérifie la signature d'Alice
    AB->>AB: Déchiffre avec la clé privée de Bob
    AB->>B: Affiche le message
```

Ce diagramme montre que le secret d'un message ne dépend pas de l'hébergeur : les forges ne voient que des fichiers chiffrés. Le dépôt du groupe n'est qu'un support de stockage et de synchronisation : il n'a pas besoin de connaître le contenu des messages pour les rendre disponibles, et l'envoi comme la lecture n'ont lieu qu'aux synchronisations des appareils, ce n'est pas une messagerie instantanée. Il a deux limites à dire aux participants : les métadonnées visibles sont l'existence du message, sa date-heure d’expédition, son destinataire et sa taille, jamais son contenu, et qui perd sa clé perd ses messages (scénario 4). Différence avec le scénario 27a : le message transite par le dépôt du groupe et non par le dépôt de la communauté ; il reste dans le périmètre du groupe et suit son dépôt, y compris si celui-ci est dupliqué avec tout son historique (scénario 22). Ce scénario ne couvre que le message entre deux participants d'un même groupe, dont l'objet relève spécifiquement de ce groupe : le contenu (Problème ou Proposition d'Action) sur lequel il travaille, les amendements ou éditions en mode wiki apportés à ce contenu, les participants à ce groupe ou les discussions de ce groupe. Le message entre deux membres de la communauté n’appartenant pas au même groupe (scénario 27a), celui entre la candidate et ses vérificateurs (scénario 27b) et les messages adressés par le système lors de l'admission dans, ou du départ de, l'Annuaire Distribué (scénarios 3c et 38b) reposent sur le même mécanisme de chiffrement et de dépôt, mais font l'objet de scénarios distincts. Un point reste à trancher : la conservation des messages chiffrés dans l'historique du dépôt après leur lecture (rien ne les efface de l'historique Git).

Cas d'utilisation : « Discuter ». Retour à l'analyse : [[rKA Analyse]].