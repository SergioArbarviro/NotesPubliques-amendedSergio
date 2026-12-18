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
titre: 'rKA Scénario 22 : Dupliquer le contenu généré par un groupe de travail'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario de duplication d''un contenu par copie du dépôt du groupe, avec tout son historique : tout membre de la communauté peut le dupliquer, qu''il en soit ou non participant et que le groupe d''origine soit actif ou clos ; Fatou, qui ne partage pas l''orientation prise par le groupe, ouvre un groupe concurrent sans bloquer ni perturber le groupe précédent ; nouvelle notice citant le contenu d''origine et la version dont elle part, nouveau groupe recrutant ses participants et recensé dans le dépôt de communauté ; les publications des deux groupes sont indépendantes, chacun des contenus étant soumis à la priorisation (Problème) ou au Jugement Majoritaire (Proposition d''Action) de la communauté lorsque son groupe de travail respectif en aura décidé ainsi (scénarios 21 puis 47).'
schema_version: 1
uid: 01M9ZV6X9KYR8WC4Z3E5T7D9PN
date_creation: 2026-12-09
langue: fr
date_modification: 2026-12-18
metadata_verifiees: false
---

# **Dupliquer le contenu généré par un groupe de travail**

## Résumé

Fatou ne partage pas l'orientation prise par le groupe autour du Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité », qui a écarté les vélos-cargos et les tricycles couchés. Tout membre de la communauté peut dupliquer un contenu, Problème ou Proposition d'Action, qu'il participe ou non au groupe qui le travaille, et que ce groupe soit actif ou clos. Fatou, plutôt que de perdre son temps avec ce groupe à y défendre une cause perdue, copie le dépôt du groupe, avec tout son historique, et ouvre un groupe concurrent, sans bloquer ou perturber le groupe précédent. Les publications des deux groupes sont indépendantes : chacun des deux contenus sera soumis à la priorisation (Problème) ou au Jugement Majoritaire (Proposition d'Action) de la communauté lorsque son groupe de travail respectif en aura décidé ainsi (scénarios 21 puis 47).

## Acteurs en jeu

- **Fatou** : la membre qui duplique le contenu et ouvre le groupe concurrent ; la duplication est ouverte à tout membre de la communauté, qu'il participe ou non au groupe d'origine, actif ou clos.
- **Application reteKuneAgi** : copie le dépôt, crée la nouvelle notice, propose le recensement.
- **Dépôt du groupe d'origine** : copié avec tout son historique, il poursuit son travail ou reste disponible comme archive (scénario 46b).
- **Dépôt du nouveau groupe** : la copie, qui porte la version de départ du contenu concurrent.
- **Dépôt de communauté** : recense le nouveau groupe et portera les deux contenus soumis à tous.

## Prérequis

- Un groupe de travail (scénario 14b), actif ou clos, travaille ou a travaillé un Problème ou une Proposition d'Action ; les modes de travail utilisés peuvent être n'importe quelle combinaison du mode wiki et du mode avec amendements. Tout membre de la communauté peut dupliquer son contenu, qu'il en soit ou non participant.
- Le membre qui duplique participe à moins de groupes de travail que la limite de la charte : la charte limite le nombre de groupes de travail auxquels chaque membre peut participer, un nombre qu'elle définit (cinq par défaut, la valeur du Glossaire métier).
- La seule condition portant sur Fatou est qu'elle est membre de la communauté.

## Étapes du scénario

