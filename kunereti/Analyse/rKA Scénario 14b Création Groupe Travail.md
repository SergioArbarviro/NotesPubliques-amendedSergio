---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 14b — Ouvrir un groupe de travail'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - cryptographie
  - reteKuneAgi
resume: 'Après validation de son contenu par la modération distribuée, Alice ouvre un groupe de travail. Elle en choisit les modalités de contrôle de composition et d’écriture collaborative, ainsi que, conjointement, les durées de la période de modification et du vote de la première itération, parmi les options définies dans la Charte. Le groupe est recensé dans le dépôt de communauté et devient actif lorsque son quorum est atteint.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Ouvrir un groupe de travail

## Résumé

Une fois le contenu d’Alice validé par la modération distribuée, l’application ouvre un groupe de travail : un dépôt est créé et la première version du contenu (Problème ou Proposition d’Action) d’Alice y est enregistrée.

Alice choisit les caractéristiques du groupe de travail : son mode de contrôle de sa composition (aucun, a priori, a posteriori, ou les deux), le mode d’écriture collaborative de la première itération (mode wiki par défaut), ainsi que, conjointement, les durées de la période de modification et du vote de cette première itération, parmi les options définies dans la Charte. Les valeurs par défaut de ces deux durées sont précisées dans le Glossaire métier.

Le groupe est recensé dans le dépôt de communauté et attend ses participants. Lorsque le groupe atteint le quorum fixé par le dépôt de la communauté, il devient actif et peut amender le contenu initial proposé par Alice.

## Acteurs

- Alice, membre et première participante du groupe.
- Application reteKuneAgi.
- Dépôt du groupe de travail.
- Dépôt de communauté.
- Vérificateur logiciel.

## Prérequis

- Alice est membre de la communauté.
- Alice a créé un Problème ou une Proposition d’Action selon le scénario 14a.
- Le contenu a été validé par la modération distribuée selon le scénario 41.
- Le dépôt de communauté contient la Charte et les paramètres quantitatifs nécessaires à la création et au fonctionnement des groupes de travail.

## Déroulement

1. **Déclenchement de l’ouverture du groupe**

   À la suite de la validation du contenu d’Alice par la modération distribuée, l’application ouvre le processus de création du groupe de travail associé à ce contenu.

2. **Choix du contrôle de composition**

   Alice choisit le mode de contrôle de la composition du groupe parmi les quatre possibilités suivantes :
   - aucun ;
   - a priori ;
   - a posteriori ;
   - les deux (a priori et a posteriori).

3. **Choix du mode d’écriture collaborative**

   Alice choisit le mode d’écriture collaborative utilisé pendant la première itération :
   - mode wiki ;
   - mode avec amendements.

   Le mode wiki est proposé par défaut.

4. **Choix conjoint des durées de la première itération**

   Alice choisit conjointement la durée de la période de modification et la durée du vote, parmi les combinaisons proposées par la Charte.

   Les valeurs par défaut de ces deux durées sont précisées dans le Glossaire métier.

5. **Création du dépôt du groupe**

   L’application crée un dépôt propre au groupe de travail. Elle y enregistre la première version du contenu d’Alice, organisée en sections, ainsi que la notice du dépôt décrivant les caractéristiques du groupe et les modalités de sa première itération.

6. **Inscription d’Alice comme première participante**

   Alice est inscrite comme première participante du groupe de travail.

7. **Publication du dépôt du groupe**

   L’application publie le dépôt du groupe de travail sur les forges de la communauté, conformément aux modalités générales de création d’un dépôt.

8. **Recensement du groupe dans le dépôt de communauté**

   L’application inscrit le groupe de travail dans le dépôt de communauté. Le groupe est alors recensé, mais n’est pas encore actif : il attend que d’autres membres le rejoignent.

9. **Activation du groupe au quorum**

   Les autres membres peuvent rejoindre le groupe selon le scénario 15. Lorsque le nombre de participants atteint le quorum défini dans les paramètres quantitatifs de la Charte, le groupe devient actif et peut commencer à amender le contenu initial proposé par Alice.

## Diagramme de séquence

```mermaid id="93i7kr"
sequenceDiagram
    participant Alice
    participant App as Application rKA
    participant DG as Dépôt du groupe
    participant DC as Dépôt de communauté

    Note over Alice,App: Contenu validé par la modération distribuée (scénario 41)
    App->>Alice: Propose l'ouverture du groupe de travail
    Alice->>App: Choisit le contrôle de composition
    Alice->>App: Choisit le mode d'écriture collaborative
    Alice->>App: Choisit conjointement les durées de modification et de vote
    App->>DG: Crée le dépôt et enregistre le contenu initial
    App->>DG: Crée la notice avec les caractéristiques du groupe
    App->>DG: Inscrit Alice comme première participante
    App->>DC: Recense le groupe de travail
    Note over DG,DC: Le groupe attend d'autres participants
    DC-->>App: Le quorum est atteint
    App->>DG: Active le groupe de travail
    Note over Alice,DG: Le groupe peut commencer à amender le contenu
```

## Conclusion

Le groupe de travail est créé après validation du contenu initial par la modération distribuée. Alice en choisit les modalités de contrôle de composition (aucun, a priori, a posteriori, ou les deux), le mode d’écriture collaborative et, conjointement, les durées de la période de modification et du vote de la première itération, parmi les options définies dans la Charte. Les valeurs par défaut de ces durées sont précisées dans le Glossaire métier.

Le groupe est ensuite recensé dans le dépôt de communauté. Il devient actif lorsque le quorum fixé par la Charte est atteint.

## Références

- Présentation générale de reteKuneAgi.
- Analyse succincte de reteKuneAgi : scénarios 14a, 14b, 15, 19, 20 et 21.
- Glossaire métier de reteKuneAgi : Groupe de travail, Participant, Itération, Mode wiki, Mode avec amendements.
- KuneReti, scénario 14 — Ouvrir un groupe de travail.
