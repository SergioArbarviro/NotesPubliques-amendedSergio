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
resume: 'Rejoindre ou quitter un groupe de travail : si le groupe contrôle sa composition a priori, le candidat n''est admis que si une majorité qualifiée des voix exprimées l''accepte (scénario 44), sinon il devient immédiatement participant et autorité du dépôt du groupe sans vote préalable ; quand le groupe a atteint le nombre maximal de participants fixé par la charte (douze par défaut), le candidat s''inscrit sur la liste d''attente, la date de son inscription étant enregistrée, sans aucun droit sur le groupe tant qu''il n''est pas admis ; quand un participant quitte le groupe, quelle qu''en soit la raison, il perd son statut d''autorité du dépôt du groupe, les notes de comportement coopératif sont échangées (scénario 45) et la place libérée revient au premier membre de la liste d''attente, ou, si le contrôle est a priori, au premier admis au vote des participants (scénario 44), une candidature refusée étant retirée de la liste ; une entrée ne change pas le corps électoral d''un scrutin en cours, le nouveau participant votant au scrutin suivant. Les entrées et sorties versionnent la liste des participants, chaque atteinte du quorum produit un dossier d''activation et les scrutins ouverts sont préservés.'
schema_version: 1
uid: 01M9ZS8V2KXQ4TB6WYD7H3RC5G
date_creation: 2026-12-06
langue: fr
date_modification: 2026-12-29
metadata_verifiees: false
---

# **Rejoindre ou quitter un groupe de travail**

## Résumé

Bob demande à rejoindre le groupe de travail portant sur le Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité ». Si le groupe contrôle sa composition a priori, il n'est admis que si une majorité qualifiée des voix exprimées l'accepte (scénario 44) ; s'il a choisi le contrôle a posteriori seul, ou aucun contrôle de composition, il devient immédiatement participant et autorité du dépôt du groupe sans vote préalable, le nombre maximal n'étant pas atteint. Chloé, elle, arrive quand le groupe compte déjà le nombre maximal de participants fixé par la charte de la communauté (douze par défaut) : elle s'inscrit sur la liste d'attente, où la date de son inscription est enregistrée et où elle n'a encore aucun droit sur le groupe. Quand un participant quitte le groupe, quelle qu'en soit la raison, il perd son statut d'autorité du dépôt du groupe ; les participants restants lui attribuent une note de comportement coopératif et il en attribue une à chacun d'eux (scénario 45) ; puis la place libérée revient au premier membre de la liste d'attente, celui dont l'inscription est la plus ancienne, ou, si le groupe contrôle sa composition a priori, au premier à être admis au vote des participants (scénario 44), chaque candidature refusée étant retirée de la liste. Une entrée ne change pas le corps électoral d'un scrutin en cours : le nouveau participant vote au scrutin suivant.

Chaque entrée ou sortie produit une nouvelle version canonique de la liste des participants et une nouvelle empreinte selon [[rKA Dossiers de calcul et seuils entiers]]. Toute entrée qui fait atteindre le quorum, y compris après un retour sous le seuil, produit le nouveau dossier d'activation défini au scénario 14b. Un scrutin ouvert conserve la référence de la liste figée à son ouverture. Les scrutins suivants utilisent la nouvelle version. Les votes d'admission ou d'exclusion appliquent le scénario 44 à la liste figée, sans utiliser la liste de toute la communauté.

## Acteurs en jeu

- **Bob puis Chloé, membres** : demandent à rejoindre le groupe.
- **Les participants du groupe** : votent sur les entrées si le groupe contrôle sa composition a priori.
- **Application reteKuneAgi** : inscrit les participants, tient la liste d'attente et ses dates d'inscription, et conduit les votes d'entrée.
- **Dépôt du groupe** : porte la liste des participants, la liste d'attente et les dates d'inscription.

## Prérequis

- Un groupe de travail a été ouvert et recensé (scénario 14b) ; sa notice porte le mode de contrôle de sa composition, choisi à l'ouverture ; il n'est pas clos.
- Bob et Chloé sont membres de la Coopérative des Tilleuls (scénarios 2, puis 3a ou 3b).
- Bob et Chloé participent chacun à moins de cinq groupes de travail : la charte limite chaque membre à cinq groupes.
- La charte de la communauté fixe le nombre maximal de participants d'un groupe (douze par défaut) ; au-delà, les candidatures passent par la liste d'attente.
- La charte fixe le seuil de la majorité qualifiée des votes du groupe (deux tiers par défaut, Glossaire métier).

## Étapes du scénario

