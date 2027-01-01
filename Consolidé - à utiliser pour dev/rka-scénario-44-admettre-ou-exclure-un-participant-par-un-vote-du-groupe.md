---
statut: brouillon
para: projet
domaines:
- recherche
auteurs:
- Michaël Launay
- Sergio Arbarviro
confidentialite: publique
publication:
- notes-publiques
rag: true
titre: 'rKA Scénario 44 : Admettre ou exclure un participant par un vote du groupe'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario du contrôle de la composition d''un groupe : vote des participants sur l''entrée d''un candidat qui demande à y entrer ou qui est premier sur la liste d''attente, à la majorité qualifiée des voix exprimées, en regardant en particulier sa Note de Comportement Coopératif ; admis, il devient immédiatement participant et autorité du dépôt du groupe ; refusé, il n''est pas admis et, s''il était sur la liste d''attente, il en est retiré, sa place de premier revenant à un autre membre ; vote d''exclusion d''un participant qui sabote le travail, auquel il ne prend pas part, au même seuil ; l''exclu perd son statut d''autorité du dépôt du groupe ; notes de comportement coopératif mutuelles à l''exclusion ; une décision prise vaut pour une durée fixée, on ne revote pas la même chose le lendemain. La majorité qualifiée est la fraction 2/3 des voix exprimées, avec corps électoral et dossier hachés. Les suffrages acceptés ont des reçus signés et un journal, avec contrôle de complétude et correction des omissions prouvées, y compris pour les admissions, exclusions, autorités et listes d''attente déjà effectives.'
schema_version: 1
uid: 01M9ZX8Z1M2T9YE6B3C5V7D9FR
date_creation: 2026-12-09
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Admettre ou exclure un participant par un vote du groupe**

## Résumé

