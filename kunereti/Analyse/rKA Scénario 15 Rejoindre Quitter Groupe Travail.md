---
statut: brouillon
para: projet
domaines:
  - recherche
auteurs:
  - Sergio Arbarviro
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: rKA Scénario 15 — Rejoindre ou quitter un groupe de travail
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - decentralisation
  - kuneagi
resume: Inscription d'un membre dans un groupe de travail, gestion de la liste d'attente et départ d'un participant.
schema_version: 1
langue: fr
---

# rKA Scénario 15 — Rejoindre ou quitter un groupe de travail

## Résumé

Bob souhaite rejoindre le groupe de travail constitué autour d'un Problème. Si le groupe dispose encore d'une place et qu'il n'a pas atteint sa limite de participation à des groupes de travail, il peut demander à y être inscrit comme participant.

Lorsque le groupe a choisi de contrôler sa composition a priori, son admission est soumise à un vote des participants déjà inscrits. Il est admis si le vote lui est favorable, selon les modalités du scénario 44.

Chloé souhaite rejoindre le même groupe alors qu'il compte déjà le nombre maximal de participants. Elle peut s'inscrire sur la liste d'attente. Lorsqu'une place se libère, elle est la première personne susceptible d'être admise, sous réserve du contrôle a priori de la composition, si celui-ci est activé.

Lorsqu'un participant quitte le groupe, son retrait est enregistré. Les participants restants évaluent son comportement coopératif et le participant sortant évalue celui de chacun d'eux, selon le scénario 45. Une place se libère alors et peut être proposée à la première personne de la liste d'attente.

## Acteurs

- **Bob et Chloé** : membres de la communauté souhaitant rejoindre le groupe de travail.
- **Participant sortant** : membre qui quitte le groupe.
- **Autres participants** : membres déjà inscrits dans le groupe, qui peuvent être appelés à voter sur une admission et qui évaluent le comportement coopératif du participant sortant.
- **Application rKA** : vérifie les conditions d'inscription, enregistre les participations et les retraits, et gère la liste d'attente.
- **Dépôt du groupe de travail** : conserve les informations relatives aux participants et à la liste d'attente.

## Prérequis

- Le groupe de travail a été créé et recensé dans le dépôt de la communauté, selon le scénario 14b.
- Le groupe n'est pas clos.
- Bob et Chloé sont membres de la communauté.
- La Charte définit :
  - le nombre maximal de participants dans un groupe : 12 par défaut ;
  - le nombre maximal de groupes auxquels un membre peut participer : 5 par défaut ;
  - la majorité qualifiée applicable aux votes du groupe : 2/3 par défaut.
- Le groupe a choisi, lors de son ouverture (scénario 14b), son mode de contrôle de la composition :
  - a priori ;
  - a posteriori ;
  - les deux.

## Déroulement

### 1. Rejoindre un groupe de travail

1. **Demande de participation**

   Bob consulte la liste des groupes de travail recensés dans le dépôt de la communauté. Il ouvre le groupe qui l'intéresse et demande à le rejoindre.

2. **Vérification de la capacité de participation de Bob**

   L'application vérifie que Bob ne participe pas déjà au nombre maximal de groupes de travail autorisé par la Charte (5 par défaut).

   Si Bob a déjà atteint cette limite, il ne peut pas être inscrit comme participant dans un groupe supplémentaire.

3. **Vérification de la capacité d'accueil du groupe**

   L'application vérifie le nombre de participants déjà inscrits dans le groupe.

   Si le nombre maximal de participants n'est pas atteint, la demande de Bob peut être traitée.

   Si le groupe compte déjà le nombre maximal de participants, Bob ne peut pas y être inscrit immédiatement comme participant. Il peut demander à être inscrit sur la liste d'attente, selon la procédure décrite à l'étape 5.

4. **Contrôle a priori de la composition, le cas échéant**

   Si le groupe a choisi de contrôler sa composition a priori, la demande d'admission de Bob est soumise au vote des participants déjà inscrits.

   Les participants peuvent notamment prendre en considération la Note de Comportement Coopératif de Bob.

   Le vote et les conditions d'admission sont décrits dans le scénario 44.

   Si le groupe n'a pas choisi le contrôle a priori, cette étape n'est pas nécessaire : Bob peut être admis dès lors que les autres conditions d'inscription sont satisfaites.

5. **Inscription de Bob comme participant**

   Lorsque son admission est acquise, l'application enregistre la participation de Bob dans le dépôt du groupe.

   Bob devient participant du groupe de travail. Il peut désormais contribuer à l'élaboration du document, soumettre des amendements et prendre part aux votes du groupe, conformément aux modalités de fonctionnement de celui-ci.

### 2. S'inscrire sur une liste d'attente

6. **Demande d'inscription de Chloé**

   Chloé souhaite rejoindre le même groupe, mais celui-ci compte déjà le nombre maximal de participants.

   L'application lui propose de s'inscrire sur la liste d'attente du groupe.

7. **Enregistrement de l'inscription sur la liste d'attente**

   Chloé confirme sa demande.

   L'application enregistre son inscription dans la liste d'attente du dépôt du groupe, avec son rang dans cette liste.

   Chloé n'est pas encore participante du groupe. Tant qu'elle n'a pas été admise comme participante, elle ne peut ni consulter les arguments échangés dans le groupe ni intervenir dans ses discussions.

### 3. Quitter un groupe de travail et attribuer les notes de comportement coopératif

