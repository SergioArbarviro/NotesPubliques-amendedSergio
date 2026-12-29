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
titre: 'rKA Scénario 19 : Voter les amendements au jugement majoritaire'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario de vote : à l''échéance de l''itération, les amendements qui portent sur les mêmes passages sont regroupés en un seul scrutin et votés les uns contre les autres et contre le texte d''origine ; Bob attribue à chaque version une mention parmi sept, de « Excellent » à « À rejeter », sur un bulletin signé \[et daté / *non daté*\] qu''il peut remplacer jusqu''à la clôture ; la liste des votants est figée au début de la période de vote ; le dépouillement est l''objet du scénario 20. La charte et la liste des votants sont figées par empreinte.'
schema_version: 1
uid: 01M9ZWMY7P9VDB4F6T3KQJ2GSC
date_creation: 2026-12-11
langue: fr
date_modification: 2026-12-29
metadata_verifiees: false
---

# **Voter les amendements au jugement majoritaire**

## Résumé

L'itération est échue \[au terme de la durée fixée au démarrage du groupe (scénario 14b) ou au terme de l'itération précédente (scénario 21) / *pas de solution identifiée pour fixer la fin du processus sans horloge*\]. Les amendements qui portent sur les mêmes passages sont regroupés en un seul scrutin et votés les uns contre les autres et contre le texte d'origine. Bob attribue à chaque version l'une des sept mentions, de « Excellent » à « À rejeter ». Son bulletin est un fichier signé \[et daté / *non daté*\].

À l'ouverture, chaque scrutin référence par empreinte la charte applicable et la liste figée des votants, selon [[rKA Dossiers de calcul et seuils entiers]]. Les bulletins et leurs remplacements forment une vue d'actes canonique. Ce scénario n'ajoute aucun quorum de participation.

## Acteurs en jeu

- **Bob** : participant du groupe de travail, votant.
- **Application reteKuneAgi** : ouvre les scrutins, prépare les bulletins et les signe.
- **Dépôt du groupe** : porte la définition de chaque scrutin et les bulletins signés.
- **Vérificateur** : contrôle les bulletins au moyen de scripts hors dépôts.

## Prérequis

- Le groupe travaille en mode avec amendements (scénarios 18 à 20) ; l'itération est échue au terme de la durée fixée au démarrage du groupe (scénario 14b) ou au terme de l'itération précédente (scénario 21).
- Des amendements ont été soumis (scénario 18) : chacun réunit des modifications par une même intention et porte sa justification.
- Bob est participant du groupe : la liste des votants est figée au début de la période de vote, et un participant arrivé depuis votera au scrutin suivant (scénario 15).

## Étapes du scénario

1. À l'échéance de la période de modification, les scrutins s'ouvrent : le calcul des recouvrements, fait sur le texte et non par un modèle de langage, regroupe en un seul scrutin les amendements qui portent sur les mêmes passages (KuneReti).
2. Pour chaque scrutin, les candidats sont les amendements concurrents d'un même passage et le texte d'origine ; la liste des votants est figée au début de la période de vote. Dans le cas où l’amendement X modifie les sections 1 et 2, l’amendement Y uniquement le même passage de 1 et l’amendement Z uniquement le même passage de 2, alors Y et Z sont séparément en concurrence contre X. L’amendement Y comprend : son texte modifié dans la section 1 et la section 2 d’origine. L’amendement Z comprend : la section 1 d’origine et son texte modifié dans 2.
3. À sa synchronisation, l'application de Bob détecte les scrutins ouverts et lui indique le nombre de scrutins qui l'attendent : aucun serveur ne lui a rien poussé (scénario 25).
4. Bob ouvre le scrutin : l'application affiche les versions concurrentes, avec l'intention et la justification de chaque amendement (scénario 18), de manière à permettre leur comparaison.
5. Il attribue à chaque version une mention parmi les sept que la charte définit (valeurs par défaut du Glossaire métier : Excellent, Très bien, Bien, Assez bien, Passable, Insuffisant, À rejeter), le texte d'origine compris.
6. Il valide : l'application crée son bulletin, un fichier par votant portant son identification, l'identifiant du scrutin et une mention pour chacun des candidats, le signe (la signature couvre l'identification du votant, l'identifiant du scrutin et les mentions) \[et le date / *sans le dater*\], puis le dépose dans le dépôt du groupe.
7. Le Vérificateur contrôle que Bob appartient au corps électoral, que le scrutin est ouvert au moment du dépôt et que le bulletin porte une mention valide pour chacun des candidats : il refuse tout bulletin mal formé, mal signé ou illégal.
8. Bob peut remplacer son bulletin jusqu'à la clôture : seul le dernier compte. Dans un groupe de douze participants au plus, le vote est nominatif sous pseudonyme.
9. Le scrutin se clôt au terme de la durée du vote choisie pour l'itération (scénarios 14b ou 21) ; le dépouillement et la production de la nouvelle version sont l'objet du scénario 20.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant B as Bob
    participant A as Application reteKuneAgi
    participant G as Dépôt du groupe
    participant V as Vérificateur
    G->>G: Échéance de la période de modification (durée fixée au démarrage du groupe ou à l'itération précédente)
    G->>G: Regroupe les amendements concurrents en un scrutin, fige les votants au début de la période de vote
    G-->>A: Scrutin ouvert
    A-->>B: À la synchronisation, affiche le scrutin qui l'attend
    B->>A: Attribue une mention à chaque version, texte d'origine compris
    A->>A: Signe le bulletin (et le date)
    A->>G: Dépose le bulletin
    V-->>G: Votant inscrit, scrutin ouvert, une mention valide par candidat
    B->>A: Remplace son bulletin jusqu'à la clôture, seul le dernier compte
```

Ce scénario est celui où la mise en concurrence se joue : on ne vote jamais « pour ou contre » un amendement qui a un rival, on juge toutes les versions, y compris celle qui ne change rien, si bien que le texte d'origine est évalué au même titre que les propositions de changement, et non pris pour un point de repère neutre. Le regroupement des scrutins par passages, calculé sur le texte, fait s'affronter dans un même scrutin des amendements d'intentions différentes qui visent les mêmes sections : c'est la mise en concurrence des textes, pas celle des personnes, et elle complète le regroupement par intention que l'assistant d'amendement propose à chacun dans son coin (scénario 18). Contrairement à KuneAgi, où le serveur taisait le nom des votants, le bulletin est un fichier signé : dans un groupe de douze participants au plus, le vote est nominatif sous pseudonyme, et chacun peut vérifier que seuls les votants inscrits ont voté. Le votant peut remplacer son bulletin jusqu'à la clôture : son jugement n'est figé qu'au dernier moment, et le dépouillement, la mention médiane et la production de la nouvelle version sont l'objet du scénario 20.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].