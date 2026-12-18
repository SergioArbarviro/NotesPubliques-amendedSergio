---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 07 — Relier deux communautés'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - decentralisation
  - cryptographie
  - reteKuneAgi
resume: 'À la suite d’un vote favorable, une communauté inscrit dans son dépôt un lien signé vers le dépôt d’une autre communauté, afin que ses membres puissent consulter les Problèmes et les Propositions d’Action publiés par celle-ci. Le lien est unilatéral : aucune réciprocité n’est exigée.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# rKA Scénario 07 — Relier deux communautés

## Résumé

Driss, membre de la Coopérative des Tilleuls, souhaite que les membres de sa communauté puissent consulter les Problèmes et les Propositions d’Action publiés par l’association des Jardins du Canal.

La Coopérative des Tilleuls soumet cette ouverture à un vote de ses membres. Si le résultat est favorable, une autorité de la communauté inscrit dans le dépôt de celle-ci un lien de catalogue signé vers le dépôt des Jardins du Canal.

Les membres des Tilleuls peuvent alors consulter les contenus publiés par les Jardins du Canal, sans pour autant devenir membres de cette association ni acquérir le droit d'y voter ou d'y affecter des Jetons de Priorité.

Le lien n'est pas nécessairement réciproque : les Jardins du Canal restent libres de ne pas ouvrir leurs propres contenus aux membres des Tilleuls.

## Acteurs en jeu

- **Driss** : membre de la Coopérative des Tilleuls, à l'initiative de la demande.
- **Les membres de la Coopérative des Tilleuls** : ils décident par un vote de l'ouverture de l'accès en lecture.
- **L'autorité de la Coopérative des Tilleuls** : elle inscrit et signe le lien dans le dépôt de sa communauté, conformément au résultat du vote.
- **Les membres de la Coopérative des Tilleuls** : ils consultent les contenus de la communauté liée depuis leur application.
- **L'application reteKuneAgi** : elle vérifie l'identité du dépôt distant, suit les liens de catalogue et donne accès aux contenus autorisés.
- **Les dépôts des deux communautés** : ils contiennent respectivement le lien de catalogue et les contenus publiés.

## Prérequis

- La Coopérative des Tilleuls et l'association des Jardins du Canal disposent chacune de leur dépôt de communauté.
- Driss est membre de la Coopérative des Tilleuls.
- Driss dispose du QR code des Jardins du Canal, qui contient l'adresse de leur dépôt de communauté et l'empreinte de leur clé racine.
- Le dépôt des Jardins du Canal est accessible en lecture et permet de consulter les Problèmes et les Propositions d’Action publiés.

## Étapes du scénario

1. **Proposer l'ouverture de l'accès en lecture**

   Driss propose à la Coopérative des Tilleuls d'ouvrir à ses membres l'accès en lecture aux contenus publiés par l'association des Jardins du Canal : ses Problèmes et ses Propositions d’Action.

   La proposition est soumise à un vote de l'ensemble des membres de la Coopérative des Tilleuls.

2. **Voter sur l'ouverture de l'accès**

   Les membres de la Coopérative des Tilleuls se prononcent sur la proposition, selon les modalités de scrutin définies par la Charte de leur communauté.

   Le scrutin est clôturé au terme de la durée prévue par la Charte, si une horloge centrale est utilisée. En l'absence d'horloge centrale, aucune solution n'est actuellement identifiée pour déterminer de manière univoque et incontestable l'instant de clôture.

   Si le résultat du scrutin est défavorable, la procédure s'arrête : aucun lien n'est inscrit dans le dépôt de la Coopérative des Tilleuls.

3. **Vérifier l'identité de la communauté destinataire**

   Si le résultat du scrutin est favorable, Driss scanne le QR code des Jardins du Canal.

   Son application récupère le dépôt de communauté correspondant à l'adresse indiquée dans le QR code et vérifie que son authenticité est conforme à l'empreinte de la clé racine contenue dans celui-ci.

   Si cette vérification échoue, l'application ne propose pas de créer le lien.

4. **Créer le lien de catalogue**

   Après vérification, l'application prépare un lien de catalogue dans le dépôt de la Coopérative des Tilleuls.

   Ce lien contient :
   - l'adresse du dépôt de communauté des Jardins du Canal ;
   - l'empreinte de leur clé racine ;
   - la portée de l'accès accordé : lecture des Problèmes et des Propositions d’Action publiés par cette communauté.

   Le lien est signé par une autorité de la Coopérative des Tilleuls, sur la foi du scrutin qui a décidé cette ouverture.

5. **Enregistrer le lien dans le dépôt de communauté**

   L'autorité soumet le fichier signé à la procédure d'intégration dans le dépôt de la Coopérative des Tilleuls.

   Le vérificateur logiciel contrôle que l'écriture est correctement signée et que la transition est autorisée par le résultat du scrutin.

   Une fois le lien intégré, il figure dans la liste des liens de catalogue du dépôt de la Coopérative des Tilleuls.

