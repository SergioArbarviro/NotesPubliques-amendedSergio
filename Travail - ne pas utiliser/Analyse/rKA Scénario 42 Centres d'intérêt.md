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
titre: rKA Scénario 42 : Rechercher et suivre ses centres d'intérêt
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - reteKuneAgi
resume: Bob recherche les Problèmes et les Propositions d’Action portant sur le stationnement des vélos, au moyen d’une expression logique combinant les étiquettes « Transports », « Urbanisme » et « Mobilité douce ». Il mémorise cette expression comme centre d’intérêt. Son application l’alertera, après synchronisation, lorsqu’un nouveau Problème ou une nouvelle Proposition d’Action correspondra à cette recherche.
schema_version: 1
langue: fr
metadata_verifiees: false
---

# rKA Scénario 42 : Rechercher et suivre ses centres d'intérêt

## Résumé

Bob souhaite retrouver les Problèmes et les Propositions d’Action publiés dans la Coopérative des Tilleuls au sujet du stationnement, notamment celui des vélos.

La communauté utilise un jeu fixe d’étiquettes défini dans sa Charte. Bob identifie les étiquettes pertinentes pour sa recherche : « Transports », « Urbanisme » et « Mobilité douce ». Il demande à son application de rechercher les documents correspondant à une expression logique combinant ces étiquettes.

L’application consulte les documents disponibles sur son appareil et lui présente ceux qui satisfont à cette condition. Bob peut ensuite mémoriser cette expression logique sous le nom « Stationnement et vélos ».

À chaque synchronisation ultérieure, son application examine les nouveaux Problèmes et les nouvelles Propositions d’Action publiés. Elle applique à leurs étiquettes les expressions logiques mémorisées par Bob et lui signale les nouveaux documents correspondant à ses centres d’intérêt.

Les expressions logiques peuvent utiliser les trois opérateurs **ET**, **OU** et **NON**, et les combiner entre eux. Les centres d’intérêt sont enregistrés exclusivement sur l’appareil de Bob. Ils ne sont transmis ni au dépôt de la communauté ni aux autres membres. Le mécanisme repose sur des recherches déterministes dans un jeu fixe d’étiquettes et fonctionne sans Intelligence Artificielle.

## Acteurs en jeu

- **Bob** : membre qui recherche des contenus et souhaite suivre certains sujets.
- **Application reteKuneAgi de Bob** : effectue les recherches sur les documents disponibles localement, mémorise les centres d’intérêt et calcule les notifications.
- **Dépôt de la communauté** : contient les Problèmes et les Propositions d’Action publiés, associés aux étiquettes choisies dans le jeu défini par la Charte.

## Prérequis

- Bob est membre de la Coopérative des Tilleuls.
- La Charte de la communauté définit un jeu fixe d’étiquettes.
- Les Problèmes et les Propositions d’Action publiés sont associés à une ou plusieurs étiquettes de ce jeu.
- Bob a synchronisé les dépôts de la communauté sur son appareil, de sorte que son application dispose des documents à rechercher.

## Étapes du scénario

1. **Définition de la recherche.** Bob ouvre la fonction de recherche et sélectionne les étiquettes pertinentes dans la liste fixe définie par la Charte. Il construit une expression logique en utilisant les opérateurs **ET**, **OU** et **NON**. Ces opérateurs peuvent être combinés entre eux, avec les parenthèses nécessaires pour préciser l'ordre des opérations.

   Par exemple, pour rechercher des documents concernant le stationnement des vélos, Bob peut construire l'expression suivante :

   `("Transports" ET "Mobilité douce") ET NON "Transport aérien"`

   Il pourrait aussi choisir une expression plus large, telle que :

   `"Transports" OU "Urbanisme"`

2. **Application du filtre.** Son application recherche, parmi les Problèmes et les Propositions d’Action disponibles localement, les documents dont les étiquettes satisfont l'expression logique définie par Bob. L'opérateur **ET** impose la présence simultanée des étiquettes concernées ; l'opérateur **OU** accepte la présence d'au moins l'une d'entre elles ; l'opérateur **NON** exclut les documents portant l'étiquette concernée. Les parenthèses permettent de combiner ces conditions sans ambiguïté.