1. Fatou choisit de partir d'une copie plutôt que de défendre une cause perdue : l'application copie le dépôt du groupe, avec tout son historique — texte, amendements, messages, scrutins — et la paternité de chaque phrase reste inscrite.
2. Elle donne un nouveau titre à son contenu, qui est de la même nature que le contenu du groupe de départ : un Problème ou une Proposition d'Action.
3. L'application crée une nouvelle notice, avec un nouvel identifiant, qui cite le contenu d'origine et la version dont elle part, désignée par son empreinte.
4. Les participants et les scrutins de l'ancien groupe ne sont pas repris : le nouveau groupe part avec Fatou seule et recrute ses participants (scénario 15) ; il devient actif quand il atteint son quorum (scénario 14b).
5. Le nouveau dépôt est publié, et le groupe est recensé dans le dépôt de communauté (scénario 14b) : les deux contenus concurrents et leur ancêtre commun sont visibles de tous.
6. Chaque groupe poursuit ses itérations sans blocage ni perturbation, et les publications des deux groupes sont indépendantes : chacun des contenus sera soumis à la priorisation (Problème) ou au Jugement Majoritaire (Proposition d'Action) de la communauté lorsque son groupe de travail respectif en aura décidé ainsi (scénarios 21 puis 47).

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Fa as Fatou
    participant A as Application reteKuneAgi
    participant O as Dépôt du groupe d'origine
    participant N as Dépôt du nouveau groupe
    participant C as Dépôt de communauté
    Fa->>A: Décide de partir d'une copie du dépôt du groupe
    A->>O: Copie le dépôt avec tout son historique
    A->>N: Crée la nouvelle notice, cite l'origine et la version de départ (empreinte)
    A->>N: Inscrit Fatou comme participante, le groupe recrute (scénario 15)
    A->>C: Propose le recensement du nouveau groupe (scénario 14b)
    C-->>Fa: Deux contenus concurrents visibles, un ancêtre commun
    O-->>Fa: Le groupe d'origine poursuit ses itérations, non perturbé
```

Ce scénario est le droit de sortie du groupe de travail : le *fork*, métaphore empruntée au logiciel libre, est devenu le mécanisme lui-même. Une minorité qui perd le vote n'est jamais enfermée : elle garde la main, son travail n'est pas perdu, et un groupe en désaccord ne se bloque pas, puisque la copie se fait sans bloquer ni perturber le groupe précédent — la minorité ne peut pas faire obstruction, la majorité ne peut pas la faire taire. Et ce droit n'appartient pas aux seuls participants du groupe : tout membre de la communauté peut dupliquer un contenu, y compris sans y avoir jamais participé, et même après la clôture du groupe d'origine, dont l'archive reste disponible. La concurrence entre groupes, que la petitesse des groupes rend possible (scénario 14b), trouve ici sa fonction : plutôt qu'un grand groupe qui s'épuise en disputes, deux contenus issus d'un même ancêtre, dont la notice garde la trace, que la communauté arbitre à la publication (scénarios 21 puis 47), chacun selon sa nature : Jetons de Priorité pour un Problème (scénario 30a), Jugement Majoritaire pour une Proposition d'Action (scénario 30b). Le même mécanisme sert ailleurs qu'après un désaccord : reprendre le contenu archivé d'un groupe clos pour inactivité ou d'une Proposition d'Action désélectionnée (scénarios 46b et 31), ou dupliquer le dépôt d'un groupe d'une autre communauté (scénario 1b).

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].---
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
titre: 'rKA Scénario 22 : Dupliquer le contenu généré par un groupe de travail'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario de duplication d''un contenu par copie du dépôt du groupe, avec tout son historique : tout membre de la communauté peut le dupliquer, qu''il en soit ou non participant et que le groupe d''origine soit actif ou clos ; Fatou, qui n''a pas convaincu le groupe d''inclure les vélos-cargos et les tricycles couchés malgré ses amendements, ouvre un groupe concurrent sans bloquer ni perturber le groupe précédent ; nouvelle notice citant le contenu d''origine et la version dont elle part, nouveau groupe recrutant ses participants et recensé dans le dépôt de communauté ; les publications des deux groupes sont indépendantes, chacun des contenus étant soumis à la priorisation (Problème) ou au Jugement Majoritaire (Proposition d''Action) de la communauté lorsque son groupe de travail respectif en aura décidé ainsi (scénarios 21 puis 47).'
schema_version: 1
uid: 01M9ZV6X9KYR8WC4Z3E5T7D9PN
date_creation: 2026-12-09
langue: fr
date_modification: 2026-12-18
metadata_verifiees: false
---

# **Dupliquer le contenu généré par un groupe de travail**

## Résumé

Fatou ne partage pas l'orientation prise par le groupe autour du Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité », qui a écarté les vélos-cargos et les tricycles couchés. Elle n'est pas parvenue à convaincre les autres participants de voter pour ses propositions d'amendement allant dans ce sens, et considère que c'est très important pour elle. Tout membre de la communauté peut dupliquer un contenu, Problème ou Proposition d'Action, qu'il participe ou non au groupe qui le travaille, et que ce groupe soit actif ou clos. Fatou, plutôt que de perdre son temps dans ce groupe à y défendre une cause perdue, copie le dépôt du groupe, avec tout son historique, et ouvre un groupe concurrent, sans bloquer ou perturber le groupe précédent. Les publications des deux groupes sont indépendantes : chacun des deux contenus sera soumis à la priorisation (Problème) ou au Jugement Majoritaire (Proposition d'Action) de la communauté lorsque son groupe de travail respectif en aura décidé ainsi (scénarios 21 puis 47).

## Acteurs en jeu

- **Fatou** : la membre qui duplique le contenu et ouvre le groupe concurrent ; la duplication est ouverte à tout membre de la communauté, qu'il participe ou non au groupe d'origine, actif ou clos.
- **Application reteKuneAgi** : copie le dépôt, crée la nouvelle notice, propose le recensement.
- **Dépôt du groupe d'origine** : copié avec tout son historique, il poursuit son travail ou reste disponible comme archive (scénario 46b).
- **Dépôt du nouveau groupe** : la copie, qui porte la version de départ du contenu concurrent.
- **Dépôt de communauté** : recense le nouveau groupe et portera les deux contenus soumis à tous.

## Prérequis

- Un groupe de travail (scénario 14b), actif ou clos, travaille ou a travaillé un Problème ou une Proposition d'Action ; les modes de travail utilisés peuvent être n'importe quelle combinaison du mode wiki et du mode avec amendements. Tout membre de la communauté peut dupliquer son contenu, qu'il en soit ou non participant.
- Le membre qui duplique participe à moins de groupes de travail que la limite de la charte : la charte limite le nombre de groupes de travail auxquels chaque membre peut participer, un nombre qu'elle définit (cinq par défaut, la valeur du Glossaire métier).
- La seule condition portant sur Fatou est qu'elle est membre de la communauté.

## Étapes du scénario

1. Fatou choisit de partir d'une copie plutôt que de défendre une cause perdue : l'application copie le dépôt du groupe, avec tout son historique — texte, amendements, messages, scrutins — et la paternité de chaque phrase reste inscrite.
2. Elle donne un nouveau titre à son contenu, qui est de la même nature que le contenu du groupe de départ : un Problème ou une Proposition d'Action.
3. L'application crée une nouvelle notice, avec un nouvel identifiant, qui cite le contenu d'origine et la version dont elle part, désignée par son empreinte.
4. Les participants et les scrutins de l'ancien groupe ne sont pas repris : le nouveau groupe part avec Fatou seule et recrute ses participants (scénario 15) ; il devient actif quand il atteint son quorum (scénario 14b).
5. Le nouveau dépôt est publié, et le groupe est recensé dans le dépôt de communauté (scénario 14b) : les deux contenus concurrents et leur ancêtre commun sont visibles de tous.
6. Chaque groupe poursuit ses itérations sans blocage ni perturbation, et les publications des deux groupes sont indépendantes : chacun des contenus sera soumis à la priorisation (Problème) ou au Jugement Majoritaire (Proposition d'Action) de la communauté lorsque son groupe de travail respectif en aura décidé ainsi (scénarios 21 puis 47).

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Fa as Fatou
    participant A as Application reteKuneAgi
    participant O as Dépôt du groupe d'origine
    participant N as Dépôt du nouveau groupe
    participant C as Dépôt de communauté
    Fa->>A: Décide de partir d'une copie du dépôt du groupe
    A->>O: Copie le dépôt avec tout son historique
    A->>N: Crée la nouvelle notice, cite l'origine et la version de départ (empreinte)
    A->>N: Inscrit Fatou comme participante, le groupe recrute (scénario 15)
    A->>C: Propose le recensement du nouveau groupe (scénario 14b)
    C-->>Fa: Deux contenus concurrents visibles, un ancêtre commun
    O-->>Fa: Le groupe d'origine poursuit ses itérations, non perturbé
```

Ce scénario est le droit de sortie du groupe de travail : le *fork*, métaphore empruntée au logiciel libre, est devenu le mécanisme lui-même. Une minorité qui perd le vote n'est jamais enfermée : elle garde la main, son travail n'est pas perdu, et un groupe en désaccord ne se bloque pas, puisque la copie se fait sans bloquer ni perturber le groupe précédent — la minorité ne peut pas faire obstruction, la majorité ne peut pas la faire taire. Et ce droit n'appartient pas aux seuls participants du groupe : tout membre de la communauté peut dupliquer un contenu, y compris sans y avoir jamais participé, et même après la clôture du groupe d'origine, dont l'archive reste disponible. La concurrence entre groupes, que la petitesse des groupes rend possible (scénario 14b), trouve ici sa fonction : plutôt qu'un grand groupe qui s'épuise en disputes, deux contenus issus d'un même ancêtre, dont la notice garde la trace, que la communauté arbitre à la publication (scénarios 21 puis 47), chacun selon sa nature : Jetons de Priorité pour un Problème (scénario 30a), Jugement Majoritaire pour une Proposition d'Action (scénario 30b). Le même mécanisme sert ailleurs qu'après un désaccord : reprendre le contenu archivé d'un groupe clos pour inactivité ou d'une Proposition d'Action désélectionnée (scénarios 46b et 31), ou dupliquer le dépôt d'un groupe d'une autre communauté (scénario 1b).

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].