6. **Découvrir le lien et consulter les contenus distants**

   À la synchronisation suivante, l'application de chaque membre des Tilleuls découvre le nouveau lien de catalogue.

   Elle lui propose d'accéder aux contenus des Jardins du Canal, en distinguant clairement ceux-ci des contenus de sa propre communauté.

   Le membre peut consulter les Problèmes et les Propositions d’Action publiés par les Jardins du Canal.

   Cet accès est strictement limité à la lecture : il ne lui confère ni la qualité de membre des Jardins du Canal, ni le droit de participer à ses scrutins, ni celui d'y affecter des Jetons de Priorité.

7. **Conserver l'indépendance des deux communautés**

   L'inscription du lien dans le dépôt des Tilleuls ne modifie pas le dépôt des Jardins du Canal.

   L'association des Jardins du Canal n'a aucune obligation d'inscrire un lien réciproque vers la Coopérative des Tilleuls. Elle reste libre de décider séparément si elle souhaite ouvrir ses propres contenus en lecture aux membres de cette dernière.

   La fédération des communautés résulte de l'ensemble des liens de catalogue que chacune décide d'établir. Il n'existe pas d'annuaire central des communautés.

8. **Retirer éventuellement le lien**

   La Coopérative des Tilleuls peut décider ultérieurement de retirer le lien vers les Jardins du Canal, par un nouveau vote de ses membres.

   Si le résultat de ce vote est favorable au retrait, une autorité inscrit dans le dépôt de la communauté un fichier signé qui retire le lien de catalogue.

   Ce retrait n'exige pas l'accord des Jardins du Canal et ne modifie pas leur dépôt.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    actor D as Driss
    actor M as Membres des Tilleuls
    participant A as Application reteKuneAgi
    participant T as Dépôt des Tilleuls
    participant J as Dépôt des Jardins du Canal
    participant V as Vérificateur logiciel

    D->>M: Propose l'ouverture de l'accès en lecture
    M->>T: Vote sur la proposition
    T-->>A: Résultat du scrutin

    alt Vote favorable
        D->>A: Scanne le QR code des Jardins du Canal
        A->>J: Récupère le dépôt de communauté
        J-->>A: Dépôt et notice
        A->>A: Vérifie l'empreinte de la clé racine
        A->>T: Prépare le lien de catalogue
        Note over A,T: Adresse, empreinte de la clé racine, portée de l'accès
        T->>V: Soumet le lien signé
        V->>V: Vérifie signature et légalité de la transition
        V-->>T: Autorise l'intégration
        T-->>A: Lien de catalogue enregistré
        A-->>M: Propose l'accès aux contenus des Jardins
        M->>A: Consulte les Problèmes et Propositions d'Action
        A->>J: Lit les contenus publiés
        J-->>A: Contenus accessibles en lecture
    else Vote défavorable
        Note over D,T: Aucun lien n'est créé
    end

    opt Retrait ultérieur du lien
        M->>T: Vote sur le retrait du lien
        T->>V: Soumet le retrait signé
        V-->>T: Vérifie et autorise la transition
        Note over T,J: Le retrait ne modifie pas le dépôt des Jardins du Canal
    end
```

## Conclusion

Relier deux communautés permet aux membres de l'une de consulter les Problèmes et les Propositions d’Action publiés par l'autre, sans fusionner leurs dépôts ni leurs instances démocratiques.

Chaque communauté reste souveraine sur ses membres, ses scrutins et ses contenus. L'ouverture de l'accès en lecture est décidée par un vote de la communauté qui souhaite consulter les contenus de l'autre. Elle est matérialisée par un lien de catalogue signé dans son propre dépôt.

La fédération est ainsi décentralisée et sans annuaire central : elle est constituée par la somme des liens de catalogue établis par les communautés. Ces liens sont indépendants les uns des autres et ne supposent aucune réciprocité.

## Points restant à préciser

- La clôture du scrutin sans horloge centrale : aucune solution n'est actuellement identifiée pour fixer de manière univoque et incontestable l'instant de clôture.
- Les modalités précises de retrait d'un lien de catalogue dans le dépôt, notamment la transition d'état correspondante.

## Références

- Présentation générale de reteKuneAgi, notamment la description du dépôt de communauté et de son rôle de catalogue.
- rKA Analyse, scénario 7 — Relier deux communautés.
- Glossaire métier reteKuneAgi :
  - Communauté ;
  - Dépôt ;
  - Lien de catalogue ;
  - QR code ;
  - Autorité ;
  - Signature ;
  - Scrutin ;
  - Vérificateur.
- KuneReti Scénario 07 — Relier deux communautés (scénario générique d'inspiration).