---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 31 — Sélectionner une Proposition d’Action'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - cryptographie
  - reteKuneAgi
resume: 'Sélectionner une Proposition d’Action par Jugement Majoritaire lorsque les conditions définies par la Charte sont simultanément satisfaites, puis constituer son Équipe de mise en œuvre ou, à défaut de volontaires, procéder éventuellement à sa désélection.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# 31. Sélectionner une Proposition d’Action

## Acteurs

- **Émile, Fatou et Gerhard** : membres du groupe de travail qui a élaboré la Proposition d’Action « Louer un garage à vélos mobile à la municipalité ».
- **Driss** : membre de la communauté.

## Prérequis

- La Proposition d’Action a été publiée à l’issue du processus de travail en groupe et de contrôle de conformité.
- Elle répond à un Problème publié et priorisé par les membres de la communauté.
- Les membres de la communauté peuvent porter ou modifier leurs jugements sur les Propositions d’Action publiées, conformément au scénario 30b.
- Les membres peuvent affecter ou retirer leurs Jetons de Priorité, conformément au scénario 30a.
- La Charte définit :
  - le nombre minimal de Jetons de Priorité que doit avoir reçu un Problème pour que les Propositions d’Action qui lui répondent puissent être sélectionnées ;
  - le quorum de jugements requis pour une Proposition d’Action ;
  - la mention médiane minimale requise pour une Proposition d’Action ;
  - la durée laissée aux anciens participants du groupe de travail pour constituer l’Équipe de mise en œuvre.

## Déroulement

1. **Surveiller en permanence les conditions de sélection**

   Le vote sur les Propositions d’Action est permanent : il ne se clôt pas au terme d’une durée prédéfinie.

   Les membres peuvent continuer à porter ou à modifier leurs jugements sur les Propositions d’Action publiées, ainsi qu’à affecter ou retirer leurs Jetons de Priorité, tant que les conditions de sélection ne sont pas toutes satisfaites.

   Le système vérifie périodiquement, au moyen d’une tâche de fond, ou à la demande d’un membre, si les quatre conditions suivantes sont simultanément réunies pour une Proposition d’Action :

   1. Le Problème auquel elle répond a reçu le nombre minimal de Jetons de Priorité fixé par la Charte.
   2. La Proposition d’Action est sélectionnée par Jugement Majoritaire parmi toutes les Propositions d’Action concurrentes répondant à ce Problème.
   3. Elle a reçu un nombre de jugements strictement supérieur au quorum défini par la Charte.
   4. Sa mention médiane est strictement supérieure au seuil minimal défini par la Charte (par défaut : « Bien »).

   Tant qu’une seule de ces conditions manque, le vote reste ouvert et les membres peuvent continuer à intervenir.

2. **Clore le vote lorsque les quatre conditions sont satisfaites**

   Dès que le système constate que les quatre conditions sont simultanément satisfaites, le vote est clos pour la Proposition d’Action concernée.

   Le système fige alors la liste des jugements reçus. Aucun membre ne peut plus ajouter ou modifier son jugement sur cette Proposition d’Action.

3. **Dépouiller et présenter le résultat**

   Le système procède au dépouillement du Jugement Majoritaire selon les modalités du scénario 20.

   Les résultats sont présentés de la même manière que dans ce scénario. Chaque membre peut refaire le calcul sur son propre téléphone ou ordinateur afin de vérifier le résultat.

   Le résultat du dépouillement est soumis à plusieurs co-signatures de membres, nécessaires pour en valider l'enregistrement.

4. **Enregistrer la sélection et en informer la communauté**

   Une fois le résultat validé, le système :

   - enregistre la Proposition d’Action comme sélectionnée ;
   - informe tous les membres de la communauté de ce résultat ;
   - restitue à chaque propriétaire les Jetons de Priorité qui avaient été attribués au Problème auquel répond la Proposition d’Action sélectionnée.

5. **Inviter les anciens participants à constituer l’Équipe de mise en œuvre**

   Le système informe les membres qui participaient au groupe de travail au moment où celui-ci a publié la Proposition d’Action qu’ils ont la possibilité de participer à son Équipe de mise en œuvre.

   Émile, Fatou et Gerhard, qui faisaient partie de ce groupe de travail, acceptent l’invitation. Leurs pseudonymes sont inscrits dans la liste des membres de l’Équipe de mise en œuvre.

   L’Équipe de mise en œuvre travaille dans un cadre extérieur à reteKuneAgi, par exemple dans un espace de travail partagé comme Nextcloud. En effet, l’objet de reteKuneAgi est d’élaborer et de sélectionner les actions engageant les ressources d’un collectif, et non de les réaliser une fois sélectionnées.

   L’Équipe utilise également un autre canal pour informer la communauté de la réalisation ultérieure de la Proposition d’Action.