Le groupe « Des vélos partagés » a choisi de contrôler sa composition a priori et a posteriori. Quand une place est disponible dans le groupe (le nombre maximal de participants fixé par la charte n'est pas atteint) et que Chloé demande à y entrer, ou quand Chloé est la première sur la liste d'attente (elle est celle dont l'inscription sur la liste d'attente est la plus ancienne), les participants votent sur son entrée, en regardant en particulier sa Note de Comportement Coopératif (scénario 45), que l'application les invite explicitement à consulter ; à la clôture, elle est admise si elle a reçu une majorité qualifiée des voix exprimées, devenant immédiatement participante et autorité du dépôt du groupe, sinon elle n'est pas admise et, si elle était sur la liste d'attente, elle en est retirée, sa place de première revenant à un autre membre s'il existe. Plus tard, Alice, qui sabote le travail, fait l'objet d'un vote d'exclusion, auquel elle ne prend pas part : elle est exclue du groupe si une majorité qualifiée des voix exprimées a voté en ce sens, perdant son statut d'autorité du dépôt du groupe ; Alice et les participants restant dans le groupe s'attribuent alors mutuellement des notes de comportement coopératif (scénario 45). Une décision prise vaut pour une durée fixée : on ne revote pas la même chose le lendemain.

La majorité qualifiée est la fraction inclusive `2/3` par défaut. Son assiette `M` est le nombre de **voix exprimées** valides, Oui ou Non, et non le nombre de participants ou de membres de la communauté. La mesure `X` est le nombre de voix Oui. Le calcul entier est défini dans [[rKA Dossiers de calcul et seuils entiers]].

Le corps électoral est la liste des participants figée à l'ouverture du scrutin. Pour une admission, la candidate n'en fait pas encore partie. Pour une exclusion, la personne visée est retirée de ce corps électoral et ne vote pas. Le dossier référence par empreinte la charte, cette liste et la vue des suffrages.

Chaque suffrage ou remplacement accepté est journalisé puis donne lieu à un reçu signé `rKA-recu-acte-v1`, selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. Avant le dépouillement, le Vérificateur rapproche reçus, journal `rKA-journal-scrutin-v1` et liste close des voix exprimées. Une omission prouvée après une admission ou une exclusion est corrigée par un nouveau dossier qui supplée l'ancien ; les inscriptions, retraits de liste d'attente, statuts d'autorité, notes et notifications sont réexaminés avec des `effet_id` stables, idempotents ou compensés une seule fois. Un suffrage réellement tardif et une allégation sans preuve ne modifient pas automatiquement la décision close.

## Acteurs en jeu

- **Les participants du groupe** : votent sur les entrées et les exclusions.
- **Chloé** : candidate à l'entrée, sur sa demande ou comme première sur la liste d'attente (scénario 15).
- **Alice, participante visée** par l'exclusion : elle ne prend pas part au vote.
- **Bob** : participant qui demande l'exclusion d'Alice, en exposant ses raisons.
- **Application reteKuneAgi** : conduit les votes, les clôt et en produit les résultats.
- **Dépôt du groupe** : porte la liste des participants et ses modifications, les demandes, les scrutins, leurs résultats et les décisions.

## Prérequis

- Le groupe a choisi à son ouverture le contrôle de sa composition : aucun, a priori (toute candidature est soumise au vote), a posteriori (un participant indésirable peut être exclu après coup), ou les deux (scénario 14b). Le vote d'entrée n'a lieu que si le contrôle a priori est choisi ; le vote d'exclusion n'a lieu que si le contrôle a posteriori est choisi.
- La charte de la communauté fixe la durée des votes, la durée de validité des décisions et la majorité qualifiée (aux deux tiers par défaut).
- Chloé est membre de la Coopérative des Tilleuls (scénarios 2, puis 3a ou 3b) et participe à moins de cinq groupes.

## Étapes du scénario

1. Le vote d'entrée a lieu quand une place est disponible dans le groupe (le nombre maximal de participants fixé par la charte n'est pas atteint ; à défaut, la candidature relève de la liste d'attente, scénario 15), et quand Chloé demande à y entrer, ou quand Chloé est la première sur la liste d'attente (elle est celle dont l'inscription sur la liste d'attente est la plus ancienne) : les participants votent sur son entrée entre Oui et Non, l'abstention étant implicite, par l'absence de suffrage exprimé dans les temps. L'application les invite explicitement à consulter la Note de Comportement Coopératif de Chloé (scénario 45), le facteur principal de la décision. Chaque suffrage accepté est journalisé et donne lieu à un reçu signé `rKA-recu-acte-v1` portant le scrutin, l'`acte_id`, la `revision_acte`, l'empreinte du suffrage et la référence de l'événement ; un remplacement incrémente la révision sans effacer l'historique.
2. \[Au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], le vote est clos et dépouillé après contrôle de complétude des suffrages acceptés, des reçus signés, du journal et de la liste close : Chloé est admise si elle a reçu une majorité qualifiée des voix exprimées ; l'application l'inscrit alors parmi les participants du groupe, et elle devient immédiatement participante du groupe et autorité du dépôt du groupe.
3. Refusée, Chloé n'est pas admise dans le groupe et elle est retirée de la liste d'attente si elle y était, laissant sa place de première sur la liste d'attente à un autre membre (s'il existe), sinon la liste d'attente est vide ; elle ne peut pas redemander son entrée dans ce groupe avant la fin de la durée de validité de la décision ; elle peut en revanche partir d'une copie du dépôt du groupe et ouvrir un groupe concurrent (scénario 22).
4. Plus tard, Alice sabote le travail : Bob demande son exclusion, en exposant ses raisons dans un message ; Alice en est informée, elle ne prend pas part au vote mais peut répondre.
5. \[Au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], le vote est clos et dépouillé après contrôle de complétude des suffrages acceptés, des reçus signés, du journal et de la liste close : Alice est exclue du groupe si une majorité qualifiée des voix exprimées a voté en ce sens.
6. Exclue, elle perd son statut d'autorité du dépôt du groupe. Elle note ensuite le Comportement Coopératif des participants restant dans le groupe, et chacun des participants restant dans le groupe note le Comportement Coopératif d'Alice (scénario 45) ; son travail passé reste attribué à son pseudonyme, et la première personne de la liste d'attente, si elle existe, prend sa place, après vote des participants si le contrôle est a priori (scénario 15).
7. Une décision prise est enregistrée dans le dépôt du groupe et vaut pour une durée fixée : on ne revote pas la même chose le lendemain — une demande d'admission refusée ne se représente pas avant la fin de cette durée, pas plus qu'une nouvelle demande d'exclusion contre un participant maintenu.

