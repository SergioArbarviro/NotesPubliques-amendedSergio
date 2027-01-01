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
titre: rKA Scénario 47 Contrôler la conformité d'un contenu avant sa soumission
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Le groupe a voté la publication de son contenu (Problème ou Proposition d''Action). Avant la diffusion à toute la communauté, des contrôleurs tirés au sort vérifient qu''il respecte les principes de la communauté et cite les textes repris. Ils ne jugent pas l''opportunité : les Jetons de Priorité ou le Jugement Majoritaire la diront. Le silence vaut accord, un refus doit être motivé ; l''ensemble du contrôle est enregistré dans le dépôt de la communauté si le contenu est accepté, dans le dépôt du groupe s''il est refusé. Les avis acceptés ont des reçus signés et un journal, avec contrôle de complétude et correction des omissions prouvées après décision, en réexaminant les effets et votes dépendants.'
schema_version: 1
uid: 01M9ZHD6K9P3R8T5W2X7Y4B1CE
date_creation: 2026-12-11
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Contrôler la conformité d'un contenu avant sa soumission**

## Résumé

Le groupe de travail a voté la publication de son contenu, Problème ou Proposition d'Action (scénario 21). Avant qu'il soit soumis au soutien de tous, des membres tirés au sort contrôlent deux choses : qu'il respecte les principes de la communauté, et qu'il cite les textes dont il reprend des passages. Ils ne jugent pas l'opportunité du contenu : cela, ce sont les Jetons de Priorité (pour les Problèmes) ou le Jugement Majoritaire (pour les Propositions d'Action) des membres de la communauté qui le diront. S'ils ne disent rien ou si les avis négatifs ne représentent pas une majorité simple des avis exprimés \[au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], le contenu est publié : l'ensemble du contrôle est alors enregistré dans le dépôt de la communauté, à qui il justifie la soumission légitime du contenu. Un refus doit citer le passage en cause et la règle enfreinte ; en cas de refus, l'ensemble est enregistré dans le dépôt du groupe, et le groupe reprend son travail dans une nouvelle itération.

Chaque avis accepté est journalisé puis donne lieu à un reçu signé `rKA-recu-acte-v1`, selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. Avant la décision, le Vérificateur rapproche reçus, journal `rKA-journal-scrutin-v1` et liste des avis retenus. Une omission prouvée après acceptation ou refus est corrigée par un nouveau dossier qui supplée l'ancien ; la publication, le retour en itération, la clôture du groupe et les calculs des scénarios 21, 30a et 30b sont réexaminés, avec nouveau vote si une entrée a changé et effets idempotents ou compensés une seule fois. Une allégation sans preuve ne change pas automatiquement la décision.

## Acteurs en jeu

- **Les contrôleurs de conformité** : membres tirés au sort parmi la communauté, hors des participants du groupe.
- **Les participants du groupe** : ont voté la publication du contenu.
- **Application reteKuneAgi** : tire au sort les contrôleurs, prépare le contrôle des reprises, publie le contenu accepté dans le dépôt de la communauté.
- **Dépôt du groupe** : porte le contenu, le rapport des reprises et les avis signés ; en cas de refus, la décision de refus y est enregistrée.
- **Dépôt de la communauté** : en cas d'acceptation, porte le contenu publié, le rapport des reprises, les avis signés et la décision de conformité, qui justifient la soumission légitime du contenu à la priorisation ou au Jugement Majoritaire.

## Prérequis

- Le groupe a voté la publication de son contenu (scénario 21).
- La charte énonce les principes de la communauté et fixe le nombre de contrôleurs (3 par défaut) et le délai pour voter (10 jours par défaut), le silence valant accord (valeurs du glossaire métier).

## Étapes du scénario

