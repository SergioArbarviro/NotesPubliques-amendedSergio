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
resume: 'Scénario de vote d''un participant : Bob consulte les versions en concurrence dans un scrutin, y compris le texte d''origine, attribue une mention aux versions qu''il juge parmi sept, de « Excellent » à « À rejeter », sur un bulletin signé \[et daté / *non daté*\] qu''il peut remplacer jusqu''à la clôture ; il peut laisser certaines versions sans jugement, sans que cette absence vaille mention « À rejeter » ; la réunion des bulletins, la clôture et le dépouillement sont l''objet du scénario 20 ; chaque bulletin ou remplacement accepté reçoit un reçu signé et une entrée de journal, avec recours et correction des omissions prouvées.'
schema_version: 1
uid: 01M9ZWMY7P9VDB4F6T3KQJ2GSC
date_creation: 2026-12-11
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Voter les amendements au jugement majoritaire**

## Résumé

À sa synchronisation, l'application de Bob détecte les scrutins ouverts et lui indique ceux qui l'attendent, sans notification poussée. Bob ouvre le scrutin et compare les versions concurrentes, avec l'intention et la justification de chaque amendement. Il attribue à chaque version qu'il juge l'une des sept mentions, de « Excellent » à « À rejeter ». Il peut ne pas porter de jugement sur certaines versions. Son bulletin est un fichier signé \[et daté / *non daté*\].

Bob dépose son bulletin dans le dépôt du groupe ; le Vérificateur contrôle son inscription, l'ouverture du scrutin et la validité des mentions portées, sans refuser un bulletin partiel. Bob peut remplacer son bulletin jusqu'à la clôture, seul le dernier compte. La réunion des bulletins, la clôture et le dépouillement sont l'objet du scénario 20.

Chaque bulletin ou remplacement accepté est inscrit dans le journal du scrutin puis donne lieu à un reçu signé `rKA-recu-acte-v1`, selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. Le vote reste nominatif sous pseudonyme dans le groupe. Le Vérificateur rapproche reçus, journal `rKA-journal-scrutin-v1` et liste de clôture. Une omission prouvée d'un bulletin valide reçu dans les temps est corrigée par un nouvel enregistrement qui supplée l'ancien, sans effacer l'historique ni doubler les effets ; une allégation sans preuve ne change pas automatiquement le résultat.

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
4. Il valide : l'application crée son bulletin, un fichier par votant portant son identification, l'identifiant du scrutin et une mention pour chacun des candidats qu'il juge, le signe (la signature couvre l'identification du votant, l'identifiant du scrutin et les mentions portées) \[et le date / *sans le dater*\], puis le dépose dans le dépôt du groupe. Après validation, l'autorité ou la copie réceptrice inscrit l'acceptation dans le journal `rKA-journal-scrutin-v1` et délivre à Bob un reçu signé `rKA-recu-acte-v1` portant `scrutin_id`, `acte_id`, `revision_acte`, `empreinte_acte` et la référence de l'événement de journal.
5. Le Vérificateur contrôle que Bob appartient au corps électoral, que le scrutin est ouvert au moment du dépôt et que chaque mention portée est valide : il refuse tout bulletin mal formé, mal signé ou illégal, mais pas un bulletin partiel pour le seul motif qu'un candidat n'a pas été jugé.
6. Bob peut remplacer son bulletin jusqu'à la clôture : seul le dernier compte. Le remplacement conserve le même `acte_id`, incrémente `revision_acte` et reçoit son propre événement de journal et son propre reçu signé ; les versions antérieures restent conservées pour audit. Dans un groupe de douze participants au plus, le vote est nominatif sous pseudonyme. La réunion des bulletins, la clôture et le dépouillement sont l'objet du scénario 20.

7. Après la clôture, Bob ou tout vérificateur peut journaliser une réclamation `rKA-reclamation-omission-v1` et présenter le reçu ou une autre preuve signée de réception dans les temps. Le scénario 20 contrôle cette preuve et recalcule le résultat si l'omission est établie ; le présent scénario ne modifie pas lui-même un bulletin clos. Sans reçu ni preuve du journal, la réclamation est conservée sans changement automatique.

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
    G-->>B: Reçu signé liant scrutin, acte, révision et événement de journal
    V-->>G: Votant inscrit, scrutin ouvert, chaque mention portée valide
    B->>A: Remplace son bulletin jusqu'à la clôture, seul le dernier compte
    G-->>B: Nouveau reçu signé pour la révision courante, historique conservé
    V->>V: Rapproche reçus, journal et liste de clôture
    opt Omission alléguée après clôture
        B->>V: Réclamation avec reçu ou autre preuve signée
        V->>V: Journalise et transmet au dépouillement du scénario 20
    end
```

Ce scénario est celui où Bob juge les versions en concurrence : on ne vote jamais « pour ou contre » un amendement qui a un rival, et chaque version, y compris celle qui ne change rien, peut être jugée au même titre que les propositions de changement, le texte d'origine n'étant pas pris pour un point de repère neutre. L'affichage de l'intention et de la justification de chaque amendement permet à Bob de comparer les textes, pas les personnes. Contrairement à KuneAgi, où le serveur taisait le nom des votants, le bulletin est un fichier signé : dans un groupe de douze participants au plus, le vote est nominatif sous pseudonyme, et chacun peut vérifier que seuls les votants inscrits ont voté. Bob peut remplacer son bulletin jusqu'à la clôture : son jugement n'est figé qu'au dernier moment. Son bulletin peut être partiel, sans que l'absence de jugement sur une version vale rejet réel. La réunion des bulletins, la clôture et le dépouillement sont l'objet du scénario 20.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].