3. **Présentation des résultats.** L’application présente à Bob les documents qui répondent à cette condition. Il peut ainsi retrouver les contenus correspondant à son sujet de recherche, sans avoir à parcourir individuellement tous les documents de la communauté.

4. **Mémorisation du centre d’intérêt.** Bob décide de suivre durablement ce sujet. Il enregistre sa recherche sous le nom « Stationnement et vélos ». L’application mémorise localement l'expression logique complète, et non une simple liste des documents obtenus lors de la recherche initiale.

5. **Détection des nouveaux contenus.** Lors de chaque synchronisation ultérieure, l’application prend connaissance des nouveaux Problèmes et des nouvelles Propositions d’Action publiés depuis la synchronisation précédente. Elle applique à leurs étiquettes les expressions logiques correspondant aux centres d’intérêt mémorisés par Bob.

6. **Notification.** Lorsqu’un nouveau document satisfait l’une de ces expressions logiques, l’application ajoute une notification à celles présentées à Bob, conformément au scénario 25. La notification lui permet de prendre connaissance du nouveau contenu et de le consulter.

7. **Conservation locale.** Les centres d’intérêt de Bob, leurs intitulés et les expressions logiques correspondantes restent enregistrés sur son appareil. Ils ne sont pas ajoutés à sa fiche de membre et ne sont pas transmis au dépôt de la communauté. Aucun autre membre ne peut donc consulter la liste des sujets que Bob souhaite suivre.

## Diagramme de séquence Mermaid

```mermaid id="zulzu9"
sequenceDiagram
    actor B as Bob
    participant A as Application de Bob
    participant D as Dépôts de la communauté

    B->>A: Sélectionne des étiquettes et construit une expression logique
    Note over B,A: Opérateurs ET, OU, NON et parenthèses
    A->>A: Recherche dans les documents disponibles localement
    A-->>B: Présente les Problèmes et Propositions d'Action correspondants

    B->>A: Mémorise la recherche « Stationnement et vélos »
    A->>A: Enregistre localement l'expression logique complète

    Note over A,D: Synchronisation ultérieure
    A->>D: Récupère les nouveaux contenus publiés
    D-->>A: Nouveaux Problèmes et Propositions d'Action
    A->>A: Applique les expressions logiques aux étiquettes des nouveautés
    A-->>B: Présente les notifications correspondant aux résultats
```

## Conclusion

La recherche et le suivi des centres d’intérêt reposent sur un mécanisme simple : l'application applique des expressions logiques aux étiquettes des Problèmes et des Propositions d’Action.

Les étiquettes appartiennent à un jeu fixe défini par la Charte de la communauté. Les expressions logiques peuvent combiner les opérateurs **ET**, **OU** et **NON**, ainsi que des parenthèses permettant de définir précisément les conditions de recherche. Les centres d’intérêt sont des recherches mémorisées localement, et non des profils thématiques publiés ou partagés.

Ce mécanisme présente trois caractéristiques essentielles :

- **Déterminisme** : les résultats découlent directement des étiquettes présentes dans les documents et de l'expression logique choisie par le membre.
- **Autonomie** : la recherche et le calcul des notifications ne nécessitent aucune Intelligence Artificielle ni aucun serveur central.
- **Confidentialité** : les centres d’intérêt restent sur l'appareil du membre et ne sont pas communiqués à la communauté.

Une éventuelle assistance par IA pour suggérer des étiquettes lors de la création d'un document ne modifie pas ce fonctionnement : la recherche et le suivi décrits dans ce scénario restent fondés sur les étiquettes effectivement attribuées aux documents.

## Références

- Présentation générale de reteKuneAgi, notamment § 4.2.2 (Sélection et regroupement des Problèmes), § 4.4 (La première contribution) et § 5.10 (Les notifications).
- rKA Analyse, scénario 42 : Rechercher et suivre ses centres d'intérêt.
- rKA Glossaire métier, définition de « Centre d'intérêt ».
- KR Scénario 42 : Rechercher et suivre ses centres d'intérêts.
- rKA Scénario 25 : Recevoir des notifications.
