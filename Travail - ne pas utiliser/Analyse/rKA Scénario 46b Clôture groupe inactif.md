
---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 46b : Constater l’inactivité d’un groupe'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - cryptographie
  - reteKuneAgi
resume: 'Scénario de clôture d’un groupe de travail qui n’a pas eu d’activité pendant une durée supérieure à la durée maximale définie par la Charte. Avec une horloge centrale, l’application constate automatiquement cette inactivité ; sans horloge centrale, un membre peut la signaler et demander la clôture. Les participants sont informés, s’apprécient mutuellement et le dépôt du groupe reste archivé.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Constater l'inactivité d'un groupe

## Résumé

Émile constate que le groupe animé par Chloé autour du Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité » n'a pas eu d'activité depuis une durée supérieure à la durée maximale d'inactivité définie par la Charte.

Deux modalités sont possibles :
- avec une horloge centrale, l'application constate elle-même l'inactivité ;
- sans horloge centrale, Émile constate l'inactivité et demande la clôture du groupe.

Si la condition d'inactivité est satisfaite, le groupe est clos, ses participants en sont informés et s'apprécient mutuellement selon le scénario 45. Le nombre de groupes de travail auxquels participe chacun d'eux est diminué de un. Le dépôt et son historique restent disponibles et peuvent servir de base à un nouveau groupe selon le scénario 22.

La publication du document entraîne quant à elle la clôture naturelle du groupe, conformément au scénario 31. Un groupe dont le document a été publié n'existe donc plus et ne relève pas du présent scénario.

## Acteurs

- Émile, membre de la communauté ;
- Chloé, membre ayant animé le groupe de travail ;
- les autres participants du groupe ;
- l'application reteKuneAgi ;
- le dépôt du groupe de travail ;
- le dépôt de la communauté ;
- le vérificateur logiciel.

## Prérequis

- Le groupe de travail est recensé dans le dépôt de la communauté.
- La durée maximale d'inactivité d'un groupe est définie par la Charte. Cette durée reste à fixer dans reteKuneAgi.
- Le groupe n'a pas déjà été clos, notamment à la suite de la publication de son document selon le scénario 31.
- L'activité du groupe est appréciée à partir des événements suivants :
  - la création du groupe ;
  - l'atteinte du quorum nécessaire à l'activation du groupe, puis toute nouvelle atteinte de ce quorum après une période durant laquelle le nombre de participants est devenu inférieur au quorum ;
  - l'adoption d'une nouvelle version du document sur lequel le groupe travaille, qu'il s'agisse d'un Problème ou d'une Proposition d'Action.
- Le dépôt du groupe conserve l'historique des événements permettant de déterminer les dates correspondantes.
- Deux hypothèses sont envisagées : avec ou sans horloge centrale.

## Déroulement

### Avec une horloge centrale

1. L'application compare régulièrement la date de la dernière activité du groupe à la date courante fournie par l'horloge centrale.
2. La date de dernière activité correspond à la date du dernier événement pertinent parmi :
   - la création du groupe ;
   - la dernière atteinte du quorum nécessaire à son activation, ou sa nouvelle atteinte après une période où le nombre de participants était devenu inférieur au quorum ;
   - l'adoption de la dernière version du document sur lequel le groupe travaille, qu'il s'agisse d'un Problème ou d'une Proposition d'Action.
3. Si la durée écoulée depuis cette dernière activité dépasse la durée maximale définie par la Charte, l'application déclenche automatiquement la procédure de clôture, sans qu'un membre ait à signaler l'inactivité.
4. L'application soumet les informations nécessaires au vérificateur logiciel, qui vérifie que la durée maximale d'inactivité est bien dépassée.

### Sans horloge centrale

5. Émile constate que le groupe n'a pas eu d'activité depuis une durée qui lui paraît supérieure à la durée maximale définie par la Charte. Il consulte l'historique du groupe pour examiner les dates des événements pertinents :
   - création du groupe ;
   - dernière atteinte du quorum nécessaire à son activation, ou nouvelle atteinte de ce quorum après une période où le nombre de participants était devenu inférieur au quorum ;
   - adoption de la dernière version du document sur lequel le groupe travaille, qu'il s'agisse d'un Problème ou d'une Proposition d'Action.