1. Le vote de publication ouvre le contrôle : le contenu n'est pas encore visible de toute la communauté.
2. Les contrôleurs sont tirés au sort parmi les membres de la communauté, hors des participants du groupe.
3. L'application compare le texte aux contenus publiés et à l'historique du dépôt : elle signale les passages repris d'ailleurs et vérifie que leur origine est citée. C'est un calcul sur les textes, que chaque application peut refaire ; le rapport qu'il produit ne fait que faciliter le travail des contrôleurs, il ne constitue pas à lui seul une décision de conformité.
4. Chaque contrôleur lit le contenu, les principes de la communauté et le rapport des reprises : il vérifie que le contenu respecte les principes, et que les passages repris d'autres textes sont attribués à leurs sources.
5. Il dépose un avis signé dans le dépôt du groupe. Un avis défavorable doit citer le passage en cause et le principe enfreint, ou le texte repris sans attribution. Chaque avis accepté est ajouté au journal et donne lieu à un reçu signé `rKA-recu-acte-v1` liant le contrôle, l'`acte_id`, la `revision_acte`, l'empreinte de l'avis et l'événement de journal.
6. \[Au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], le Vérificateur rapproche les avis acceptés, les reçus signés, le journal et la liste close avant de recompter les avis exprimés. Le refus a lieu si une majorité simple des avis exprimés est en faveur de ce refus ; dans tous les autres cas (égalité des avis exprimés, y compris si personne ne s'est prononcé, ou majorité simple en faveur de l'acceptation), le contenu est publié.
7. En cas de refus, le contenu, le rapport des reprises, les avis et la décision restent enregistrés dans le dépôt du groupe, qui conserve ainsi la trace de la raison pour laquelle il poursuit son travail alors qu'il avait décidé d'en soumettre le résultat à la communauté. Le contenu revient au groupe avec les motifs : le groupe reprend son travail dans une nouvelle itération, en utilisant pour paramètres de cette itération ceux qui avaient été choisis par le groupe lors du vote qui a abouti à la tentative de publication du contenu (scénario 21).
8. Accepté, le contenu, le rapport des reprises, les avis et la décision sont enregistrés dans le dépôt de la communauté, qui justifie ainsi à ses membres que le contenu est légitimement soumis à leur arbitrage : le contenu est soumis à la priorisation par Jetons de Priorité s'il s'agit d'un Problème (scénario 30a), ou au Jugement Majoritaire s'il s'agit d'une Proposition d'Action (scénario 30b), et le groupe est clos (scénario 21).

9. Après la décision, une réclamation `rKA-reclamation-omission-v1` est jointe au reçu ou à la preuve signée du journal. Si un avis valide reçu dans les temps a été omis, le Vérificateur recalcule la majorité et produit un dossier `rKA-correction-scrutin-v1` qui supplée l'ancien. La publication ou le refus, le retour en itération, la clôture du groupe et les calculs dépendants des scénarios 21, 30a et 30b sont réexaminés ; un nouveau vote est requis si une entrée a changé et les effets déjà produits sont idempotents ou compensés une seule fois. Sans preuve, la décision demeure inchangée automatiquement.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant M as Participants du groupe
    participant G as Dépôt du groupe
    participant A as Application reteKuneAgi
    participant C as Dépôt de la communauté
    participant K as Contrôleurs tirés au sort
    M->>G: Votent la publication du contenu (scénario 21)
    A->>A: Tire au sort les contrôleurs, hors du groupe
    A->>G: Compare le texte, signale les reprises
    G-->>K: Contenu, principes, rapport des reprises
    K->>G: Déposent leurs avis signés
    G-->>K: Reçus signés liant avis, révision et événement de journal
    A->>A: Rapproche avis acceptés, reçus, journal et liste close
    alt Refus à la majorité simple des avis exprimés
        A->>G: Enregistre le refus dans le dépôt du groupe
        G-->>M: Retour au groupe avec les motifs, nouvelle itération (scénario 21)
    else Pas de refus
        A->>C: Enregistre l'ensemble du contrôle, publie le contenu
        C-->>M: Contenu publié, soumis à la priorisation ou au jugement (scénarios 30a et 30b)
    end
    opt Omission prouvée après décision
        K->>A: Réclamation avec reçu ou preuve signée du journal
        A->>A: Recalcule la majorité sur le dossier corrigé
        A->>A: Supplée l'ancienne décision et réexamine les effets dépendants sans doublon
    end
```

## Discussion

C'est le second contrôle par les pairs du parcours d'un contenu : la modération (scénario 41) juge, au dépôt du contenu, le respect des personnes et de la charte ; celui-ci juge, avant la diffusion, le respect des principes et l'attribution des reprises. L'obligation de citer ce qu'on reprend est déjà tenue en partie par l'historique des dépôts : le contrôle porte sur ce qui a été recopié à la main. Les contrôleurs ne jugent ni l'opportunité du contenu, ni sa pertinence par rapport aux besoins de la communauté, ni la qualité de la solution proposée : ces questions relèvent des processus ultérieurs de priorisation (scénario 30a) et de sélection (scénario 30b). Comme pour tout avis de membres tirés au sort, la décision se prend à la majorité des avis exprimés : seul le refus exige une majorité simple, et le doute profite à la publication. L'ensemble du contrôle est enregistré dans le dépôt qui porte la suite du contenu : en cas d'acceptation, dans le dépôt de la communauté, à qui il justifie que le contenu est légitimement soumis à sa priorisation ou à son Jugement Majoritaire, le groupe étant clos (scénario 21) ; en cas de refus, dans le dépôt du groupe, qui poursuit son travail sans interférer avec le reste de la communauté et conserve la trace de la raison de cette poursuite alors qu'il avait décidé d'en soumettre le résultat. Dans les spécifications de 2011, un refus arrêtait définitivement la proposition et dissolvait le groupe ; le retour au groupe retenu ici est plus clément, et l'analyse en précise désormais les paramètres : la nouvelle itération reprend ceux choisis lors du vote qui a abouti à la tentative de publication.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].