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
titre: 'rKA Scénario 31b : Mettre en œuvre une Proposition d''Action sélectionnée'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario de mise en œuvre d''une Proposition d''Action sélectionnée : Émile, Fatou et Gerhard, qui faisaient partie du groupe de travail qui a publié la Proposition d''Action, acceptent de participer à son Équipe de mise en œuvre, dont les membres sont inscrits dans une liste ; l''Équipe travaille dans un cadre autre que reteKuneAgi, par exemple un espace de travail partagé comme NextCloud, et utilise un autre canal pour diffuser l''information ; si aucun ancien participant n''accepte au terme de la durée fixée par la Charte, la Proposition d''Action est enregistrée comme désélectionnée par manque d''Équipe de mise en œuvre et tous les membres en sont informés ; la désélection ne déclenche aucun mouvement des Jetons de Priorité, restitués à leurs propriétaires lors de la sélection (scénario 31a). La sélection et la désélection référencent le dossier 31a sans recalculer ses seuils.'
schema_version: 1
uid: 01M9ZZ9G5PYW7H4T8Y5E4RSCND
date_creation: 2026-12-23
langue: fr
date_modification: 2026-12-29
metadata_verifiees: false
---

# **Mettre en œuvre une Proposition d'Action sélectionnée**

## Résumé

Émile, Fatou et Gerhard, qui faisaient partie du groupe de travail lorsque la Proposition d'Action « Louer un garage à vélos mobile à la municipalité » a été publiée, acceptent de participer à son Équipe de mise en œuvre : leurs pseudonymes sont inscrits dans la liste des membres de l'Équipe. Celle-ci travaille dans un cadre autre que reteKuneAgi, par exemple un espace de travail partagé comme NextCloud : l'unique objet de reteKuneAgi est d'élaborer et de sélectionner les actions engageant les ressources d'un collectif, pas de les réaliser une fois sélectionnées. Si aucun ancien participant au groupe n'accepte de faire partie de l'Équipe de mise en œuvre au terme de la durée fixée par la charte, la Proposition d'Action est enregistrée comme désélectionnée par manque d'Équipe de mise en œuvre, et tous les membres de la communauté en sont informés. La désélection ne déclenche aucun mouvement des Jetons de Priorité : restitués à leurs propriétaires lors de la sélection (scénario 31a), ils restent à leur disposition.

## Acteurs en jeu

- **Émile, Fatou et Gerhard** : membres qui étaient participants du groupe de travail autour de la Proposition d'Action « Louer un garage à vélos mobile à la municipalité » lorsque celle-ci a été publiée.
- **Driss** : membre de la communauté.
- **Application reteKuneAgi** : inscrit les membres de l'Équipe de mise en œuvre, vérifie les conditions de désélection, enregistre, informe.
- **Dépôt de communauté** : porte la Proposition d'Action sélectionnée et la liste des membres de l'Équipe de mise en œuvre.

## Prérequis

- La Proposition d'Action a été sélectionnée (scénario 31a) avec l'empreinte de son dossier de calcul ; les membres qui étaient participants du groupe de travail à la publication ont été informés de l'option de participer à son Équipe de mise en œuvre. Ce scénario référence ce dossier sans recalculer ses quorums.
- La charte fixe la durée laissée aux anciens participants du groupe de travail pour rejoindre l'Équipe de mise en œuvre (7 jours par défaut, Glossaire métier).

## Étapes du scénario

1. Émile, Fatou et Gerhard, qui faisaient partie du groupe de travail lorsque la Proposition d'Action a été publiée, acceptent de participer à cette Équipe de mise en œuvre. Leurs pseudonymes sont inscrits dans la liste des membres de l'Équipe de mise en œuvre.
2. L'Équipe de mise en œuvre travaille dans un cadre autre que reteKuneAgi, par exemple un espace de travail partagé comme NextCloud : l'unique objet de reteKuneAgi est d'élaborer et de sélectionner les actions engageant les ressources d'un collectif, pas de les réaliser une fois sélectionnées. L'Équipe utilise également un autre canal pour diffuser l'information sur la réalisation ultérieure de la Proposition d'Action.
3. \[Le système compare la date actuelle fournie par l'horloge commune avec la date où la Proposition d'Action a été sélectionnée (et donc où l'appel a été fait aux anciens participants du groupe de travail qui l'a publiée de participer à son Équipe de mise en œuvre) et, la différence étant supérieure à la durée fixée dans la charte, constate qu'aucun ancien participant au groupe n'a accepté de faire partie de l'Équipe de mise en œuvre / *Si aucun ancien participant au groupe n'accepte de faire partie de l'Équipe de mise en œuvre au terme de la durée fixée par la Charte (7 jours par défaut, Glossaire métier), Driss demande à désélectionner la Proposition d'Action. Le système vérifie que les conditions de désélection sont bien satisfaites. Si c'est le cas,*\] le système : (1) enregistre la Proposition d'Action comme désélectionnée par manque d'Équipe de mise en œuvre, en référençant le dossier de sélection du scénario 31a sans recalculer ses seuils ; (2) informe tous les membres de la communauté de ce résultat. La désélection ne déclenche aucun mouvement des Jetons de Priorité : restitués à leurs propriétaires lors de la sélection (scénario 31a), ils restent à leur disposition.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant EFG as Émile, Fatou et Gerhard
    participant S as Application reteKuneAgi
    participant C as Dépôt de communauté
    participant Dr as Driss
    participant M as Membres de la communauté
    EFG->>S: Acceptent de participer à l'Équipe de mise en œuvre
    S->>C: Inscrit leurs pseudonymes dans la liste des membres de l'Équipe
    alt Aucun ancien participant n'a rejoint l'Équipe au terme de la durée fixée par la charte
        Dr->>S: Demande la désélection de la Proposition d'Action
        S->>C: Vérifie les conditions, enregistre la désélection par manque d'Équipe de mise en œuvre
        C-->>M: Proposition d'Action désélectionnée, Jetons de Priorité inchangés
    end
```

L'Équipe de mise en œuvre marque la frontière du logiciel : reteKuneAgi s'arrête à la sélection de l'action, sa réalisation se fait ailleurs, dans un cadre et sur un canal choisis par l'Équipe. Et l'échec est prévu : sans Équipe de mise en œuvre au terme de la durée fixée par la charte, la Proposition d'Action est désélectionnée par manque d'Équipe de mise en œuvre ; une nouvelle sélection, si les cinq conditions du scénario 31a se réunissent à nouveau, désigne alors une autre Proposition d'Action. La désélection ne déclenche aucun mouvement des Jetons de Priorité : restitués à leurs propriétaires lors de la sélection (scénario 31a), ils restent à leur disposition, et la Proposition d'Action désélectionnée ne peut plus satisfaire la cinquième condition du scénario 31a, qui exige qu'elle n'ait pas été désélectionnée par manque d'Équipe de mise en œuvre.

Cas d'utilisation : « Soutenir et sélectionner ». Retour à l'analyse : [[rKA Analyse]].