1. Bob consulte la liste des groupes recensés dans le dépôt de communauté, puis demande à rejoindre le groupe de travail portant sur le Problème.
2. Si le groupe contrôle sa composition a priori, les participants votent sur son entrée, en regardant en particulier sa Note de Comportement Coopératif (scénario 45) : Bob n'est admis que si une majorité qualifiée des voix exprimées l'accepte (scénario 44). S'il a choisi le contrôle a posteriori seul, ou aucun contrôle de composition, Bob devient immédiatement participant et autorité du dépôt du groupe sans vote préalable, le nombre maximal de participants n'étant pas atteint. Participant, il peut désormais écrire et voter dans le groupe.
3. Chloé demande à son tour à rejoindre le groupe, alors qu'il compte déjà le nombre maximal de participants fixé par la charte de la communauté (douze par défaut) : elle s'inscrit sur la liste d'attente et la date de son inscription est enregistrée. Tant qu'elle n'est pas admise comme participante, elle n'a aucun droit sur le groupe : elle ne peut notamment ni consulter les arguments échangés dans le groupe ni intervenir dans ses discussions.
4. Un participant quitte le groupe, quelle qu'en soit la raison : départ volontaire (il demande alors à l'application d'enregistrer son retrait, dans un fichier signé déposé dans le dépôt du groupe), exclusion (scénario 44) ou non-participation (scénario 46a) ; il perd son statut d'autorité du dépôt du groupe. Son départ ne supprime ni les contributions qu'il a apportées au document ni leur historique. Les participants restants lui attribuent une note de comportement coopératif, et il en attribue une à chacun d'eux (scénario 45).
5. Sans contrôle a priori de la composition, le premier membre de la liste d'attente, celui dont la date d'inscription est la plus ancienne, s'il existe, prend la place libérée. Si le groupe contrôle sa composition a priori, cette entrée est soumise au vote des participants (scénario 44) : la place est prise par le premier membre de la liste d'attente à être admis à la majorité qualifiée des voix exprimées, chaque candidature refusée étant retirée de la liste d'attente, la place de première passant au membre suivant, s'il existe, jusqu'à l'admission d'un nouveau participant ou l'épuisement de la liste.
6. Toute entrée qui fait atteindre le quorum, y compris après un retour sous le seuil, produit un nouveau dossier d'activation selon le scénario 14b.
7. Si un scrutin est en cours dans le groupe au moment d'une entrée, son corps électoral ne change pas : le nouveau participant votera au scrutin suivant.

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
    else Sans contrôle a priori
        A->>B: Bob devient participant sans vote préalable
    end
    A->>G: Inscrit Bob, participant et autorité du dépôt du groupe
    C->>A: Demande à rejoindre le groupe complet (nombre maximal atteint)
    A->>G: Inscrit Chloé sur la liste d'attente, date d'inscription enregistrée
    P->>A: Un participant quitte le groupe, quelle qu'en soit la raison
    G->>P: Notes de comportement coopératif mutuelles (scénario 45)
    A->>C: Propose la place libérée au premier de la liste d'attente (inscription la plus ancienne)
    alt Contrôle a priori
        A->>P: Soumet l'entrée du premier de la liste d'attente au vote (scénario 44)
        A->>C: Chloé admise à la majorité qualifiée des voix exprimées, sinon retirée de la liste d'attente
    else Sans contrôle a priori
        A->>C: Chloé prend la place libérée
    end
    A->>G: Produit un dossier si une entrée atteint le quorum
    A-->>C: Si un scrutin est en cours, Chloé votera au scrutin suivant
```

Ce scénario est celui où se joue, à chaque entrée, le mode de contrôle de la composition choisi à l'ouverture du groupe (scénario 14b) : le vote d'entrée est celui du scénario 44, qui régit aussi l'exclusion a posteriori — les deux faces du même contrôle. Ce scrutin regarde en particulier la Note de Comportement Coopératif du candidat (scénario 45) : les bilans échangés aux départs nourrissent les décisions d'admission, et la réputation coopérative circule d'un groupe à l'autre. La liste d'attente est l'autre pièce maîtresse : le plafond de douze participants, posé par la charte, ne se traduit pas par des refus mais par des candidatures différées, et la place libérée par un départ rouvre la porte dans l'ordre d'arrivée, au même titre de contrôle que toute autre entrée — la place libérée n'est pas une porte dérobée, et une candidature refusée ne la bloque pas : retirée de la liste d'attente, elle laisse la priorité à la suivante. L'entrée ne change pas non plus le corps électoral d'un scrutin en cours : celui qui entre votera au scrutin suivant, et chaque scrutin se déroule ainsi sur un corps électoral constant. Quitter un groupe de travail, enfin, n'est pas quitter la communauté (scénario 38a) : on sort d'un groupe, y perdant son statut d'autorité de son dépôt, avec son bilan de coopération, et les contributions passées restent dans le document et son historique, sans que les clés soient révoquées ni la quarantaine engagée ; le membre conserve ses autres groupes et sa place dans la communauté.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].