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
titre: 'rKA Scénario 15 : Rejoindre ou quitter un groupe de travail'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Rejoindre ou quitter un groupe de travail : si le groupe contrôle sa composition a priori, le candidat n''est admis que si une majorité qualifiée des voix exprimées l''accepte (scénario 44), sinon il devient participant sans vote préalable ; quand le groupe compte déjà douze participants, le candidat s''inscrit sur la liste d''attente, sans aucun droit sur le groupe tant qu''il n''est pas admis ; quand un participant quitte le groupe, les notes de comportement coopératif sont échangées (scénario 45) et le premier membre de la liste d''attente prend sa place, après vote des participants si le contrôle est a priori (scénario 44) ; une entrée ne change pas le corps électoral d''un scrutin en cours, le nouveau participant votant au scrutin suivant.'
schema_version: 1
uid: 01M9ZS8V2KXQ4TB6WYD7H3RC5G
date_creation: 2026-12-06
langue: fr
date_modification: 2026-12-18
metadata_verifiees: false
---

# **Rejoindre ou quitter un groupe de travail**

## Résumé

Bob demande à rejoindre le groupe de travail portant sur le Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité ». Si le groupe contrôle sa composition a priori, il n'est admis que si une majorité qualifiée des voix exprimées l'accepte (scénario 44) ; s'il a choisi le contrôle a posteriori seul, ou aucun contrôle de composition, il devient participant sans vote préalable. Chloé, elle, arrive quand le groupe compte déjà douze participants : elle s'inscrit sur la liste d'attente, où elle n'a encore aucun droit sur le groupe. Quand un participant quitte le groupe, sur sa demande signée, les participants restants lui attribuent une note de comportement coopératif et il en attribue une à chacun d'eux (scénario 45) ; puis le premier membre de la liste d'attente, s'il existe, prend la place libérée, après vote des participants si le groupe contrôle sa composition a priori (scénario 44). Une entrée ne change pas le corps électoral d'un scrutin en cours : le nouveau participant vote au scrutin suivant.

## Acteurs en jeu

- **Bob puis Chloé, membres** : demandent à rejoindre le groupe.
- **Les participants du groupe** : votent sur les entrées si le groupe contrôle sa composition a priori.
- **Application reteKuneAgi** : inscrit les participants, tient la liste d'attente et conduit les votes d'entrée.
- **Dépôt du groupe** : porte la liste des participants et la liste d'attente.

## Prérequis

- Un groupe de travail a été ouvert et recensé (scénario 14b) ; sa notice porte le mode de contrôle de sa composition, choisi à l'ouverture ; il n'est pas clos.
- Bob et Chloé sont membres de la Coopérative des Tilleuls (scénarios 2, puis 3a ou 3b).
- Bob et Chloé participent chacun à moins de cinq groupes de travail : la charte limite chaque membre à cinq groupes.
- La charte fixe le nombre maximal de participants d'un groupe (douze par défaut) ; au-delà, les candidatures passent par la liste d'attente.
- La charte fixe le seuil de la majorité qualifiée des votes du groupe (deux tiers par défaut, Glossaire métier).

## Étapes du scénario

1. Bob consulte la liste des groupes recensés dans le dépôt de communauté, puis demande à rejoindre le groupe de travail portant sur le Problème.
2. Si le groupe contrôle sa composition a priori, les participants votent sur son entrée, en regardant en particulier sa Note de Comportement Coopératif (scénario 45) : Bob n'est admis que si une majorité qualifiée des voix exprimées l'accepte (scénario 44). S'il a choisi le contrôle a posteriori seul, ou aucun contrôle de composition, Bob est admis sans vote préalable. Participant, il peut désormais écrire et voter dans le groupe.
3. Chloé demande à son tour à rejoindre le groupe, alors qu'il compte déjà douze participants : elle s'inscrit sur la liste d'attente. Tant qu'elle n'est pas admise comme participante, elle n'a aucun droit sur le groupe : elle ne peut notamment ni consulter les arguments échangés dans le groupe ni intervenir dans ses discussions.
4. Un participant décide de quitter le groupe : il demande à l'application d'enregistrer son retrait, dans un fichier signé déposé dans le dépôt du groupe. Son départ ne supprime ni les contributions qu'il a apportées au document ni leur historique. Les participants restants lui attribuent une note de comportement coopératif, et il en attribue une à chacun d'eux (scénario 45).
5. Le premier membre de la liste d'attente, s'il existe, prend la place libérée ; si le groupe contrôle sa composition a priori, cette entrée est soumise au vote des participants, qui l'acceptent à la majorité qualifiée des voix exprimées (scénario 44).
6. Si un scrutin est en cours dans le groupe au moment d'une entrée, son corps électoral ne change pas : le nouveau participant votera au scrutin suivant.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant B as Bob
    participant C as Chloé
    participant A as Application reteKuneAgi
    participant P as Participants du groupe
    participant G as Dépôt du groupe
    B->>A: Demande à rejoindre le groupe
    alt Contrôle a priori
        A->>P: Soumet l'entrée de Bob au vote (scénario 44)
        P->>A: Admettent Bob à la majorité qualifiée des voix exprimées
    else Contrôle a posteriori seul
        A->>B: Bob devient participant sans vote préalable
    end
    A->>G: Inscrit Bob parmi les participants
    C->>A: Demande à rejoindre le groupe complet (douze participants)
    A->>G: Inscrit Chloé sur la liste d'attente
    P->>A: Un participant quitte le groupe, sur sa demande signée
    G->>P: Notes de comportement coopératif mutuelles (scénario 45)
    A->>C: Propose la place libérée au premier de la liste d'attente
    alt Contrôle a priori
        A->>P: Soumet l'entrée du premier de la liste d'attente au vote (scénario 44)
        A->>C: Chloé admise à la majorité qualifiée des voix exprimées
    else Contrôle a posteriori seul
        A->>C: Chloé prend la place libérée
    end
    A-->>C: Si un scrutin est en cours, Chloé votera au scrutin suivant
```

Ce scénario est celui où se joue, à chaque entrée, le mode de contrôle de la composition choisi à l'ouverture du groupe (scénario 14b) : le vote d'entrée est celui du scénario 44, qui régit aussi l'exclusion a posteriori — les deux faces du même contrôle. Ce scrutin regarde en particulier la Note de Comportement Coopératif du candidat (scénario 45) : les bilans échangés aux départs nourrissent les décisions d'admission, et la réputation coopérative circule d'un groupe à l'autre. La liste d'attente est l'autre pièce maîtresse : le plafond de douze participants, posé par la charte, ne se traduit pas par des refus mais par des candidatures différées, et la place libérée par un départ rouvre la porte dans l'ordre d'arrivée, au même titre de contrôle que toute autre entrée — la place libérée n'est pas une porte dérobée. L'entrée ne change pas non plus le corps électoral d'un scrutin en cours : celui qui entre votera au scrutin suivant, et chaque scrutin se déroule ainsi sur un corps électoral constant. Quitter un groupe de travail, enfin, n'est pas quitter la communauté (scénario 38a) : on sort d'un groupe, avec son bilan de coopération, et les contributions passées restent dans le document et son historique, sans que les clés soient révoquées ni la quarantaine engagée ; le membre conserve ses autres groupes et sa place dans la communauté.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].