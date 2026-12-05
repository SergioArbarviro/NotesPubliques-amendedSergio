---
titre: Ouvrir un groupe de travail
numero: 14b
---

# rKA Scénario 14b — Ouvrir un groupe de travail

## Résumé

Après validation d'un Problème ou d'une Proposition d'Action par la Modération distribuée (scénario 41), l'application ouvre le groupe de travail correspondant.

Elle crée un dépôt pour ce groupe et y enregistre la première version du document, découpée en sections. Le document comprend notamment une section consacrée à son titre et une autre consacrée à son résumé.

Alice, qui a publié le document, choisit les modalités de fonctionnement du groupe :
- le contrôle de la composition du groupe : a priori, a posteriori, ou les deux ;
- le mode d'écriture collaborative de la première itération ;
- la durée de cette première itération.

Le groupe est recensé dans le dépôt de la communauté. Il attend que d'autres membres le rejoignent et devient actif lorsque le quorum fixé par la Charte est atteint.

## Acteurs

- **Alice** : membre ayant publié le Problème ou la Proposition d'Action à l'origine du groupe de travail.
- **Application rKA** : crée le dépôt du groupe, y enregistre le document et recense le groupe dans le dépôt de la communauté.
- **Autres membres** : peuvent rejoindre le groupe de travail.

## Prérequis

- Alice est membre de la communauté.
- Alice a créé et publié un Problème ou une Proposition d'Action, selon le scénario 14a.
- Le contenu a été validé par la Modération distribuée, selon le scénario 41.
- La Charte définit les paramètres quantitatifs applicables aux groupes de travail, notamment :
  - le nombre maximal de participants (12 par défaut) ;
  - le quorum nécessaire pour activer un groupe (3 par défaut) ;
  - le nombre maximal de groupes auxquels un membre peut participer (5 par défaut) ;
  - la durée par défaut de la première itération (14 jours).

## Déroulement

1. **Déclenchement de l'ouverture du groupe**

   À la suite de la validation du document par la Modération distribuée (scénario 41), l'application ouvre le groupe de travail correspondant au Problème ou à la Proposition d'Action publié par Alice.

2. **Choix du contrôle de la composition du groupe**

   L'application demande à Alice de choisir le mode de contrôle de la composition du groupe :

   - **Contrôle a priori** : les demandes d'admission de nouveaux participants sont soumises au vote des participants déjà présents dans le groupe.
   - **Contrôle a posteriori** : les participants peuvent voter sur l'exclusion d'un participant déjà admis.
   - **Les deux contrôles** : les deux mécanismes précédents sont activés.

   Les modalités de ces contrôles sont décrites dans le scénario 44.

3. **Choix du mode d'écriture collaborative**

   L'application demande à Alice de choisir le mode d'écriture collaborative de la première itération :

   - **Mode wiki** : chaque modification enregistrée produit une nouvelle version du document, sans validation préalable par un vote.
   - **Mode avec amendements** : les participants travaillent chacun de leur côté sur des modifications, qui sont ensuite soumises à un vote pour déterminer celles qui seront intégrées au document.

   Le mode wiki est le mode par défaut.

4. **Choix de la durée de la première itération**

   L'application demande à Alice de choisir la durée de la première itération. La durée par défaut est de 14 jours.

5. **Création du dépôt du groupe de travail**

   L'application crée un dépôt propre au groupe de travail.

   Elle y enregistre :
   - une notice décrivant le groupe et ses modalités de fonctionnement, signée ;
   - la première version du document publié par Alice, découpée en fichiers correspondant à ses sections.

   Le document comprend notamment une section pour le titre et une section pour le résumé. Ces deux éléments font donc partie du document lui-même, au même titre que ses autres sections.

   La notice indique notamment les modalités de contrôle de la composition du groupe, le mode d'écriture collaborative et la durée de la première itération.

6. **Inscription d'Alice comme première participante**

   Alice est inscrite dans le groupe de travail comme première participante. Elle en est le premier membre actif.

7. **Publication du dépôt du groupe**

   L'application publie le dépôt du groupe de travail sur les forges utilisées par la communauté.

8. **Recensement du groupe dans le dépôt de la communauté**

   L'application inscrit le groupe de travail dans le dépôt de la communauté.

   Le groupe est alors créé, mais n'est pas encore actif : il attend que d'autres membres le rejoignent.

9. **Constitution et activation du groupe**

   D'autres membres peuvent demander à rejoindre le groupe, selon les modalités décrites dans le scénario 15.

   Le groupe ne peut accueillir plus de 12 participants par défaut. Lorsque cette limite est atteinte, les nouveaux candidats peuvent être inscrits sur une liste d'attente.

   Lorsque le nombre de participants atteint le quorum fixé par la Charte — 3 par défaut —, le groupe devient actif et sa première itération commence. Les participants peuvent alors commencer à travailler sur le document.

## Diagramme de séquence

```mermaid
sequenceDiagram
    actor Alice
    participant App as Application rKA
    participant DG as Dépôt du groupe
    participant DC as Dépôt de la communauté
    actor Membres as Autres membres

    Note over Alice,App: Le document a été validé par la Modération distribuée (scénario 41)

    App->>Alice: Demande de choix du contrôle de composition
    Alice->>App: Choix du contrôle a priori, a posteriori ou des deux

    App->>Alice: Demande de choix du mode d'écriture collaborative
    Alice->>App: Choix du mode wiki ou avec amendements

    App->>Alice: Demande de choix de la durée de la première itération
    Alice->>App: Durée choisie

    App->>DG: Création du dépôt et enregistrement de la notice signée
    App->>DG: Enregistrement de la première version du document et de ses sections
    App->>DG: Inscription d'Alice comme première participante

    App->>DC: Recensement du groupe de travail
    Note over App,DC: Le groupe est créé et attend d'atteindre le quorum

    Membres->>App: Demande d'inscription au groupe
    Note over App,Membres: Admission des participants selon le scénario 15

    alt Le quorum est atteint
        App->>DC: Passage du groupe à l'état actif
        Note over Alice,Membres: Début de la première itération
    else Le quorum n'est pas atteint
        Note over App,DC: Le groupe reste en attente de participants
    end
```

## Conclusion

Le scénario aboutit à la création d'un groupe de travail associé au Problème ou à la Proposition d'Action publié par Alice. Son dépôt contient la première version du document, structurée en sections, ainsi que la notice signée décrivant les modalités de fonctionnement du groupe.

Le groupe est recensé dans le dépôt de la communauté et devient actif lorsque le quorum de participants fixé par la Charte est atteint. L'ouverture du groupe et son activation constituent donc deux étapes distinctes.

## Références

- **Présentation générale de reteKuneAgi** : sections 4.2, 4.3, 4.4, 5.4, 5.6 et 5.7.
- **rKA Analyse** : scénarios 14a, 14b, 15, 41 et 44.
- **rKA Glossaire métier** : Charte, Dépôt, Notice, Groupe de travail, Participant, Itération, Mode wiki et Mode avec amendements.
- **KuneReti — Scénario 14 : Ouvrir un groupe de travail** : référence pour la structure générale du scénario, sans reprise de son mécanisme de constitution à partir d'une idée mûre.