6. Émile demande à l'application la clôture du groupe pour inactivité. Il ne s'agit pas d'une demande d'exclusion d'un participant.
7. L'application examine l'historique et soumet au vérificateur logiciel la demande et les éléments permettant de vérifier la durée écoulée. Si les données disponibles ne permettent pas d'établir que la durée maximale est dépassée, la demande est rejetée et le groupe conserve son état antérieur.

### Suite commune

8. Si la condition d'inactivité est satisfaite, le groupe est clos. La transition est enregistrée dans le dépôt de la communauté et tous les participants en sont informés.
9. Tous les participants s'attribuent mutuellement une Note de Comportement Coopératif, selon le scénario 45.
10. Pour chaque participant, le nombre de groupes de travail auxquels il participe est diminué de un. Il peut ainsi rejoindre un autre groupe, dans la limite du nombre maximal de groupes auquel un membre peut participer.
11. Le dépôt du groupe et son historique sont conservés. Un membre peut les utiliser comme base pour créer un nouveau groupe, en dupliquant le dépôt selon le scénario 22.

## Diagramme de séquence

```mermaid
sequenceDiagram
    participant E as Émile
    participant A as Application rKA
    participant D as Dépôt du groupe
    participant C as Dépôt de communauté
    participant V as Vérificateur logiciel
    participant P as Participants

    alt Avec horloge centrale
        A->>D: Consulte les événements d'activité du groupe
        D-->>A: Fournit les dates des événements
        A->>A: Compare la dernière activité à la date courante
        A->>V: Soumet le constat d'inactivité
        V->>V: Vérifie le dépassement de la durée maximale
    else Sans horloge centrale
        E->>D: Consulte l'historique du groupe
        D-->>E: Fournit les dates des événements d'activité
        E->>A: Demande la clôture du groupe pour inactivité
        A->>D: Consulte l'historique du groupe
        D-->>A: Fournit les dates des événements d'activité
        A->>V: Soumet la demande et les éléments de l'historique
        V->>V: Vérifie les éléments permettant de constater l'inactivité
    end

    alt Condition d'inactivité satisfaite
        V-->>A: Confirme que la clôture est justifiée
        A->>C: Enregistre la clôture du groupe
        A-->>P: Informe tous les participants

        Note over P: Appréciation réciproque du comportement coopératif (scénario 45)

        A->>C: Diminue de un le nombre de groupes de chaque participant
        Note over D,C: Le dépôt et son historique restent archivés
    else Condition d'inactivité non satisfaite
        V-->>A: Rejette la clôture
        A-->>E: Informe du rejet si une demande a été formulée
        Note over D,C: Le groupe conserve son état antérieur
    end
```

## Conclusion

Un groupe de travail qui n'a pas eu d'activité pendant une durée supérieure à la durée maximale définie par la Charte peut être clos pour inactivité.

- Avec une horloge centrale, l'application constate automatiquement le dépassement et déclenche la procédure de clôture.
- Sans horloge centrale, un membre constate l'inactivité et demande la clôture ; l'application et le vérificateur logiciel examinent alors l'historique du groupe.
- La clôture entraîne l'information des participants, leur appréciation réciproque du comportement coopératif et la diminution du nombre de groupes auxquels chacun participe.
- Le dépôt et son historique sont conservés et peuvent être dupliqués pour constituer un nouveau groupe.
- La publication du document entraîne la clôture naturelle du groupe selon le scénario 31 ; un groupe ayant publié son document n'existe donc plus et n'est pas concerné par le présent scénario.

## Points restant à préciser

1. **Durée maximale d'inactivité d'un groupe** : la Charte doit fixer cette durée. La valeur de 60 jours figurant dans le scénario historique de KuneAgi n'est pas reprise comme valeur par défaut dans reteKuneAgi.
2. **Constat sans horloge centrale** : comment établir de manière univoque et incontestable que la durée maximale d'inactivité est dépassée ?
3. **Avertissement préalable** : reste à déterminer si les participants doivent être avertis avant que la durée maximale soit atteinte et, le cas échéant, combien de temps à l'avance.

## Références

- Présentation générale de reteKuneAgi : fonctionnement des groupes de travail.
- Analyse succincte de reteKuneAgi : scénarios 14b, 21, 22, 31, 45, 46a et 46b.
- Glossaire métier : Groupe de travail, Participant, Itération, Quorum.
- KuneReti Scénario 46 — Constater l'inactivité d'un participant ou d'un groupe.
