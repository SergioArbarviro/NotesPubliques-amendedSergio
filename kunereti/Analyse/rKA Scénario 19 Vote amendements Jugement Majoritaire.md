---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 19 — Voter les amendements au jugement majoritaire'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - cryptographie
  - reteKuneAgi
resume: 'Au terme de la période de modification d’une itération en mode avec amendements, les amendements portant sur les mêmes passages sont regroupés dans des scrutins. Chaque participant attribue une mention à chaque amendement concurrent et au texte d’origine. Les bulletins sont signés et déposés dans le dépôt du groupe.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Voter les amendements au jugement majoritaire

## Résumé

Au terme de la période de modification d’une itération de travail en mode avec amendements, les amendements portant sur les mêmes passages du document sont regroupés pour être soumis à un même scrutin. Chaque participant attribue une mention à chacune des versions concurrentes, y compris au texte d’origine, selon la méthode du Jugement Majoritaire.

Chaque participant dépose un bulletin sous la forme d’un fichier signé dans le dépôt du groupe de travail. Le dépouillement des scrutins et la production de la nouvelle version du document font l’objet du scénario 20.

## Acteurs en jeu

- **Bob** : participant du groupe de travail, électeur.
- **Application rKA** : présente les scrutins, recueille les votes et prépare les bulletins.
- **Dépôt du groupe de travail** : conserve les définitions des scrutins et les bulletins signés.
- **Vérificateur logiciel** : contrôle la validité formelle des bulletins et des transitions du processus.

## Prérequis

- Le groupe de travail fonctionne en mode avec amendements.
- La période de modification de l’itération en cours est arrivée à son terme :
  - pour la première itération, au terme de la durée de modification définie lors de l’ouverture du groupe (scénario 14b) ;
  - pour les itérations suivantes, au terme de la durée de modification définie lors de l’itération précédente (scénario 21).
- Des amendements ont été soumis au cours de l’itération, conformément au scénario 18.
- Bob est inscrit comme participant du groupe au moment de l’ouverture des scrutins.

## Étapes du scénario

1. **Ouverture des scrutins**

   Au terme de la période de modification de l’itération, l’application déclenche la transition vers la phase de vote.

   Les amendements qui portent sur les mêmes passages du document sont regroupés afin d’être soumis à un même scrutin. Chaque groupe d’amendements ainsi constitué fait l’objet d’un scrutin distinct.

2. **Définition des scrutins**

   Pour chaque scrutin, les candidats soumis au Jugement Majoritaire sont :
   - chacun des amendements concurrents du groupe considéré ;
   - le texte d’origine, c’est-à-dire la version de référence sur laquelle les amendements ont été préparés.

   Le corps électoral est constitué des membres inscrits comme participants du groupe au moment de l’ouverture du scrutin. Il est figé pour toute la durée du vote : un membre qui rejoint le groupe pendant cette période ne participe pas aux scrutins déjà ouverts.

   La durée du vote est celle qui a été fixée pour l’itération, conformément aux scénarios 14b et 21.

3. **Notification des participants**

   À la prochaine synchronisation, l’application de Bob détecte les scrutins ouverts et lui indique le nombre de scrutins auxquels il est invité à participer.

   Par exemple : « 2 scrutins à voter ».

4. **Présentation des versions concurrentes**

   Bob ouvre un scrutin. L’application lui présente les différentes versions soumises au vote :
   - le texte d’origine ;
   - chacun des amendements concurrents, avec l’intention et la justification indiquées par leur auteur.

   Les versions sont présentées de manière à permettre à Bob de les comparer et de comprendre les modifications proposées.

5. **Attribution des mentions**

   Pour chaque version, Bob attribue une mention parmi les sept mentions du Jugement Majoritaire, classées de la meilleure à la moins bonne :

   1. Excellent ;
   2. Très bien ;
   3. Bien ;
   4. Assez bien ;
   5. Passable ;
   6. Insuffisant ;
   7. À rejeter.

   Il attribue donc une mention à chaque amendement concurrent, ainsi qu'au texte d’origine. Il ne vote pas simplement pour ou contre un amendement : il apprécie séparément chacune des versions proposées.

