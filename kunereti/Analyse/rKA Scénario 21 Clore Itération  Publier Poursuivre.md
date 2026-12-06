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
titre: rKA Scénario 21 — Clore l'itération : publier ou continuer
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - decentralisation
  - kuneagi
resume: À la fin d'une itération, les participants votent sur la publication du document ou la poursuite du travail. En cas de poursuite, ils choisissent la durée et le mode de co-écriture de l'itération suivante.
schema_version: 1
langue: fr
---

# rKA Scénario 21 — Clore l'itération : publier ou continuer

## Résumé

À la fin d'une itération, les amendements ont été dépouillés et la nouvelle version du document a été produite, selon le scénario 20.

Les participants du groupe de travail doivent alors décider s'ils souhaitent :

- publier le document, c'est-à-dire soumettre le Problème à la priorisation de l'ensemble de la communauté, ou la Proposition d'Action au jugement de l'ensemble de la communauté ;
- poursuivre le travail au moyen d'une nouvelle itération.

Si les participants choisissent de poursuivre le travail, ils votent également sur la durée et le mode de co-écriture de l'itération suivante : mode wiki ou mode avec amendements.

Les trois scrutins obéissent à des modalités distinctes :
- le choix entre publier et continuer se fait à la majorité simple ; en cas d'égalité, la poursuite du travail est retenue par défaut ;
- le choix de la durée de l'itération suivante se fait au jugement majoritaire ;
- le choix du mode de co-écriture se fait à la majorité simple ; en cas d'égalité, le mode avec amendements est retenu par défaut.

Si les participants choisissent de publier le document, le groupe de travail est clos. Les participants s'attribuent mutuellement des notes de comportement coopératif, selon le scénario 45, puis le document est soumis au contrôle de conformité, selon le scénario 47. Le nombre de groupes auxquels chacun des participants est inscrit est diminué d'une unité.

## Acteurs en jeu

- **Participants du groupe de travail** : votent sur la publication ou la poursuite du travail et, le cas échéant, sur les caractéristiques de l'itération suivante.
- **Application rKA** : organise les scrutins, enregistre leurs résultats et applique la décision prise.
- **Dépôt du groupe de travail** : conserve les bulletins, les résultats des scrutins, la notice et les versions successives du document.
- **Dépôt de la communauté** : reçoit la mise à jour correspondant à la publication du document.

## Prérequis

- Le groupe de travail est actif et une itération vient de se terminer.
- Les amendements ont été dépouillés et la nouvelle version du document a été produite, selon le scénario 20.
- La version du document sur laquelle porte le vote de publication est identifiée par son empreinte.
- Les participants disposent des droits nécessaires pour prendre part aux scrutins du groupe.
- La Charte définit la durée applicable aux scrutins du groupe.

## Déroulement

1. **Ouverture des scrutins de fin d'itération**

   À la fin de l'itération, l'application organise trois scrutins :

   - un scrutin à la majorité simple pour décider de publier le document ou de poursuivre le travail ;
   - si la poursuite du travail est choisie, un scrutin au jugement majoritaire pour déterminer la durée de l'itération suivante ;
   - si la poursuite du travail est choisie, un scrutin à la majorité simple pour choisir le mode de co-écriture de l'itération suivante.

   Les deux derniers scrutins ne sont donc organisés que si le groupe choisit de poursuivre le travail.

2. **Identification de la version soumise au vote de publication**

   L'application rappelle aux participants l'empreinte de la version du document produite à l'issue du dépouillement des amendements (scénario 20).

   Le vote sur la publication porte exclusivement sur cette version précise.

   Dans le cas du mode wiki, toute modification enregistrée après cette version produit une nouvelle version, avec une empreinte différente. Une telle modification ne peut donc pas être intégrée au document publié sans avoir été soumise à un nouveau vote de publication.

3. **Vote sur la publication ou la poursuite du travail**

   Chaque participant exprime son choix entre :

   - **Publier** : le document est soumis à l'ensemble de la communauté ;
   - **Continuer** : le groupe engage une nouvelle itération de travail.

   Le scrutin se déroule à la majorité simple des voix exprimées.

   Si les deux choix obtiennent le même nombre de voix, la poursuite du travail est retenue par défaut.

   Chaque participant dépose un bulletin signé dans le dépôt du groupe.

4. **Vote sur la durée de l'itération suivante**

   Si la poursuite du travail est choisie, les participants votent sur la durée de la prochaine itération.

   Le choix se fait au jugement majoritaire parmi plusieurs durées possibles. Chaque participant attribue son appréciation aux différentes options proposées, selon les modalités générales du jugement majoritaire.

   La durée retenue est celle qui obtient le meilleur résultat au dépouillement.

   Chaque participant dépose son bulletin signé dans le dépôt du groupe.

5. **Vote sur le mode de co-écriture de l'itération suivante**

   Si la poursuite du travail est choisie, les participants votent également sur le mode de co-écriture de la prochaine itération :

   - **Mode wiki** : chaque modification enregistrée produit une nouvelle version du document, sans validation préalable ;
   - **Mode avec amendements** : les participants travaillent chacun de leur côté et leurs modifications sont ensuite mises en concurrence par le vote.

   Le scrutin se déroule à la majorité simple des voix exprimées.

   Si les deux modes obtiennent le même nombre de voix, le mode avec amendements est retenu par défaut.

   Chaque participant dépose son bulletin signé dans le dépôt du groupe.