8. Après une décision, une réclamation `rKA-reclamation-omission-v1` est jointe au reçu ou à la preuve signée du journal. Si un suffrage valide reçu dans les temps a été omis, le Vérificateur recalcule la majorité qualifiée et produit un dossier `rKA-correction-scrutin-v1` qui supplée l'ancien. Les admissions, exclusions, listes d'attente, statuts d'autorité, notes de comportement et notifications sont réexaminés avec des `effet_id` stables, idempotents ou compensés une seule fois ; la durée de validité et les votes dépendants suivent les règles figées. Sans preuve, ou pour un suffrage réellement tardif, la décision demeure inchangée automatiquement.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Ch as Chloé
    participant A as Application reteKuneAgi
    participant P as Participants du groupe
    participant Al as Alice
    Ch->>A: Demande à entrer ou première sur la liste d'attente, une place est disponible
    A->>P: Scrutin sur son entrée, invitation à consulter sa Note de Comportement Coopératif (scénario 45)
    P->>A: Votent Oui ou Non
    A-->>P: Reçus signés des suffrages acceptés et journal en ajout seul
    A->>A: Rapproche suffrages, reçus, journal et liste close
    alt Majorité qualifiée des voix exprimées
        A-->>Ch: Admise, participante et autorité du dépôt du groupe
    else Sinon
        A-->>Ch: Refusée, retirée de la liste d'attente si elle y était, pas de nouvelle demande avant la durée de validité, partir d'une copie possible (scénario 22)
    end
    P->>A: Bob demande l'exclusion d'Alice, qui sabote le travail
    A->>Al: Informée, ne vote pas, peut répondre
    P->>A: Votent Oui ou Non
    A-->>P: Reçus signés des suffrages acceptés et journal en ajout seul
    A->>A: Rapproche suffrages, reçus, journal et liste close
    alt Majorité qualifiée des voix exprimées
        A->>A: Alice exclue, perd son statut d'autorité du dépôt du groupe, notes mutuelles (scénario 45), liste d'attente (scénario 15)
    else Sinon
        A-->>Al: Maintenue, pas de nouvelle demande d'exclusion pendant la durée de validité
    end
    opt Omission prouvée après décision
        P->>A: Réclamation avec reçu ou preuve signée du journal
        A->>A: Recalcule la majorité qualifiée sur le dossier corrigé
        A->>A: Supplée l'ancien dossier et compense admissions, exclusions et autorités sans doublon
    end
```

Ce scénario est le double contrôle de composition du groupe, à l'entrée et à la sortie : le même scrutin, au même seuil — la majorité qualifiée des voix exprimées — rend le groupe maître de sa composition, l'a priori filtrant les entrées, l'a posteriori permettant de retirer celui qui sabote le travail, sans que le visé ne vote mais avec le droit de répondre. Le principal critère du vote d'entrée est la Note de Comportement Coopératif (scénario 45) : la réputation coopérative, nourrie à chaque départ, décide des entrées — les bilans échangés aux exclusions comme aux départs ordinaires (scénario 15) alimentent les admissions à venir. La durée de validité des décisions empêche le harcèlement par votes répétés, dans les deux sens : le candidat refusé ne revient pas chaque jour et, s'il était sur la liste d'attente, il en est retiré sans en bloquer la file, le demandeur d'exclusion acharné ne peut pas représenter sa demande contre un participant maintenu. Et l'exclu, qui perd son statut d'autorité du dépôt du groupe, garde toujours une issue que le serveur central ne lui offrait pas : son travail reste attribué à son pseudonyme, et il peut partir d'une copie du dépôt du groupe et ouvrir un groupe concurrent (scénario 22) — l'exclusion n'est pas un bannissement.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].