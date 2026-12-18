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
titre: 'rKA Scénario 14a : Créer la première version d''un Problème ou d''une Proposition d''Action'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario d''écriture de la première version d''un Problème ou d''une Proposition d''Action, dans la limite du nombre de contenus qu''un membre peut publier par fenêtre glissante de sept jours (sept par défaut), limite commune aux Problèmes et aux Propositions d''Action et contrôlée seulement au moment de publier, l''écriture locale de brouillons restant illimitée : choix de la nature du document, modèle de texte venu du dépôt de communauté et découpé en sections, ébauche écrite directement, même de façon très parcellaire, rattachement d''une Proposition d''Action à au moins un Problème publié, puis publication, qui consomme une unité de la limite et soumet le contenu à la Modération distribuée (scénario 41), qu''il soit ensuite validé ou refusé — sans idées, sans agrégateurs d''idées ni idée mûre, contrairement à KuneReti.'
schema_version: 1
uid: 01M9ZEGR40MBTAD593K0ZWC6JN
date_creation: 2026-12-05
langue: fr
date_modification: 2026-12-18
metadata_verifiees: false
---

# **Créer la première version d'un Problème ou d'une Proposition d'Action**

## Résumé

Pour limiter les abus et protéger la capacité de Modération distribuée, le nombre de contenus, Problèmes ou Propositions d'Action, qu'un membre peut publier par fenêtre glissante de sept jours est limité par la charte (sept par défaut) ; la limite est commune aux deux catégories, sans quota distinct pour chacune, et ce plafond se contrôle au moment de publier, pas à l'écriture : Alice peut écrire et conserver localement autant de brouillons qu'elle veut. Elle souhaite soulever un Problème : les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité. Elle choisit sur son application la nature du document qu'elle crée, Problème ou Proposition d'Action ; cela ouvre le modèle de texte correspondant, venu du dépôt de communauté. Alice écrit son ébauche sur son ordinateur ou son téléphone, en répondant aux questions que le modèle lui pose pour l'aider à réfléchir, même de façon très parcellaire. Lorsqu'elle écrit une Proposition d'Action, elle doit la rattacher à au moins un Problème publié. Lorsqu'elle est satisfaite de sa première version, ou quand elle n'arrive plus à aller plus loin, et si elle n'a pas dépassé le plafond de publication, elle publie son contenu, ce qui le soumet à la Modération distribuée (scénario 41) ; cette publication consomme une unité du plafond, que le contenu soit ensuite validé ou refusé. Le document est écrit directement : reteKuneAgi n'a ni idées, ni agrégateurs d'idées, ni idée mûre, contrairement à KuneReti.

## Acteurs en jeu

- **Alice** : la membre qui écrit la première version.
- **Application reteKuneAgi** : ouvre les modèles de texte, signe l'en-tête et publie.
- **Dépôt de communauté** : porte les modèles de documents de Problème et de Proposition d'Action, découpés en sections, et la liste des Problèmes publiés.
- **Modération distribuée** : trois membres tirés au sort, qui ne jugent que le respect des personnes et de la charte (scénario 41).

## Prérequis

- Alice est membre de la Coopérative des Tilleuls (scénario 2, puis 3a ou 3b).
- La charte porte les modèles de documents de Problème et de Proposition d'Action, découpés en sections, et la liste fixe des étiquettes.
- La charte fixe le nombre maximal de contenus qu'un membre peut publier par période glissante de sept jours (sept par défaut), limite commune aux Problèmes et aux Propositions d'Action, pour limiter les abus et la saturation de la capacité de Modération distribuée ; ce plafond ne limite que la publication : l'écriture locale de brouillons reste libre et illimitée.
- La charte des Tilleuls prévoit la Modération distribuée : tout nouveau contenu est relu avant d'être affiché (scénario 41).

## Étapes du scénario

