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
titre: 'rKA Scénario 42 : Rechercher et suivre ses centres d''intérêt'
type: document
themes:
- genie-logiciel
- scenarios
- metadonnees
- obsidian
- kuneagi
resume: 'Scénario de recherche : application de filtres sur les étiquettes de la liste fixe portée par la charte, requêtes mémorisées comme centres d''intérêt sous forme de phrases logiques (opérateurs ET, OU, NON et parenthèses), alertes calculées localement quand un Problème ou une Proposition d''Action nouveau y répond, le tout sans Intelligence Artificielle.'
schema_version: 1
uid: 01M9ZEGR40XKTCG4BD9Z4F19DY
date_creation: 2026-12-05
langue: fr
date_modification: 2026-12-18
metadata_verifiees: false
---

# **Rechercher et suivre ses centres d'intérêt**

## Résumé

Bob cherche ce qui s'est dit sur le stationnement. Cela relève des étiquettes « Transports » et « Mobilité douce » : il recherche sur son téléphone le résultat de l'application du filtre (« Transports » ET « Mobilité douce ») ET NON « Automobile » sur les contenus existants. Comme il souhaite suivre cette question, il mémorise sa recherche, la phrase logique reliant ces étiquettes, comme centre d'intérêt. Désormais, son application l'alertera quand un Problème ou une Proposition d'Action y répondra.

## Acteurs en jeu

- **Bob** : le membre, qui cherche puis suit une question.
- **Application reteKuneAgi** : tient sur le téléphone de Bob l'index des contenus, exécute les requêtes et calcule les alertes ; rien n'en sort.
- **Dépôts suivis** : le dépôt de communauté et les dépôts des groupes de travail, dont les contenus sont indexés à la synchronisation.

## Prérequis

- Bob a synchronisé les dépôts de la communauté et des groupes qu'il suit.
- L'index local a été construit à partir des en-têtes des fichiers, qui portent notamment les étiquettes, chacune choisie dans la liste fixe portée par la charte (« Transports », « Mobilité douce », « Automobile », etc.) ; les contenus eux-mêmes ne sont pas indexés, il n'y a donc pas de recherche en texte libre.

## Étapes du scénario

1. Bob cherche ce qui s'est dit sur le stationnement. Il ouvre la recherche de son application et voit que la question relève des étiquettes « Transports » et « Mobilité douce » de la liste fixe portée par la charte.
2. Il construit son filtre : (« Transports » ET « Mobilité douce ») ET NON « Automobile ». Les phrases logiques peuvent utiliser tous les opérateurs logiques (ET, OU, NON) et des parenthèses pour spécifier l'ordre des opérations. L'opérateur ET impose la présence simultanée des étiquettes qu'il relie, OU la présence d'au moins l'une d'elles, NON l'exclusion de l'étiquette qu'il porte. L'application exécute la requête sur son index local, comme une recherche en base de données sur les en-têtes des contenus, et affiche les Problèmes, Propositions d'Action, messages et groupes de travail qui portent ces deux étiquettes. Aucune Intelligence Artificielle n'intervient : les en-têtes portent les étiquettes déclarées à la création des contenus (scénario 14a), et l'évaluation de la phrase logique est purement mécanique.
3. Bob trie les résultats : par date, par nombre de Jetons de Priorité posés, par titre ; il peut les resserrer par type de contenu (Problème, Proposition d'Action), par période, par auteur (pseudonyme) ou par état.
4. Comme il souhaite suivre cette question, il mémorise sa recherche, la phrase logique reliant ces étiquettes, et non la liste des contenus trouvés, comme centre d'intérêt, sous le nom « Stationnement et vélos ».
5. Il choisit d'être alerté quand un Problème ou une Proposition d'Action y répondra.
6. À chaque synchronisation, l'application rejoue ses centres d'intérêt sur les nouveautés : pour chaque contenu nouveau, elle évalue la valeur de sa phrase logique sur les étiquettes de son en-tête, et ajoute les résultats à ses notifications (scénario 25).
7. La recherche et les centres d'intérêt ne quittent pas le téléphone de Bob : ils ne figurent ni dans sa fiche de membre ni dans le dépôt de la communauté ; aucun autre membre ne peut donc savoir ce qu'il cherche, ni ce qu'il suit.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant B as Bob
    participant A as Application reteKuneAgi
    participant X as Index local
    participant R as Dépôts suivis
    B->>A: Cherche le stationnement, voit les étiquettes Transports et Mobilité douce
    B->>A: Construit le filtre (Transports ET Mobilité douce) ET NON Automobile
    A->>X: Exécute la requête sur les en-têtes
    X-->>A: Contenus Transports et Mobilité douce, hors Automobile
    B->>A: Trie et resserre les résultats
    B->>A: Mémorise la phrase logique comme centre d'intérêt
    A->>R: Synchronise, plus tard
    A->>X: Rejoue les centres d'intérêt sur les nouveautés
    A->>B: Alerte, un Problème ou une Proposition d'Action y répond
```

Ce diagramme illustre les « centres d'intérêt » des spécifications de 2011, qui étaient déjà des requêtes mémorisées ; la différence est double : leur emplacement, ils ne sont plus sur un serveur, donc personne ne peut dresser le portrait des curiosités de Bob, et leur moteur, là où KuneReti les fonde sur l'Intelligence Artificielle, reteKuneAgi les fonde sur le jeu fixe d'étiquettes porté par la charte et sur des requêtes en base de données sur les en-têtes, si bien que tout fonctionne même en l'absence de toute Intelligence Artificielle. Une éventuelle assistance par Intelligence Artificielle pour suggérer des étiquettes lors de la création d'un contenu ne modifie pas ce fonctionnement : la recherche et le suivi restent fondés sur les étiquettes effectivement attribuées aux documents. La liste fixe fait la force du système : chaque contenu est étiqueté à sa création dans un vocabulaire commun et fermé, la phrase logique d'un centre d'intérêt s'évalue mécaniquement sur les en-têtes, et le résultat est le même pour tous ; son corollat est sa rigidité : les contenus ne sont pas indexés, il n'y a pas de recherche en texte libre, et une question qui ne cadre dans aucune étiquette existante ne se retrouve que par la lecture. Deux règles, désormais tranchées, complètent le tableau : d'abord, il n'y a pas de texte libre dans la recherche, les contenus n'étant pas indexés, la requête n'évalue que la phrase logique sur les étiquettes des en-têtes ; ensuite, la liste fixe peut évoluer par scrutin scellé de toute la communauté (scénario 5) sans casser les centres d'intérêt déjà définis : l'ajout d'étiquettes ne pose aucun problème, et quand une étiquette est supprimée, les contenus qui la portent la conservent et les membres peuvent toujours définir des centres d'intérêt sur elle, seul l'ajout d'une étiquette obsolète à un contenu, ancien ou nouveau, étant interdit ; les centres d'intérêt travaillent ainsi à la fois sur l'ancien jeu d'étiquettes et sur un stock figé de contenus, et sur le nouveau jeu et sur un stock qui augmente au cours du temps.

Cas d'utilisation : « Recueillir les contributions et tenir les idées ». Retour à l'analyse : [[rKA Analyse]].