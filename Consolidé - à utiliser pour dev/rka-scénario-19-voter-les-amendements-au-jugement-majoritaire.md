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
resume: 'Scénario de vote d''un participant : Bob consulte les versions en concurrence dans un scrutin, y compris le texte d''origine, attribue une mention aux versions qu''il juge parmi sept, de « Excellent » à « À rejeter », sur un bulletin signé \[et daté / *non daté*\] qu''il peut remplacer jusqu''à la clôture ; il peut laisser certaines versions sans jugement, sans que cette absence vaille mention « À rejeter » ; la réunion des bulletins, la clôture et le dépouillement sont l''objet du scénario 20.'
schema_version: 1
uid: 01M9ZWMY7P9VDB4F6T3KQJ2GSC
date_creation: 2026-12-11
langue: fr
date_modification: 2026-12-31
metadata_verifiees: false
---

# **Voter les amendements au jugement majoritaire**

## Résumé

À sa synchronisation, l'application de Bob détecte les scrutins ouverts et lui indique ceux qui l'attendent, sans notification poussée. Bob ouvre le scrutin et compare les versions concurrentes, avec l'intention et la justification de chaque amendement. Il attribue à chaque version qu'il juge l'une des sept mentions, de « Excellent » à « À rejeter ». Il peut ne pas porter de jugement sur certaines versions. Son bulletin est un fichier signé \[et daté / *non daté*\].

Bob dépose son bulletin dans le dépôt du groupe ; le Vérificateur contrôle son inscription, l'ouverture du scrutin et la validité des mentions portées, sans refuser un bulletin partiel. Bob peut remplacer son bulletin jusqu'à la clôture, seul le dernier compte. La réunion des bulletins, la clôture et le dépouillement sont l'objet du scénario 20.

## Acteurs en jeu

- **Bob** : participant du groupe de travail, votant.
- **Application reteKuneAgi** : présente les versions concurrentes, prépare et signe le bulletin de Bob, puis le dépose dans le dépôt du groupe.
- **Dépôt du groupe** : porte les scrutins ouverts et les bulletins signés.
- **Vérificateur** : contrôle le bulletin de Bob au moyen de scripts hors dépôts.

## Prérequis

- Le groupe travaille en mode avec amendements (scénarios 18 à 20) ; l'itération est échue au terme de la durée fixée au démarrage du groupe (scénario 14b) ou au terme de l'itération précédente (scénario 21).
- Des amendements ont été soumis (scénario 18) : chacun réunit des modifications par une même intention et porte sa justification.
- Les amendements qui portent sur les mêmes passages ont été regroupés en un seul scrutin, où ils sont en concurrence les uns avec les autres et avec le texte d'origine.
- Bob est participant du groupe et appartient à la liste des votants figée au début de la période de vote ; un participant arrivé depuis votera au scrutin suivant (scénario 15).

## Étapes du scénario

1. À sa synchronisation, l'application de Bob détecte les scrutins ouverts et lui indique le nombre de scrutins qui l'attendent : aucun serveur ne lui a rien poussé (scénario 25).
2. Bob ouvre le scrutin : l'application affiche les versions concurrentes, avec l'intention et la justification de chaque amendement (scénario 18), de manière à permettre leur comparaison. Les candidats sont les amendements concurrents d'un même passage et le texte d'origine. Dans le cas où l’amendement X modifie les sections 1 et 2, l’amendement Y uniquement le même passage de 1 et l’amendement Z uniquement le même passage de 2, alors Y et Z sont séparément en concurrence contre X. L’amendement Y comprend : son texte modifié dans la section 1 et la section 2 d’origine. L’amendement Z comprend : la section 1 d’origine et son texte modifié dans 2.
3. Il attribue à chaque version qu'il juge une mention parmi les sept que la charte définit (valeurs par défaut du Glossaire métier : Excellent, Très bien, Bien, Assez bien, Passable, Insuffisant, À rejeter), le texte d'origine compris. Il peut laisser certaines versions sans jugement ; cette absence ne vaut pas mention « À rejeter ».
4. Il valide : l'application crée son bulletin, un fichier par votant portant son identification, l'identifiant du scrutin et une mention pour chacun des candidats qu'il juge, le signe (la signature couvre l'identification du votant, l'identifiant du scrutin et les mentions portées) \[et le date / *sans le dater*\], puis le dépose dans le dépôt du groupe.
5. Le Vérificateur contrôle que Bob appartient au corps électoral, que le scrutin est ouvert au moment du dépôt et que chaque mention portée est valide : il refuse tout bulletin mal formé, mal signé ou illégal, mais pas un bulletin partiel pour le seul motif qu'un candidat n'a pas été jugé.
6. Bob peut remplacer son bulletin jusqu'à la clôture : seul le dernier compte. Dans un groupe de douze participants au plus, le vote est nominatif sous pseudonyme. La réunion des bulletins, la clôture et le dépouillement sont l'objet du scénario 20.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant B as Bob
    participant A as Application reteKuneAgi
    participant G as Dépôt du groupe
    participant V as Vérificateur
    G-->>A: Scrutin ouvert
    A-->>B: À la synchronisation, affiche le scrutin qui l'attend
    B->>A: Ouvre le scrutin et compare les versions concurrentes
    B->>A: Attribue des mentions aux versions jugées, texte d'origine compris
    A->>A: Signe le bulletin (et le date)
    A->>G: Dépose le bulletin, éventuellement partiel
    V-->>G: Votant inscrit, scrutin ouvert, chaque mention portée valide
    B->>A: Remplace son bulletin jusqu'à la clôture, seul le dernier compte
```

Ce scénario est celui où Bob juge les versions en concurrence : on ne vote jamais « pour ou contre » un amendement qui a un rival, et chaque version, y compris celle qui ne change rien, peut être jugée au même titre que les propositions de changement, le texte d'origine n'étant pas pris pour un point de repère neutre. L'affichage de l'intention et de la justification de chaque amendement permet à Bob de comparer les textes, pas les personnes. Contrairement à KuneAgi, où le serveur taisait le nom des votants, le bulletin est un fichier signé : dans un groupe de douze participants au plus, le vote est nominatif sous pseudonyme, et chacun peut vérifier que seuls les votants inscrits ont voté. Bob peut remplacer son bulletin jusqu'à la clôture : son jugement n'est figé qu'au dernier moment. Son bulletin peut être partiel, sans que l'absence de jugement sur une version vale rejet réel. La réunion des bulletins, la clôture et le dépouillement sont l'objet du scénario 20.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].