6. **Signature et dépôt du bulletin**

   Lorsque Bob valide ses choix, l’application constitue son bulletin sous la forme d’un fichier contenant :
   - l’identifiant du scrutin ;
   - une mention pour chacun des candidats ;
   - l'identification du votant.

   Le bulletin est signé avec la clé privée de signature de Bob, puis déposé dans le dépôt du groupe de travail.

   Un bulletin correspond à un votant pour un scrutin donné.

7. **Contrôle du bulletin**

   Le vérificateur logiciel contrôle notamment :
   - que le bulletin est correctement structuré et signé ;
   - que son signataire appartient au corps électoral figé pour ce scrutin ;
   - que le scrutin est bien ouvert au moment du dépôt ;
   - que le bulletin contient une mention valide pour chacun des candidats.

   Si ces conditions ne sont pas réunies, le bulletin est rejeté.

8. **Modification éventuelle du bulletin**

   Bob peut modifier son bulletin tant que le scrutin est ouvert. Il dépose alors un nouveau bulletin signé.

   Seul le dernier bulletin valide déposé par Bob avant la clôture du scrutin est pris en compte pour le dépouillement.

9. **Clôture des scrutins**

   Les scrutins sont clos au terme de la durée du vote définie pour l’itération.

   La clôture, le gel de la liste des bulletins et le dépouillement relèvent du scénario 20.

## Diagramme de séquence Mermaid

```mermaid id="rbtx6s"
sequenceDiagram
    participant D as Dépôt du groupe
    participant A as Application rKA
    participant B as Bob
    participant V as Vérificateur

    Note over D: Fin de la période de modification
    D->>D: Regroupe les amendements portant sur les mêmes passages
    D->>D: Ouvre un scrutin par groupe d'amendements
    D->>D: Fige le corps électoral et fixe la clôture
    D-->>A: Scrutins ouverts
    A->>B: Notifie les scrutins à voter
    B->>A: Ouvre un scrutin
    A->>B: Présente les amendements et le texte d'origine
    B->>A: Attribue une mention à chaque version
    A->>A: Constitue et signe le bulletin
    A->>D: Dépose le bulletin signé
    D->>V: Soumet le bulletin au contrôle
    V->>V: Vérifie signature, électorat et validité
    V-->>D: Accepte ou rejette le bulletin
    B->>A: Modifie éventuellement son bulletin
    A->>D: Dépose le nouveau bulletin signé
    Note over D: Clôture au terme de la durée de vote prévue
    Note over D,V: Dépouillement et production de la nouvelle version (scénario 20)
```

Ce scénario organise la comparaison démocratique des amendements : chaque participant juge toutes les versions concurrentes, y compris le texte qui ne comporte aucune des modifications proposées. Il ne désigne pas encore la version retenue ; cette opération relève du scénario 20.

## Points restant à préciser

- **Clôture sans horloge centrale :** en l’absence d’horloge centrale, aucune solution n’est actuellement identifiée pour fixer de manière univoque et incontestable l’instant de clôture des scrutins.
- **Datation des bulletins :** l’analyse laisse ouverte la question de savoir si les bulletins signés sont également datés. Avec une horloge centrale, une datation peut être envisagée ; sans elle, cette possibilité reste à préciser.

## Références

- Présentation générale de reteKuneAgi, notamment § 5.7 « Le travail itératif et les modes de co-écriture ».
- rKA Analyse, scénarios 14b, 15, 18, 19, 20 et 21.
- rKA Glossaire métier : *Mode avec amendements*, *Amendement*, *Scrutin*, *Bulletin*, *Jugement majoritaire*, *Mention*, *Dépouillement*.
- KuneReti, scénario 19 — « Voter les amendements au jugement majoritaire ».