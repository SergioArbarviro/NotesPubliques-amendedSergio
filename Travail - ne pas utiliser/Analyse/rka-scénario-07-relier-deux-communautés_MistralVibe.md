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
titre: 'rKA Scénario 07 : Relier deux communautés'
type: document
themes:
- genie-logiciel
- scenarios
- gouvernance
- git
- kuneagi
resume: 'Scénario de fédération : à l''initiative de Driss, la Coopérative des Tilleuls vote par un scrutin de toute la communauté l''ouverture de l''accès en lecture à ses contenus (Problèmes, Propositions d''Action) à l''association des Jardins du Canal, puis inscrit dans son dépôt un lien de catalogue signé vers le dépôt de l''association. Pas d''annuaire : la fédération est la somme de ces liens ; pas d''obligation de réciprocité ; les membres de la communauté reliée lisent les contenus publiés sans voter ni poser de Jetons de Priorité ; le lien se retire par un nouveau vote.'
schema_version: 1
uid: 01MCW3J8R5N7T9X2B4D6F8H0KQ
date_creation: 2026-12-18
langue: fr
date_modification: 2026-12-18
metadata_verifiees: false
---

# **Relier deux communautés**

## Résumé

À l'initiative de Driss, la Coopérative des Tilleuls vote, par un scrutin de toute la communauté, sur l'ouverture de l'accès en lecture à ses contenus (Problèmes, Propositions d'Action) à l'association voisine des Jardins du Canal. Le vote étant positif \[au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], la communauté inscrit dans son dépôt un lien de catalogue signé vers le dépôt des Jardins du Canal. Il n'y a pas d'annuaire : la fédération est la somme de ces liens. Il n'y a pas d'obligation de réciprocité : l'association des Jardins du Canal n'est pas obligée d'ouvrir ses contenus en lecture à la Coopérative des Tilleuls. Les membres des Jardins du Canal peuvent lire les Problèmes et Propositions d'Action publiés par les Tilleuls, sans voter dans leurs scrutins ni y poser de Jetons de Priorité : pour cela, ils devraient être admis dans la communauté (scénario 2). Le lien peut être retiré par un nouveau vote, sans demander l'accord de l'autre communauté.

## Acteurs en jeu

- **Driss** : membre de la Coopérative des Tilleuls, dont il est une autorité ; à l'initiative du scrutin, il obtient le QR code des Jardins du Canal et signe le lien de catalogue sur la foi du scrutin qui l'a décidé.
- **Membres de la Coopérative des Tilleuls** : votent sur l'ouverture de l'accès en lecture.
- **Association des Jardins du Canal** : la communauté voisine, bénéficiaire de l'ouverture ; elle peut ouvrir ses contenus en retour, mais rien ne l'y oblige.
- **Dépôt de communauté des Tilleuls** : porte la liste des liens vers les dépôts des communautés auxquelles la Coopérative ouvre ses contenus en lecture.
- **Application reteKuneAgi** : clone le dépôt voisin, vérifie l'empreinte de sa clé racine, suit les liens.

## Prérequis

- La Coopérative des Tilleuls et l'association des Jardins du Canal existent, chacune avec son dépôt de communauté et sa clé racine.
- Driss dispose du QR code des Jardins du Canal, qui contient l'adresse de leur dépôt de communauté et l'empreinte de leur clé racine.
- La charte des Tilleuls fixe les règles du scrutin de la communauté, dont sa durée.

## Étapes du scénario

1. Driss, membre de la Coopérative des Tilleuls, souhaite que les membres de l'association voisine des Jardins du Canal puissent lire les contenus publiés par sa communauté. Il scanne le QR code des Jardins du Canal : son application clone leur dépôt de communauté et vérifie l'empreinte de leur clé racine.
2. À son initiative, un scrutin de toute la communauté est ouvert sur l'ouverture de l'accès en lecture aux contenus de la Coopérative des Tilleuls (Problèmes, Propositions d'Action) à l'association des Jardins du Canal.
3. Le vote est positif \[au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\].
4. La communauté inscrit dans son dépôt un lien de catalogue signé vers le dépôt des Jardins du Canal : l'adresse de leur dépôt, l'empreinte de leur clé racine et la portée du lien, la lecture des Problèmes et Propositions d'Action publiés. Le lien est signé par une autorité de la communauté, sur la foi du scrutin qui l'a décidé, puis fusionné.
5. Il n'y a pas d'annuaire : la fédération est la somme de ces liens. Il n'y a pas d'obligation de réciprocité : l'association des Jardins du Canal n'est pas obligée d'ouvrir ses contenus en lecture à la Coopérative des Tilleuls.
6. Les membres de l'association des Jardins du Canal peuvent lire les Problèmes et Propositions d'Action publiés par la Coopérative des Tilleuls. Ils ne peuvent ni voter dans ses scrutins, ni y poser de Jetons de Priorité : pour cela, ils devraient être admis dans la communauté (scénario 2).
7. La Coopérative des Tilleuls peut retirer le lien et fermer l'accès par un nouveau vote, sans demander l'accord de l'association des Jardins du Canal.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant D as Driss
    participant M as Membres des Tilleuls
    participant T as Dépôt des Tilleuls
    participant JD as Dépôt des Jardins du Canal
    participant MJ as Membre des Jardins du Canal
    D->>JD: Scanne le QR code, clone le dépôt, vérifie l'empreinte de la clé racine
    D->>M: Ouvre le scrutin sur l'ouverture de l'accès en lecture
    M-->>D: Expriment leur vote
    alt Vote positif au terme de la durée fixée par la charte
        D->>T: Dépose le lien de catalogue signé vers le dépôt des Jardins du Canal
        MJ->>T: Lit les Problèmes et Propositions d'Action publiés
    else Vote négatif
        T-->>D: Aucun lien inscrit, aucun accès ouvert
    end
```

Ce diagramme montre une fédération sans centre : chaque communauté reste souveraine sur sa liste de membres et sur ses scrutins, et ne partage que ce qu'elle a décidé de montrer. Le lien de catalogue est une référence signée d'une communauté vers une autre : il porte l'adresse du dépôt de la communauté à laquelle l'accès est ouvert, l'empreinte de sa clé racine et la portée de l'ouverture, la lecture des Problèmes et Propositions d'Action publiés. Il n'y a pas d'annuaire : la fédération est la somme de ces liens, et chaque communauté peut en retirer un par un nouveau vote, sans demander l'accord de l'autre. Trois limites accompagnent l'ouverture : elle ne crée aucun droit de vote ni aucun Jeton de Priorité (les membres de la communauté reliée qui veulent contribuer doivent être admis, scénario 2) ; elle ne rend pas obligatoire la réciprocité (l'association des Jardins du Canal peut ouvrir ses contenus en retour, mais rien ne l'y oblige) ; et elle ne porte que sur les Problèmes et Propositions d'Action, pas sur le reste du dépôt : les notes de comportement coopératif, par exemple, ne se lisent pas entre communautés reliées (scénario 45). Le scrutin qui décide l'ouverture se clôt \[au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], comme tous les scrutins.

Cas d'utilisation : « Faire vivre la communauté ». Retour à l'analyse : [[rKA Analyse]].