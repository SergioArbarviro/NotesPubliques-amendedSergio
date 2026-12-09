---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 46a : Constater l'inactivité d'un participant dans un groupe'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - cryptographie
  - reteKuneAgi
resume: 'Scénario d’éviction d’un participant qui n’a effectué aucune contribution (vote ou amendement) dans un groupe de travail pendant la durée maximale d’inactivité définie par la Charte. Avec une horloge centrale, l’application constate automatiquement cette inactivité ; sans horloge centrale, un autre participant peut la signaler. La place libérée peut être proposée à la première personne de la liste d’attente, après le contrôle a priori éventuel.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Constater l'inactivité d'un participant dans un groupe

## Résumé

Bob, participant au groupe de travail constitué autour du Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité », n'a effectué aucune contribution — vote ou amendement — depuis la durée maximale d'inactivité autorisée par la Charte de la communauté.

Deux modalités sont possibles :

- **Avec une horloge centrale**, l'application constate elle-même que Bob n'a effectué aucune contribution pendant une durée supérieure à la durée maximale d'inactivité. Aucun signalement par un autre participant n'est nécessaire.
- **Sans horloge centrale**, un autre participant, Fatou, constate l'inactivité de Bob à partir de l'historique des contributions et demande son éviction du groupe.

Dans les deux cas, Bob est évincé du groupe et en est informé. La place libérée peut être proposée à la première personne inscrite sur la liste d'attente. Si le groupe a choisi le contrôle de composition a priori, son admission est soumise au vote des participants, conformément au scénario 44.

L'éviction de Bob déclenche également l'appréciation réciproque du comportement coopératif entre lui et les participants restants, conformément au scénario 45.

## Acteurs

- **Bob** : participant dont l'inactivité est constatée.
- **Fatou** : participante qui constate l'inactivité de Bob et demande son éviction en l'absence d'horloge centrale.
- **Personne en tête de la liste d'attente** : membre susceptible de prendre la place libérée.
- **Autres participants** : membres du groupe qui restent inscrits après l'éviction.
- **Application rKA** : constate automatiquement l'inactivité avec une horloge centrale ; en l'absence d'horloge centrale, vérifie la demande formulée par un autre participant. Elle effectue la transition et informe les personnes concernées.
- **Dépôt du groupe** : conserve les contributions et les informations permettant de constater l'activité des participants.
- **Vérificateur logiciel** : contrôle la validité technique de la transition demandée.

## Prérequis

- Bob est participant d'un groupe de travail actif.
- La Charte de la communauté définit une durée maximale d'inactivité d'un participant dans un groupe de travail. La valeur par défaut est de **30 jours**.
- Une contribution prise en compte pour apprécier l'activité d'un participant dans le groupe est :
  - un vote ;
  - un amendement.
- Le groupe dispose d'un dépôt conservant l'historique des contributions de ses participants.
- Le système fonctionne selon l'une des deux hypothèses suivantes :
  - une horloge centrale fournit une référence temporelle commune ;
  - aucune horloge centrale n'est disponible et un participant doit signaler l'inactivité constatée.
- Le groupe peut avoir une liste d'attente de membres souhaitant le rejoindre.

## Déroulement

### (a) Avec une horloge centrale

1. **Constat automatique de l'inactivité**

   L'application compare régulièrement la date de la dernière contribution de chaque participant à la date courante fournie par l'horloge centrale.

   Lorsqu'elle constate que Bob n'a effectué aucun vote ni déposé aucun amendement pendant une durée supérieure à la durée maximale d'inactivité définie par la Charte, elle déclenche la procédure d'éviction.

   Aucun signalement par un autre participant n'est nécessaire.

2. **Vérification de la condition d'inactivité**

   L'application identifie la dernière contribution de Bob dans l'historique du dépôt du groupe et vérifie que la durée écoulée depuis cette contribution dépasse la durée maximale définie par la Charte.

   Le vérificateur logiciel contrôle que la transition demandée est conforme à cette règle.

### (b) Sans horloge centrale

3. **Constat de l'inactivité**

   Fatou constate que Bob n'a effectué aucun vote ni déposé aucun amendement dans le groupe depuis une durée qu'elle estime supérieure à la durée maximale d'inactivité définie par la Charte.

   Elle consulte l'historique du dépôt du groupe pour identifier la date de la dernière contribution de Bob.

4. **Demande d'éviction**

   Fatou demande à l'application l'éviction de Bob pour inactivité.

   La demande porte exclusivement sur la participation de Bob à ce groupe de travail. Elle ne constitue ni une demande d'exclusion de Bob de la communauté, ni une suspension de ses droits de membre dans la communauté.

5. **Vérification de la demande**

   L'application examine l'historique du dépôt du groupe et identifie la dernière contribution de Bob, c'est-à-dire son dernier vote ou amendement.

   Elle vérifie que les éléments présentés permettent de constater que la durée maximale d'inactivité est dépassée.

   Le vérificateur logiciel contrôle que la transition demandée est conforme aux règles définies par la Charte.

   Si la condition n'est pas considérée comme satisfaite, la demande d'éviction est rejetée et Bob reste participant du groupe.

