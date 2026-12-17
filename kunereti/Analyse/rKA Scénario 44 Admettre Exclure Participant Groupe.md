---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 44 : Admettre ou exclure un participant par un vote du groupe'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - cryptographie
  - reteKuneAgi
resume: 'Scénario de contrôle de la composition d’un groupe de travail : vote à la majorité qualifiée définie par la Charte du groupe pour admettre un nouveau participant ou exclure un participant existant, avec une durée de validité des décisions destinée à éviter les votes répétés.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Admettre ou exclure un participant par un vote du groupe

## Résumé

Le groupe de travail « Des vélos partagés » a choisi de contrôler sa composition, à l’entrée et à la sortie. Chloé demande à rejoindre le groupe et les participants votent sur son admission, en tenant notamment compte de sa Note de Comportement Coopératif.

Plus tard, Bob demande l’exclusion d’Alice, dont le comportement nuit au travail collectif. Un scrutin est organisé parmi les participants, à l’exception d’Alice, qui est informée de la demande et peut y répondre, mais ne prend pas part au vote.

Dans les deux cas, la décision est prise à la majorité qualifiée définie par la Charte du groupe. Une durée de validité est associée à chaque décision afin d’éviter la répétition de demandes identiques.

## Acteurs

- **Participants** : membres inscrits dans le groupe de travail.
- **Chloé** : membre de la communauté qui demande à rejoindre le groupe.
- **Alice** : participante dont l’exclusion est demandée.
- **Bob** : participant qui demande l’exclusion d’Alice.
- **Application rKA** : assure le déroulement des scrutins et l'enregistrement de leurs résultats.
- **Dépôt du groupe** : conserve les demandes, les scrutins, les décisions et les modifications de la liste des participants.

## Prérequis

- Le groupe de travail a choisi l'une des quatre valeurs possibles pour le contrôle de sa composition :
  - aucun contrôle ;
  - contrôle a priori ;
  - contrôle a posteriori ;
  - contrôle a priori et a posteriori.
- La Charte du groupe définit la majorité qualifiée nécessaire à l'adoption d'une décision.
- La Charte du groupe définit la durée de validité des décisions relatives à l'admission ou à l'exclusion d'un participant.
- La durée des scrutins est définie conformément aux règles applicables aux votes du groupe.
- Pour une demande d'admission, le groupe dispose d'une place disponible. Si le groupe est complet, le demandeur est inscrit sur la liste d'attente, conformément au scénario 15.

## Déroulement

### Admission d'un nouveau participant

1. **Demande d'admission**

   Chloé demande à rejoindre le groupe de travail.

   Si le groupe a choisi le contrôle a priori, et qu'une place est disponible, l'application ouvre un scrutin sur son admission. Si le groupe est complet, Chloé est inscrite sur la liste d'attente, conformément au scénario 15.

   Si le groupe n'a choisi aucun contrôle a priori, l'admission suit la procédure décrite dans le scénario 15, sans scrutin préalable.

2. **Examen de la candidature et vote**

   Lorsque le contrôle a priori est activé, les participants peuvent consulter le profil de Chloé et sa Note de Comportement Coopératif, conformément au scénario 45.

   Ils votent sur son admission en choisissant entre Oui, Non et Abstention.

3. **Décision d'admission**

   À la clôture du scrutin, l'application procède au dépouillement.

   Chloé est admise si les votes favorables atteignent la majorité qualifiée définie par la Charte du groupe. À titre d'exemple illustratif, cette majorité pourrait être fixée aux deux tiers des suffrages exprimés.

   Dans le cas contraire, sa demande est refusée. L'application enregistre la décision et sa durée de validité. Une nouvelle demande d'admission ne peut pas être présentée avant l'expiration de cette durée.

   Si Chloé est admise, l'application l'inscrit parmi les participants du groupe.

### Exclusion d'un participant existant

4. **Demande d'exclusion**

   Bob demande l'exclusion d'Alice et expose les motifs de sa demande dans un message adressé au groupe.

   Lorsque le contrôle a posteriori est activé, l'application ouvre un scrutin d'exclusion auprès des participants, à l'exception d'Alice.

5. **Information de la personne concernée**

   Alice est informée de la demande d'exclusion et des motifs avancés par Bob. Elle peut répondre à ces motifs et faire connaître ses arguments aux autres participants.

   Elle ne prend pas part au scrutin.

6. **Vote sur l'exclusion**

   Les participants, à l'exception d'Alice, votent sur son exclusion en choisissant entre Oui, Non et Abstention.