1. Alice souhaite soulever un Problème ou faire une Proposition d'Action. Par exemple, elle soulève le Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité ». Elle peut écrire et conserver localement autant de brouillons qu'elle veut : aucun plafond ne s'applique à l'écriture, le contrôle ne portera que sur la publication.
2. Elle choisit sur son application la nature du document qu'elle crée : Problème ou Proposition d'Action. L'application ouvre le modèle de texte correspondant, venu du dépôt de communauté : il est découpé en sections et pose à Alice des questions qui l'aident à réfléchir.
3. Lorsqu'elle écrit une Proposition d'Action, elle doit la rattacher à au moins un Problème publié : elle choisit, parmi les Problèmes publiés de la communauté, celui ou ceux auxquels son action répond.
4. Alice écrit son ébauche sur son ordinateur ou son téléphone, dans sa copie personnelle : le texte est écrit directement, même de façon très parcellaire ; elle répond aux questions du modèle qu'elle sait traiter et laisse les autres en suspens.
5. Elle déclare les étiquettes de son contenu dans son en-tête, choisies dans la liste fixe portée par la charte : elles permettront aux autres membres de le trouver et de le suivre (scénario 42). Une assistance par Intelligence Artificielle peut éventuellement lui suggérer des étiquettes, mais elle n'est pas nécessaire au fonctionnement : seules comptent les étiquettes effectivement déclarées dans l'en-tête.
6. Lorsqu'elle est satisfaite de sa première version, ou quand elle n'arrive plus à aller plus loin, l'application vérifie qu'elle n'a pas dépassé le nombre maximal de contenus, défini par la charte, qu'elle a le droit de publier dans la fenêtre glissante de sept jours ; la limite est commune aux Problèmes et aux Propositions d'Action, Alice ne dispose pas d'un quota distinct pour chacune. Au-delà, la publication est refusée jusqu'à ce que la fenêtre avance, les publications les plus anciennes sortant du décompte : le brouillon reste conservé dans sa copie personnelle et Alice peut continuer à le modifier. Sinon, Alice publie son contenu : l'application en signe l'en-tête, qui porte le type du contenu, son identifiant, son état, ses liens et sa signature, le dépose dans le dépôt de communauté et le soumet à la Modération distribuée (scénario 41). Cette publication consomme une unité du plafond, que le contenu soit ensuite validé ou refusé par la Modération distribuée.
7. Trois membres tirés au sort le lisent : ils ne jugent pas le fond, seulement le respect des personnes et de la charte. Un refus doit citer le passage en cause et la règle enfreinte ; sinon, le contenu est publié \[au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\].
8. Le contenu publié est visible de tous ; il réside dans le dépôt de communauté, qu'il ait ou non été validé par la Modération distribuée, jusqu'à ce que le scénario 14b le porte dans le dépôt du groupe. Il n'y a pas encore de groupe de travail : l'ouverture du groupe, qui co-écrira à partir de cette première version, est le scénario 14b. Si le groupe n'atteint pas son quorum, le contenu reste indéfiniment dans cet état ; tant qu'il n'a pas été publié par un groupe de travail, il ne peut pas recevoir de Jetons de Priorité (pour un Problème) ni faire l'objet d'un jugement majoritaire (pour une Proposition d'Action).

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Al as Alice
    participant A as Application reteKuneAgi
    participant F as Copie personnelle
    participant C as Dépôt de communauté
    participant M as Modération distribuée
    Al->>A: Choisit la nature du document (Problème ou Proposition d'Action)
    C-->>A: Modèle de texte correspondant, découpé en sections
    Al->>F: Écrit son ébauche, très parcellaire si besoin, brouillons locaux illimités
    Al->>A: Rattache sa Proposition d'Action à un Problème publié
    Al->>A: Déclare les étiquettes de l'en-tête (liste fixe)
    A->>A: Vérifie le plafond de publications (fenêtre glissante de sept jours, commune aux deux catégories)
    alt Plafond atteint
        A-->>Al: Publication refusée pour le moment, brouillon conservé
    else Plafond non atteint
        Al->>A: Publie sa première version
        A->>C: Dépose le contenu signé, soumis à la modération
        A->>A: Compte une publication de plus dans la fenêtre, que le contenu soit ensuite validé ou refusé
        C->>M: Trois membres tirés au sort le lisent
        alt Rien à dire
            M-->>C: Le contenu est publié
            C-->>Al: Visible de tous, le groupe reste à ouvrir (scénario 14b)
        else Refus
            M-->>C: Refus motivé, passage en cause et règle enfreinte
        end
    end
```

Ce diagramme illustre la rupture avec KuneReti : là-bas, un groupe de travail ne s'ouvrait que sur une idée mûre, signalée par l'agent curateur après l'agrégation des idées (scénario 11) ; la collecte précédait l'écriture, et un seuil de maturité en décidait. reteKuneAgi n'a ni idées, ni agrégateurs d'idées, ni idée mûre : le document décrivant le Problème ou la Proposition d'Action est écrit directement, même de façon très parcellaire, sans phase intermédiaire, et c'est le texte publié, aussi inabouti soit-il, qui devient l'objet de la vie collective — les questions du modèle aident Alice à réfléchir, mais elle peut n'y répondre qu'en partie et publier quand elle n'arrive plus à aller plus loin. Le plafond de publications par fenêtre glissante de sept jours garde ce flux vivable : sans lui, un membre, ou une Intelligence Artificielle agissant en son nom, pourrait saturer la Modération distribuée de textes à relire ; c'est une limite de débit, qui ne dit rien du fond, et elle porte uniquement sur la publication, pas sur l'écriture : les brouillons locaux restent illimités, un membre ne risque de saturer la Modération distribuée que s'il publie ; la limite est commune aux Problèmes et aux Propositions d'Action, sans quota distinct par catégorie, et l'unité est consommée dès la publication, que le contenu soit ensuite validé ou refusé : c'est le dépôt qui sollicite la relecture, pas le verdict de la modération ; le décompte, qui rapproche la date courante, fournie par l'horloge centrale comme au scénario 40, des dates de publication portées par les en-têtes, ne suppose aucun nouveau mécanisme. Le découpage en sections, posé dès le modèle, est ce qui rendra les amendements praticables quand le groupe s'y mettra (scénarios 14b, 18 à 21) ; le rattachement d'une Proposition d'Action à au moins un Problème publié fait que l'action découle toujours d'un problème constaté, jamais l'inverse ; et la publication, soumise à la seule Modération distribuée (scénario 41), qui juge la forme, ne donne encore aucun droit sur le fond : seuls les contenus publiés par un groupe de travail sont éligibles aux Jetons de Priorité (scénario 30a) et au jugement majoritaire (scénario 30b). Deux règles, désormais tranchées, complètent le tableau : le contenu déposé par son autrice réside dans le dépôt de communauté, qu'il ait ou non été validé par la Modération distribuée, jusqu'à ce que le scénario 14b le porte dans le dépôt du groupe ; et un contenu dont le groupe n'atteint pas le quorum reste indéfiniment dans cet état, sans pouvoir recevoir de Jetons de Priorité (pour un Problème) ni faire l'objet d'un jugement majoritaire (pour une Proposition d'Action).

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].