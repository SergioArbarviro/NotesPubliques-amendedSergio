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
titre: rKA Scénario 47 Contrôler la conformité d'une proposition avant sa soumission
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Le groupe a voté la publication de son contenu (Problème ou Proposition d''Action). Avant la diffusion à toute la communauté, des contrôleurs tirés au sort vérifient qu''il respecte les principes de la communauté et cite les textes repris. Ils ne jugent pas l''opportunité : les Jetons de Priorité ou le Jugement Majoritaire la diront. Le silence vaut accord, un refus doit être motivé.'
schema_version: 1
uid: 01M9ZHD6K9P3R8T5W2X7Y4B1CE
date_creation: 2026-12-11
langue: fr
date_modification: 2026-12-11
metadata_verifiees: false
---

# **Contrôler la conformité d'une proposition avant sa soumission**

## Résumé

Le groupe de travail a voté la publication de son contenu, Problème ou Proposition d'Action (scénario 21). Avant qu'il soit soumis au soutien de tous, des membres tirés au sort contrôlent deux choses : qu'il respecte les principes de la communauté, et qu'il cite les textes dont il reprend des passages. Ils ne jugent pas l'opportunité du contenu : cela, ce sont les Jetons de Priorité (pour les Problèmes) ou le Jugement Majoritaire (pour les Propositions d'Action) des membres de la communauté qui le diront. S'ils ne disent rien ou si les avis négatifs ne représentent pas une majorité simple des avis exprimés \[au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], le contenu est publié. Un refus doit citer le passage en cause et la règle enfreinte ; en cas de refus, le groupe reprend son travail dans une nouvelle itération.

## Acteurs en jeu

- **Les contrôleurs de conformité** : membres tirés au sort parmi la communauté, hors des participants du groupe.
- **Les participants du groupe** : ont voté la publication du contenu.
- **Application reteKuneAgi** : tire au sort les contrôleurs, prépare le contrôle des reprises, publie le contenu.
- **Dépôt du groupe** : porte le contenu, le rapport des reprises et les avis signés.

## Prérequis

- Le groupe a voté la publication de son contenu (scénario 21).
- La charte active ce contrôle, énonce les principes de la communauté et fixe le nombre de contrôleurs (3 par défaut) et le délai pour voter (10 jours par défaut), le silence valant accord (valeurs du glossaire métier).

## Étapes du scénario

1. Le vote de publication ouvre le contrôle : le contenu n'est pas encore visible de toute la communauté.
2. Les contrôleurs sont tirés au sort parmi les membres de la communauté, hors des participants du groupe.
3. L'application compare le texte aux contenus publiés et à l'historique du dépôt : elle signale les passages repris d'ailleurs et vérifie que leur origine est citée. C'est un calcul sur les textes, que chaque application peut refaire.
4. Chaque contrôleur lit le contenu, les principes de la communauté et le rapport des reprises.
5. Il dépose un avis signé. Un avis défavorable doit citer le passage en cause et le principe enfreint, ou le texte repris sans attribution.
6. \[Au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], le refus a lieu si une majorité simple des avis exprimés est en faveur de ce refus ; dans tous les autres cas (égalité des avis exprimés, y compris si personne ne s'est prononcé, ou majorité simple en faveur de l'acceptation), le contenu est publié.
7. En cas de refus, le contenu revient au groupe avec les motifs : le groupe reprend son travail dans une nouvelle itération, en utilisant pour paramètres de cette itération ceux qui avaient été choisis par le groupe lors du vote qui a abouti à la tentative de publication du contenu (scénario 21).
8. Publié, le contenu est soumis à la priorisation par Jetons de Priorité s'il s'agit d'un Problème (scénario 30a), ou au Jugement Majoritaire s'il s'agit d'une Proposition d'Action (scénario 30b).

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant M as Participants du groupe
    participant G as Dépôt du groupe
    participant A as Application reteKuneAgi
    participant K as Contrôleurs tirés au sort
    M->>G: Votent la publication du contenu (scénario 21)
    A->>A: Tire au sort les contrôleurs, hors du groupe
    A->>G: Compare le texte, signale les reprises
    G-->>K: Contenu, principes, rapport des reprises
    K->>G: Déposent leurs avis signés
    alt Refus à la majorité simple des avis exprimés
        G-->>M: Retour au groupe avec les motifs, nouvelle itération (scénario 21)
    else Pas de refus
        G-->>M: Contenu publié, soumis à la priorisation ou au jugement (scénarios 30a et 30b)
    end
```

## Discussion

C'est le second contrôle par les pairs du parcours d'un contenu : la modération (scénario 41) juge, au dépôt du contenu, le respect des personnes et de la charte ; celui-ci juge, avant la diffusion, le respect des principes et l'attribution des reprises. L'obligation de citer ce qu'on reprend est déjà tenue en partie par l'historique des dépôts : le contrôle porte sur ce qui a été recopié à la main. Les contrôleurs ne jugent pas l'opportunité du contenu : les Jetons de Priorité (scénario 30a) ou le Jugement Majoritaire (scénario 30b) des membres de la communauté la diront. Comme pour tout avis de membres tirés au sort, la décision se prend à la majorité des avis exprimés : seul le refus exige une majorité simple, et le doute profite à la publication. Dans les spécifications de 2011, un refus arrêtait définitivement la proposition et dissolvait le groupe ; le retour au groupe retenu ici est plus clément, et l'analyse en précise désormais les paramètres : la nouvelle itération reprend ceux choisis lors du vote qui a abouti à la tentative de publication.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].