6. **Constater l’absence de volontaires au terme du délai**

   Si aucun ancien participant au groupe de travail n’accepte de faire partie de l’Équipe de mise en œuvre au terme de la durée fixée par la Charte (7 jours par défaut), Driss peut demander la désélection de la Proposition d’Action.

   Le système vérifie que les conditions de désélection sont satisfaites, notamment que le délai est écoulé et qu'aucun ancien participant n'a accepté de rejoindre l'Équipe de mise en œuvre.

7. **Enregistrer une éventuelle désélection**

   Si la demande de Driss est recevable, le système :

   - enregistre la Proposition d’Action comme désélectionnée ;
   - informe tous les membres de la communauté de ce résultat ;
   - archive la Proposition d’Action.

   Une Proposition d’Action désélectionnée peut être dupliquée ultérieurement, conformément au scénario 22.

   La désélection ne déclenche aucun mouvement des Jetons de Priorité : ceux-ci restent à la disposition de leurs détenteurs respectifs.

8. **Poursuivre la réalisation de l’action en dehors de reteKuneAgi**

   Lorsque l’Équipe de mise en œuvre est constituée, ses membres organisent et réalisent l’action dans le cadre de leur choix, en dehors de reteKuneAgi.

   Ils utilisent également un canal distinct pour communiquer à la communauté les informations relatives à cette réalisation.

## Diagramme de séquence

```mermaid
sequenceDiagram
    actor M as Membres
    actor D as Driss
    participant A as Application rKA
    participant P as Proposition d'Action
    participant E as Équipe de mise en œuvre

    loop Tant que les quatre conditions ne sont pas satisfaites
        M->>A: Porte ou modifie ses jugements (scénario 30b)
        M->>A: Affecte ou retire des Jetons de Priorité (scénario 30a)
        A->>A: Vérifie périodiquement les quatre conditions
        opt À la demande d'un membre
            M->>A: Demande de vérifier les conditions
            A->>A: Vérifie les quatre conditions
        end
    end

    A->>P: Clôture le vote et fige les jugements
    A->>A: Dépouille le Jugement Majoritaire (scénario 20)
    A-->>M: Présente les résultats
    M->>A: Co-signent le résultat
    A->>P: Enregistre la sélection
    A-->>M: Informe la communauté
    A->>A: Restitue les Jetons de Priorité à leurs propriétaires
    A-->>E: Invite les anciens participants du groupe de travail
    E->>A: Accepte l'invitation
    A->>E: Enregistre les pseudonymes des membres de l'Équipe
    Note over E: L'Équipe réalise l'action en dehors de reteKuneAgi

    opt Aucun ancien participant ne rejoint l'Équipe au terme du délai
        D->>A: Demande la désélection
        A->>A: Vérifie les conditions de désélection
        A->>P: Enregistre la désélection et archive la Proposition
        A-->>M: Informe la communauté
        Note over A,M: Aucun mouvement des Jetons de Priorité
    end
```

## Conclusion

Le vote sur les Propositions d’Action est permanent. La sélection intervient dès que les quatre conditions définies par la Charte sont simultanément satisfaites : priorisation suffisante du Problème, sélection par Jugement Majoritaire, nombre de jugements supérieur au quorum et mention médiane supérieure au seuil minimal.

La sélection déclenche la restitution des Jetons de Priorité attribués au Problème et l'invitation des anciens participants du groupe de travail à constituer une Équipe de mise en œuvre. Cette équipe réalise ensuite l'action en dehors de reteKuneAgi.

Si aucun ancien participant ne se porte volontaire dans le délai prévu, la Proposition d’Action peut être désélectionnée à la demande d'un membre. Cette désélection n'a aucune incidence sur les Jetons de Priorité, qui restent à la disposition de leurs détenteurs.

## Références

- Présentation générale de reteKuneAgi :
  - § 4.2.2 — Les Jetons de Priorité ;
  - § 5 — Élaboration et sélection des actions collectives.
- Analyse succincte de reteKuneAgi :
  - Scénario 30a — Prioriser un Problème ;
  - Scénario 30b — Porter un jugement sur une Proposition d’Action ;
  - Scénario 31 — Sélectionner une Proposition d’Action.
- Glossaire métier :
  - Jeton de Priorité ;
  - Jugement Majoritaire ;
  - Proposition d’Action ;
  - Équipe de mise en œuvre.
- Scénarios connexes :
  - Scénario 20 — Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version ;
  - Scénario 22 — Dupliquer une proposition ;
  - Scénario 30a — Prioriser un Problème ;
  - Scénario 30b — Porter un jugement sur une Proposition d’Action.
