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
resume: 'Scénario de clôture et de dépouillement du scrutin de Jugement Majoritaire : clôture signée par l''autorité du groupe, qui fige l''empreinte de la liste des bulletins reçus, sans quorum de participation ; en l’absence d’amendement, le texte d’origine est retenu en l’état et constitue la nouvelle version ; en présence d’amendements, calcul de la mention médiane de chaque version, l''amendement retenu étant celui dont la mention médiane est la meilleure, l''algorithme publié du Jugement Majoritaire départageant les ex-aequo, et le texte d''origine étant conservé par défaut en l''absence de jugement ; visualisation en couleurs faisant apparaître la médiane et la justification du choix ; calcul refaisable par chaque participant sur son téléphone ou son ordinateur, résultat co-signé par le nombre de co-signatures fixé par la charte (deux par défaut, Glossaire métier), conformité formelle validée par le Vérificateur puis fusion des amendements retenus appliquée dans le dépôt du groupe par l''autorité, la transition accepted de l''amendement gagnant devenant alors légale et les autres passant à rejected ; dans le cas avec amendements, la nouvelle version produite conserve la trace des votes qui y ont mené.'
schema_version: 1
uid: 01M9ZT5W8KXQ7VB3YD2H4RC6JN
date_creation: 2026-12-09
langue: fr
date_modification: 2026-12-24
metadata_verifiees: false
---

# **Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version**

## Résumé

