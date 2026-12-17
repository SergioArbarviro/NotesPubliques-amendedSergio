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
titre: 'rKA Scénario 20 : Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario de clôture et de dépouillement du scrutin de Jugement Majoritaire : clôture signée par l''autorité du groupe, qui fige l''empreinte de la liste des bulletins reçus ; calcul de la mention médiane de chaque version, l''amendement retenu étant celui dont la mention médiane est la meilleure, l''algorithme publié du Jugement Majoritaire départageant les ex-aequo, et le texte d''origine étant conservé par défaut en l''absence de jugement ; visualisation en couleurs faisant apparaître la médiane et la justification du choix ; calcul refaisable par chaque participant sur son téléphone ou son ordinateur, résultat co-signé par le nombre exigé de participants, la transition accepted de l''amendement gagnant devenant alors légale et les autres passant à rejected ; application des amendements retenus, qui produit la nouvelle version.'
schema_version: 1
uid: 01M9ZT5W8KXQ7VB3YD2H4RC6JN
date_creation: 2026-12-09
langue: fr
date_modification: 2026-12-11
metadata_verifiees: false
---

# **Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version**

## Résumé

Le scrutin se clôt \[au terme de la durée fixée au démarrage du groupe (scénario 14b) ou au terme de l'itération précédente (scénario 21) / *pas de solution identifiée pour fixer la fin du processus sans horloge*\] : la clôture, signée par l'autorité du groupe, fige l'empreinte de la liste des bulletins reçus. Le dépouillement est calculé : l'amendement retenu est celui dont la mention médiane est la meilleure, l'algorithme publié du Jugement Majoritaire départageant les ex-aequo, et en l'absence de jugement sur un amendement, le texte d'origine est conservé par défaut. Les jugements sur chaque amendement sont représentés par une visualisation en couleurs, sous forme d'une barre horizontale en ordre croissant d'approbation qui fait apparaître la médiane sous forme d'une droite verticale : la justification du choix est ainsi visible. De surcroît, chaque participant peut refaire le calcul sur son téléphone ou son ordinateur, et le résultat n'est définitif que co-signé par le nombre exigé de participants : la transition `accepted` de l'amendement gagnant devient alors légale, les autres passant à `rejected`. Les amendements retenus sont alors appliqués, ce qui produit la nouvelle version.

## Acteurs en jeu

- **Les participants** du groupe de travail : ont voté au scrutin (scénario 19), refont le calcul et co-signent le résultat.
- **Autorité du groupe** : signe la clôture du scrutin.
- **Application reteKuneAgi** : calcule le dépouillement, produit la visualisation et la nouvelle version.
- **Vérificateur** : rejoue le dépouillement et refuse toute écriture qu'aucun scrutin dépouillé ne justifie (scénario 33).
- **Dépôt du groupe** : porte le scrutin, ses bulletins et les versions du contenu.

## Prérequis

- Le groupe travaille en mode avec amendements (scénarios 18 à 20), à l'issue d'une itération.
- Les amendements ont été soumis (scénario 18) puis votés au jugement majoritaire (scénario 19) : chaque version en présence, du texte d'origine aux amendements concurrents d'un même passage, a reçu des mentions de « Excellent » à « À rejeter », sur des bulletins signés.

## Étapes du scénario

1. Le scrutin se clôt \[au terme de la durée fixée au démarrage du groupe (scénario 14b) ou au terme de l'itération précédente (scénario 21) / *pas de solution identifiée pour fixer la fin du processus sans horloge*\] : la clôture est signée par l'autorité du groupe, ce qui fige l'empreinte de la liste des bulletins reçus ; un bulletin absent de cette liste est refusé, quelle que soit la date qu'il porte.
2. Le dépouillement est calculé : l'amendement retenu est celui dont la mention médiane est la meilleure, avec application de l'algorithme (publié) du Jugement Majoritaire pour départager les ex-aequo.
3. En l'absence de jugement sur un amendement, le texte d'origine est conservé par défaut.
4. Les jugements sur chaque amendement sont représentés par une visualisation en couleurs (chaque mention ayant une couleur) sous forme d'une barre horizontale, en ordre croissant d'approbation et faisant apparaître la médiane sous forme d'une droite verticale (voir un exemple sur [cette page](https://mieuxvoter.fr/presse/mj-tracker-2027) de l'association « Mieux voter »). L'intersection de la droite verticale avec le graphique représentant les jugements reçus par chaque amendement fait apparaître la médiane, et rend ainsi visible la justification du choix.
5. De surcroît, chaque participant peut refaire le calcul sur son téléphone ou son ordinateur ; les applications de plusieurs participants le refont, et si elles trouvent le même résultat, leurs propriétaires co-signent le résultat.
6. Quand le nombre de co-signatures exigé est atteint, la transition `accepted` de l'amendement gagnant est légale ; les autres amendements passent à `rejected`.
7. Les amendements retenus sont alors appliqués, ce qui produit la nouvelle version.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant P as Participants
    participant U as Autorité du groupe
    participant A as Application reteKuneAgi
    participant G as Dépôt du groupe
    participant V as Vérificateur
    U->>G: Signe la clôture (durée fixée au démarrage du groupe ou à l'itération précédente), fige l'empreinte de la liste des bulletins
    A->>A: Calcule les mentions médianes, texte d'origine conservé sans jugement
    A->>G: Écrit le résultat, barre de couleurs avec médiane en droite verticale
    P->>P: Refont le calcul sur leur téléphone ou ordinateur
    P->>G: Co-signent le résultat
    G->>G: Nombre de co-signatures atteint, amendement gagnant accepted, les autres rejected
    V->>V: Rejoue le dépouillement
    A->>G: Applique les amendements retenus
    G-->>P: Nouvelle version du contenu
```

Ce scénario est celui où s'achève la mise en concurrence ouverte au scénario 19 : le scrutin se clôt, la clôture signée par l'autorité du groupe fige l'empreinte de la liste des bulletins reçus, si bien qu'un bulletin déposé après la clôture ne compte pas, quelle que soit la date qu'il porte. Le dépouillement applique la règle du jugement majoritaire : chaque version reçoit la mention médiane des jugements portés sur elle, et celle dont la mention médiane est la meilleure est retenue, l'algorithme publié du Jugement Majoritaire départageant les ex-aequo ; en l'absence de jugement sur un amendement, le texte d'origine est conservé par défaut — qui veut changer le texte doit convaincre, le silence garde le texte. Ce qui a changé depuis KuneAgi, ce n'est pas le scrutin, mais sa vérification : personne n'a à être cru, puisque chacun peut recompter ; le résultat n'est adopté que lorsque le nombre exigé de co-signatures est atteint, la transition `accepted` de l'amendement gagnant devenant alors légale et les autres passant à `rejected`. La visualisation y contribue : la barre horizontale en couleurs, en ordre croissant d'approbation, fait apparaître la médiane sous forme d'une droite verticale, et l'intersection des deux rend visible la justification du choix, comme sur l'exemple publié par l'association « Mieux voter » ; le résultat n'est pas un chiffre opaque mais une image lisible de l'opinion du groupe. Le Vérificateur complète la chaîne : il rejoue le dépouillement et refuse toute écriture qu'aucun scrutin dépouillé ne justifie (scénario 33). La nouvelle version produite est celle sur laquelle portent les votes de fin d'itération du scénario 21.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].