### Suite commune aux deux cas

6. **Éviction de Bob**

   Si la condition d'inactivité est satisfaite, Bob est retiré de la liste des participants du groupe. L'application enregistre cette transition dans le dépôt et informe Bob ainsi que les autres participants.

   Bob reste membre de la communauté, mais n'est plus participant de ce groupe de travail.

7. **Appréciation du comportement coopératif**

   L'éviction de Bob déclenche l'appréciation réciproque prévue par le scénario 45 :

   - Bob apprécie le comportement coopératif de chacun des participants qui restent dans le groupe ;
   - chacun de ces participants apprécie le comportement coopératif de Bob.

8. **Remplacement éventuel de Bob**

   Si une liste d'attente existe, la première personne inscrite sur cette liste peut prendre la place libérée.

   Si le groupe a choisi le contrôle de composition a priori, son admission est soumise au vote des participants, conformément au scénario 44.

   Si l'admission est acceptée, l'application inscrit cette personne parmi les participants du groupe et actualise la liste d'attente.

   Si aucune liste d'attente n'existe, ou si l'admission de la personne concernée est refusée, la place reste disponible.

## Diagramme de séquence

```mermaid id="r46ain"
sequenceDiagram
    participant F as Fatou
    participant A as Application rKA
    participant D as Dépôt du groupe
    participant V as Vérificateur logiciel
    participant B as Bob
    participant P as Autres participants
    participant W as Première personne en attente

    alt Avec horloge centrale
        A->>D: Consulte les dernières contributions de Bob
        D-->>A: Fournit la date de la dernière contribution
        A->>A: Compare avec la date courante de l'horloge centrale
        A->>V: Soumet le constat d'inactivité
        V->>V: Vérifie le dépassement de la durée maximale
    else Sans horloge centrale
        F->>D: Consulte l'historique des contributions de Bob
        D-->>F: Fournit les dates des votes et amendements
        F->>A: Demande l'éviction de Bob pour inactivité
        A->>D: Consulte la dernière contribution de Bob
        D-->>A: Fournit la date de cette contribution
        A->>V: Soumet la demande et les données de l'historique
        V->>V: Vérifie les éléments permettant de constater l'inactivité
    end

    alt Condition d'inactivité satisfaite
        V-->>A: Confirme la légalité de l'éviction
        A->>D: Enregistre l'éviction de Bob
        A-->>B: Notifie son éviction du groupe
        A-->>P: Notifie l'éviction de Bob

        Note over B,P: Appréciation réciproque du comportement coopératif (scénario 45)

        opt Une personne est inscrite sur la liste d'attente
            A-->>W: Propose la place libérée
            opt Contrôle a priori activé
                P->>A: Votent sur l'admission (scénario 44)
            end
            A->>D: Enregistre l'admission si elle est acceptée
            A-->>W: Informe de la décision
        end
    else Condition d'inactivité non satisfaite
        V-->>A: Rejette l'éviction
        A-->>F: Informe du rejet si une demande a été formulée
        A-->>B: Bob reste participant
    end
```

## Conclusion

Un participant qui ne contribue plus au travail d'un groupe pendant une durée supérieure à la limite définie par la Charte peut être évincé de ce groupe.

Avec une horloge centrale, l'application constate automatiquement le dépassement de cette durée et déclenche la procédure d'éviction. Sans horloge centrale, un autre participant doit constater l'inactivité et demander l'éviction ; l'application et le vérificateur logiciel examinent alors les éléments disponibles dans l'historique du dépôt.

L'éviction ne remet pas en cause l'appartenance de la personne à la communauté. La place libérée peut être proposée à la première personne de la liste d'attente, sous réserve du contrôle de composition a priori éventuellement choisi par le groupe. L'éviction déclenche également l'appréciation réciproque du comportement coopératif prévue par le scénario 45.

## Points restant à préciser

- **Constat de l'inactivité sans horloge centrale** : l'historique du dépôt permet de connaître la date de la dernière contribution, mais il reste à déterminer comment le vérificateur peut établir de manière univoque et incontestable que la durée maximale d'inactivité est effectivement dépassée en l'absence d'une référence temporelle commune.
- **Avertissement préalable** : le glossaire prévoit un paramètre relatif à l'avertissement avant une échéance, dont la valeur reste à fixer. Il reste à préciser si et quand Bob doit être averti avant que son inactivité puisse entraîner son éviction.

## Références

- **Présentation générale de reteKuneAgi** : fonctionnement des groupes de travail.
- **Analyse succincte de reteKuneAgi** : scénarios 15, 44, 45, 46a et 46b.
- **Glossaire métier de reteKuneAgi** : Participant, Groupe de travail, durée maximale d'inactivité d'un participant avant éviction de son groupe de travail, Avertissement avant une échéance.
- **KuneReti** : Scénario 46 — Constater l'inactivité d'un participant ou d'un groupe.