Le scrutin, qui ne comporte pas de quorum de participation, se clôt \[au terme de la durée fixée au démarrage du groupe (scénario 14b) ou au terme de l'itération précédente (scénario 21) / *pas de solution identifiée pour fixer la fin du processus sans horloge*\] : la clôture, signée par l'autorité du groupe, fige l'empreinte de la liste des bulletins reçus. En l’absence d’amendement, le texte d’origine est retenu en l’état et constitue la nouvelle version. En présence d’amendements, le dépouillement est calculé : l'amendement retenu est celui dont la mention médiane est la meilleure, l'algorithme publié du Jugement Majoritaire départageant les ex-aequo, et en l'absence de jugement sur un amendement, le texte d'origine est conservé par défaut. Les jugements sur chaque amendement sont représentés par une visualisation en couleurs, sous forme d'une barre horizontale en ordre croissant d'approbation qui fait apparaître la médiane sous forme d'une droite verticale : la justification du choix est ainsi visible. De surcroît, chaque participant peut refaire le calcul sur son téléphone ou son ordinateur, et le résultat n'est définitif que co-signé par le nombre de co-signatures fixé par la charte (deux par défaut, Glossaire métier), puis validé dans sa conformité formelle par le Vérificateur : l'autorité du groupe applique alors la fusion des amendements retenus dans le dépôt, la transition `accepted` de l'amendement gagnant devenant légale et les autres passant à `rejected`. Dans le cas avec amendements, la nouvelle version produite conserve la trace des votes qui y ont mené.

## Acteurs en jeu

- **Les participants** du groupe de travail : ont voté au scrutin (scénario 19), refont le calcul et co-signent le résultat.
- **Autorité du groupe** : signe la clôture du scrutin, puis applique la fusion des amendements retenus dans le dépôt du groupe.
- **Application reteKuneAgi** : calcule le dépouillement et produit la visualisation.
- **Vérificateur** : rejoue le dépouillement, en valide la conformité formelle et refuse toute écriture qu'aucun scrutin dépouillé ne justifie (scénario 33).
- **Dépôt du groupe** : porte le scrutin, ses bulletins et les versions du contenu.

## Prérequis

- Le groupe travaille en mode avec amendements (scénarios 18 à 20), à l'issue d'une itération.
- Les amendements au texte d’origine, s’ils existent, ont été soumis (scénario 18) puis votés au jugement majoritaire (scénario 19) : chaque version en présence, du texte d'origine aux amendements concurrents d'un même passage, a reçu des mentions, parmi les sept que la charte définit (valeurs par défaut du Glossaire métier : Excellent, Très bien, Bien, Assez bien, Passable, Insuffisant, À rejeter), sur des bulletins signés.
- La charte fixe le nombre de co-signatures qui valident le résultat du dépouillement (deux par défaut, Glossaire métier).

## Étapes du scénario

1. Le scrutin se clôt \[au terme de la durée fixée au démarrage du groupe (scénario 14b) ou au terme de l'itération précédente (scénario 21) / *pas de solution identifiée pour fixer la fin du processus sans horloge*\] : la clôture est signée par l'autorité du groupe, ce qui fige l'empreinte de la liste des bulletins reçus ; un bulletin absent de cette liste est refusé, quelle que soit la date qu'il porte. Le scrutin ne comporte pas de quorum de participation : le dépouillement a lieu sur les bulletins de la liste figée, quel que soit leur nombre.
2. En l’absence d’amendement, le texte d’origine est retenu en l’état et constitue la nouvelle version.
3. Le dépouillement est calculé : l'amendement retenu est celui dont la mention médiane est la meilleure, avec application de l'algorithme (publié) du Jugement Majoritaire pour départager les ex-aequo.
4. En l'absence de jugement sur un amendement, le texte d'origine est conservé par défaut : l'absence de jugement ne vaut ni approbation ni rejet.
5. Les jugements sur chaque amendement sont représentés par une visualisation en couleurs (chaque mention ayant une couleur) sous forme d'une barre horizontale, en ordre croissant d'approbation et faisant apparaître la médiane sous forme d'une droite verticale (voir un exemple sur [cette page](https://mieuxvoter.fr/presse/mj-tracker-2027) de l'association « Mieux voter »). L'intersection de la droite verticale avec le graphique représentant les jugements reçus par chaque amendement fait apparaître la médiane, et rend ainsi visible la justification du choix.
6. De surcroît, chaque participant peut refaire le calcul sur son téléphone ou son ordinateur ; les applications de plusieurs participants le refont, et si elles trouvent le même résultat, leurs propriétaires co-signent le résultat.
7. Quand le nombre de co-signatures fixé par la charte (deux par défaut, Glossaire métier) est atteint, le Vérificateur valide la conformité formelle du dépouillement : la transition `accepted` de l'amendement gagnant devient légale, les autres amendements passant à `rejected`.
8. L'autorité du groupe applique alors la fusion des amendements retenus dans le dépôt du groupe, ce qui produit la nouvelle version ; celle-ci conserve la trace des votes qui y ont mené, chaque modification portant référence à l'amendement retenu et au scrutin dont il résulte.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant P as Participants
    participant U as Autorité du groupe
    participant A as Application reteKuneAgi
    participant G as Dépôt du groupe
    participant V as Vérificateur
    U->>G: Signe la clôture (durée fixée au démarrage du groupe ou à l'itération précédente), fige l'empreinte de la liste des bulletins
    alt Absence d'amendement
        G->>G: Retient le texte d'origine en l'état comme nouvelle version
        G-->>P: Nouvelle version du contenu, sans amendement
    else Présence d'amendements
        A->>A: Calcule les mentions médianes, texte d'origine conservé sans jugement
        A->>G: Écrit le résultat, barre de couleurs avec médiane en droite verticale
        P->>P: Refont le calcul sur leur téléphone ou ordinateur
        P->>G: Co-signent le résultat (nombre fixé par la charte, deux par défaut)
        V->>V: Rejoue le dépouillement, en valide la conformité formelle
        G->>G: Co-signatures et validation obtenues, amendement gagnant accepted, les autres rejected
        U->>G: Applique la fusion des amendements retenus, ce qui produit la nouvelle version
        G-->>P: Nouvelle version du contenu, avec la trace des votes
    end
```

Ce scénario est celui où s'achève la mise en concurrence ouverte au scénario 19 : le scrutin se clôt, la clôture signée par l'autorité du groupe fige l'empreinte de la liste des bulletins reçus, si bien qu'un bulletin déposé après la clôture ne compte pas, quelle que soit la date qu'il porte. En l’absence d’amendement, il n’y a pas de dépouillement : le texte d’origine est retenu en l’état et constitue la nouvelle version. En présence d’amendements, le dépouillement applique la règle du jugement majoritaire : chaque version reçoit la mention médiane des jugements portés sur elle, et celle dont la mention médiane est la meilleure est retenue, l'algorithme publié du Jugement Majoritaire départageant les ex-aequo ; en l'absence de jugement sur un amendement, le texte d'origine est conservé par défaut — qui veut changer le texte doit convaincre, le silence garde le texte. Ce qui a changé depuis KuneAgi, ce n'est pas le scrutin, mais sa vérification : personne n'a à être cru, puisque chacun peut recompter ; le résultat n'est adopté que lorsque le nombre de co-signatures fixé par la charte (deux par défaut, Glossaire métier) est atteint et que le Vérificateur en a validé la conformité formelle : l'autorité du groupe applique alors la fusion des amendements retenus dans le dépôt du groupe, la transition `accepted` de l'amendement gagnant devenant légale et les autres passant à `rejected`. La visualisation y contribue : la barre horizontale en couleurs, en ordre croissant d'approbation, fait apparaître la médiane sous forme d'une droite verticale, et l'intersection des deux rend visible la justification du choix, comme sur l'exemple publié par l'association « Mieux voter » ; le résultat n'est pas un chiffre opaque mais une image lisible de l'opinion du groupe. Le Vérificateur complète la chaîne : il rejoue le dépouillement, en valide la conformité formelle et refuse toute écriture qu'aucun scrutin dépouillé ne justifie (scénario 33). Dans le cas avec amendements, la nouvelle version produite, qui conserve la trace des votes qui y ont mené, chaque modification portant référence à l'amendement retenu et au scrutin dont il résulte, est celle sur laquelle portent les votes de fin d'itération du scénario 21.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].