8. **Demande de retrait d'un participant**

   Un participant décide de quitter le groupe de travail.

   Il demande à l'application d'enregistrer son retrait. Sa demande est signée et déposée dans le dépôt du groupe.

   Son départ ne supprime pas les contributions qu'il a précédemment apportées au document ni leur historique.

9. **Évaluation mutuelle du comportement coopératif**

   À la suite du départ, le participant sortant attribue une appréciation de comportement coopératif à chacun des participants qui restent dans le groupe.

   Réciproquement, chacun des participants restants attribue une appréciation de comportement coopératif au participant sortant.

   Les appréciations sont effectuées selon le scénario 45. Elles contribuent à la mise à jour des Notes de Comportement Coopératif des membres concernés.

10. **Libération d'une place dans le groupe**

    L'application enregistre le retrait du participant. Le nombre de participants du groupe diminue d'une unité et une place se libère.

    Le nombre de groupes auxquels participe le membre sortant est également diminué d'une unité.

### 4. Admission d'une personne inscrite sur la liste d'attente

11. **Sélection de la première personne sur la liste d'attente**

    Si la liste d'attente n'est pas vide, l'application identifie la personne qui y occupe le premier rang.

    Dans le cas présent, il s'agit de Chloé.

12. **Contrôle a priori de la composition, le cas échéant**

    Si le groupe a choisi de contrôler sa composition a priori, la demande d'admission de Chloé est soumise au vote des participants existants, selon le scénario 44.

    Si le groupe n'a pas choisi ce contrôle, Chloé peut être admise sans vote préalable, dès lors que les autres conditions d'inscription sont satisfaites.

13. **Inscription de Chloé comme participante**

    Lorsque son admission est acquise, l'application inscrit Chloé comme participante dans le dépôt du groupe et actualise la liste d'attente.

    Chloé devient participante du groupe et peut désormais contribuer au document et prendre part aux votes du groupe, sous réserve des règles applicables aux scrutins déjà ouverts.

## Diagramme de séquence

```mermaid id="y1p6ve"
sequenceDiagram
    actor Bob
    actor Chloé
    actor Sortant as Participant sortant
    actor Participants as Participants restants
    participant App as Application rKA
    participant DG as Dépôt du groupe

    Note over Bob,DG: Bob souhaite rejoindre le groupe

    Bob->>App: Demande de participation
    App->>DG: Consultation du nombre de participants
    App->>App: Vérification de la limite de groupes de Bob

    alt Le groupe dispose d'une place
        alt Contrôle a priori activé
            App->>Participants: Soumission de la demande d'admission
            Note over App,Participants: Vote selon le scénario 44
            Participants-->>App: Résultat du vote
        end
        App->>DG: Enregistrement de la participation de Bob
        App-->>Bob: Confirmation de son admission
    else Le groupe est complet
        App-->>Bob: Proposition d'inscription sur la liste d'attente
    end

    Note over Chloé,DG: Chloé souhaite rejoindre le groupe complet
    Chloé->>App: Demande d'inscription sur la liste d'attente
    App->>DG: Enregistrement de Chloé et de son rang
    App-->>Chloé: Confirmation de son inscription
    Note over Chloé,DG: Chloé ne peut consulter les arguments ni participer aux discussions

    Note over Sortant,DG: Un participant décide de quitter le groupe
    Sortant->>App: Demande de retrait signée
    App->>DG: Enregistrement du retrait

    App->>Participants: Demande d'évaluation du comportement coopératif du sortant
    Participants-->>App: Appréciations du sortant
    App->>Sortant: Demande d'évaluation des participants restants
    Sortant-->>App: Appréciations des participants restants
    Note over App,Participants: Évaluations selon le scénario 45

    App->>DG: Mise à jour de la liste des participants
    App->>DG: Consultation de la liste d'attente

    alt La liste d'attente n'est pas vide
        App->>Chloé: Notification de la place libérée
        alt Contrôle a priori activé
            App->>Participants: Soumission de la demande d'admission de Chloé
            Note over App,Participants: Vote selon le scénario 44
            Participants-->>App: Résultat du vote
        end
        App->>DG: Enregistrement de la participation de Chloé
        App->>DG: Actualisation de la liste d'attente
        App-->>Chloé: Confirmation de son admission
    else La liste d'attente est vide
        Note over App,DG: La place reste disponible
    end
```

## Conclusion

Le scénario permet à un membre de rejoindre un groupe de travail dans la limite du nombre maximal de participants et du nombre maximal de groupes auxquels il peut participer.

Lorsque le groupe est complet, les membres intéressés peuvent s'inscrire sur une liste d'attente. Tant qu'ils ne sont pas admis comme participants, ils ne peuvent accéder aux arguments ni aux discussions du groupe.

Lorsqu'une place se libère à la suite du départ d'un participant, la première personne de cette liste peut être admise, sous réserve du contrôle a priori de la composition si le groupe l'a activé.

Le départ d'un participant entraîne également une évaluation mutuelle du comportement coopératif entre celui-ci et les participants restants, selon le scénario 45.

## Références

- **Présentation générale de reteKuneAgi** : sections 5.4, 5.6 et 5.7.
- **rKA Analyse** : scénarios 14b, 15, 21, 22, 44, 45 et 46a.
- **rKA Glossaire métier** : Groupe de travail, Participant, Note de Comportement Coopératif, Charte et paramètres quantitatifs.
- **KuneReti — Scénario 15 : Rejoindre ou quitter un groupe de travail** : trame initiale du scénario.