6. **Clôture et dépouillement des scrutins**

   Les scrutins sont clos au terme de la durée fixée par la Charte.

   L'application fige la liste des bulletins reçus et procède au dépouillement des trois scrutins selon leurs modalités respectives :
   - majorité simple pour le choix entre publication et poursuite ;
   - jugement majoritaire pour le choix de la durée ;
   - majorité simple pour le choix du mode de co-écriture.

   Les résultats sont vérifiables et co-signés selon les règles applicables aux scrutins du groupe.

7. **Application du résultat : poursuite du travail**

   Si le choix de poursuivre le travail l'emporte :

   - l'application inscrit dans la notice du dépôt du groupe la durée retenue pour la prochaine itération ;
   - elle y inscrit également le mode de co-écriture retenu ;
   - la notice est signée ;
   - une nouvelle itération commence selon les paramètres retenus.

   Le groupe reste actif et ses participants poursuivent l'élaboration du document.

8. **Application du résultat : publication du document**

   Si le choix de publier l'emporte :

   - le document passe à l'étape de publication ;
   - le groupe de travail est clos ;
   - les participants s'attribuent mutuellement des notes de comportement coopératif, selon le scénario 45 ;
   - le document est soumis au contrôle de conformité, selon le scénario 47 ;
   - le nombre de groupes de travail auxquels chacun des participants est inscrit est diminué d'une unité.

   Le document publié est un Problème ou une Proposition d'Action :

   - **Problème** : il est soumis à la priorisation de l'ensemble de la communauté, au moyen des Jetons de Priorité ;
   - **Proposition d'Action** : elle est soumise au jugement de l'ensemble de la communauté.

   Le dépôt de la communauté est mis à jour pour recenser le document publié.

## Diagramme de séquence

```mermaid
sequenceDiagram
    actor Participants
    participant App as Application rKA
    participant DG as Dépôt du groupe
    participant DC as Dépôt de la communauté

    Note over Participants,DG: Les amendements ont été dépouillés et la nouvelle version produite (scénario 20)

    App->>Participants: Présentation des scrutins de fin d'itération
    App->>Participants: Rappel de l'empreinte de la version soumise au vote de publication

    Participants->>DG: Dépôt des bulletins signés
    Note over Participants,DG: Scrutin à la majorité simple : publier ou continuer

    App->>DG: Clôture et dépouillement du premier scrutin

    alt Le travail continue (ou égalité des voix)
        Participants->>DG: Bulletins signés sur la durée de la prochaine itération
        Note over Participants,DG: Scrutin au jugement majoritaire

        Participants->>DG: Bulletins signés sur le mode de co-écriture
        Note over Participants,DG: Scrutin à la majorité simple

        App->>DG: Clôture et dépouillement des deux scrutins
        App->>DG: Mise à jour de la notice : durée et mode retenus
        App->>DG: Signature de la notice
        App-->>Participants: Ouverture de la nouvelle itération
    else Le document est publié
        App->>DG: Clôture du groupe de travail
        App-->>Participants: Demande d'évaluation mutuelle du comportement coopératif
        Participants->>DG: Dépôt des appréciations signées
        Note over Participants,DG: Évaluations selon le scénario 45

        App->>DG: Décompte des groupes de travail de chaque participant

        App->>DG: Soumission du document au contrôle de conformité
        Note over App,DG: Contrôle selon le scénario 47

        App->>DC: Mise à jour de l'entrée du document publié
        alt Document de type Problème
            Note over DC: Soumission à la priorisation par Jetons de Priorité
        else Document de type Proposition d'Action
            Note over DC: Soumission au jugement de la communauté
        end
    end
```

## Conclusion

À la fin de chaque itération, les participants décident démocratiquement de publier le document ou de poursuivre son élaboration. Ce premier choix se fait à la majorité simple ; en cas d'égalité, la poursuite du travail est retenue par défaut.

Si le travail continue, les participants choisissent la durée de l'itération suivante au jugement majoritaire et son mode de co-écriture à la majorité simple. En cas d'égalité pour le choix du mode, le mode avec amendements est retenu par défaut.

La publication met fin au travail du groupe sur le document. Elle entraîne l'évaluation mutuelle du comportement coopératif des participants, la clôture du groupe et la soumission du document au contrôle de conformité. Une fois conforme et publié, le Problème ou la Proposition d'Action peut être soumis au processus de sélection de l'ensemble de la communauté.

## Points restant ouverts

- **Clôture des scrutins sans serveur de temps central** : les trois scrutins doivent être clos au terme de la durée fixée par la Charte. En l'absence de serveur de temps central, aucun mécanisme n'est actuellement spécifié pour déterminer de façon univoque et incontestable cet instant de clôture. Le fonctionnement dans cette hypothèse reste donc à définir.

## Références

- **Présentation générale de reteKuneAgi** : sections 5.4, 5.7, 5.8 et 5.11.
- **rKA Analyse** : scénarios 14b, 19, 20, 21, 30, 45 et 47.
- **rKA Glossaire métier** : Groupe de travail, Participant, Itération, Mode wiki, Mode avec amendements, Scrutin, Bulletin, Dépouillement, Co-signature, Jeton de Priorité.
- **KuneReti — Scénario 21 : Clore l'itération : publier ou continuer** : trame initiale du scénario.