7. **Décision d'exclusion**

   À la clôture du scrutin, l'application procède au dépouillement.

   Alice est exclue si les votes favorables à son exclusion atteignent la majorité qualifiée définie par la Charte du groupe. À titre d'exemple illustratif, cette majorité pourrait être fixée aux deux tiers des suffrages exprimés.

   Dans le cas contraire, Alice reste participante. L'application enregistre la décision et sa durée de validité. Une nouvelle demande d'exclusion ne peut pas être présentée avant l'expiration de cette durée.

8. **Conséquences de l'exclusion**

   Si Alice est exclue, elle cesse d'être participante du groupe. Les contributions qu'elle a apportées au travail collectif restent conservées dans le dépôt et dans l'historique du groupe.

   Alice note le comportement coopératif des participants restants et chacun de ces participants note celui d'Alice, conformément au scénario 45.

   La place libérée peut être proposée à la première personne inscrite sur la liste d'attente, selon la procédure du scénario 15. Si le contrôle a priori est activé, son admission fait l'objet du vote préalable prévu par ce scénario.

9. **Durée de validité des décisions**

   Une décision d'admission ou d'exclusion est valable pendant la durée définie par la Charte du groupe.

   Pendant cette période, une demande d'admission précédemment refusée ou une demande d'exclusion précédemment rejetée ne peut pas être soumise à un nouveau vote.

## Diagramme de séquence

```mermaid
sequenceDiagram
    participant C as Chloé
    participant B as Bob
    participant A as Application rKA
    participant G as Dépôt du groupe
    participant P as Participants
    participant Al as Alice

    C->>A: Demande à rejoindre le groupe
    A->>G: Vérifie le contrôle a priori et la capacité d'accueil
    A->>G: Ouvre le scrutin d'admission
    G-->>P: Notifie le scrutin
    P->>G: Votent Oui, Non ou Abstention
    G->>G: Clôture et dépouille le scrutin

    alt Majorité qualifiée atteinte
        G-->>C: Admission acceptée
        A->>G: Inscrit Chloé comme participante
    else Majorité qualifiée non atteinte
        G-->>C: Admission refusée
        G->>G: Enregistre la durée de validité de la décision
    end

    B->>A: Demande l'exclusion d'Alice et expose ses motifs
    A->>G: Ouvre le scrutin d'exclusion
    G-->>Al: Notifie la demande et ses motifs
    Al->>G: Peut répondre aux motifs
    G-->>P: Ouvre le scrutin, Alice ne vote pas
    P->>G: Votent Oui, Non ou Abstention
    G->>G: Clôture et dépouille le scrutin

    alt Majorité qualifiée atteinte
        G-->>Al: Exclusion prononcée
        A->>G: Retire Alice de la liste des participants
        Note over Al,P: Évaluation mutuelle du comportement coopératif (scénario 45)
        A->>G: Traite la place libérée selon le scénario 15
    else Majorité qualifiée non atteinte
        G-->>Al: Alice reste participante
        G->>G: Enregistre la durée de validité de la décision
    end
```

## Conclusion

Le contrôle de la composition d'un groupe de travail peut être désactivé, porter uniquement sur les admissions, uniquement sur les exclusions, ou porter sur les deux.

Lorsque le contrôle a priori ou a posteriori est activé, les décisions sont prises par les participants selon la majorité qualifiée définie dans la Charte du groupe. La personne visée par une demande d'exclusion est informée et peut répondre, mais ne participe pas au vote.

Les contributions d'un participant exclu restent conservées dans l'historique du groupe. Enfin, la durée de validité des décisions empêche la répétition immédiate de demandes d'admission ou d'exclusion identiques.

## Points restant à préciser

- **Durée de validité des décisions** : la Charte doit fixer la durée pendant laquelle une décision d'admission ou d'exclusion ne peut pas être remise en cause par une nouvelle demande.
- **Clôture des scrutins sans serveur de temps central** : les scrutins doivent être clos au terme de la durée prévue, mais aucun mécanisme n'est actuellement spécifié pour déterminer de manière univoque et incontestable cet instant en l'absence d'une horloge centrale.

## Références

- **Présentation générale de reteKuneAgi** : sections 5.4 et 5.6.
- **Analyse succincte de reteKuneAgi** : scénarios 14b, 15, 44, 45 et 46a.
- **Glossaire métier de reteKuneAgi** : Groupe de travail, Participant, Note de Comportement Coopératif, Scrutin, Bulletin, Majorité qualifiée.
- **KuneReti** : Scénario 44 — Admettre ou exclure un participant par un vote du groupe.