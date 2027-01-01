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
titre: 'rKA Scénario 41 : Modérer de façon distribuée un contenu avant sa publication'
type: document
themes:
- genie-logiciel
- scenarios
- gouvernance
- securite
- kuneagi
resume: 'Scénario de modération a priori : tout nouveau contenu (Problème ou Proposition d''Action) est soumis à trois membres tirés au sort de façon vérifiable, hors de l''autrice, qui ne jugent que le respect des personnes et de la charte ; approbation tacite à l''échéance, l''égalité profitant aussi à la publication ; refus obligatoirement motivé, puis chiffré aux seuls modérateurs et à l''autrice ; avis publics signés au pseudonyme du modérateur ; transition contrôlée par le vérificateur avant fusion par une autorité ; les avis acceptés ont des reçus signés et un journal, avec contrôle de complétude et correction des omissions prouvées à effets idempotents ou compensés.'
schema_version: 1
uid: 01M9ZEGR40BXSZN92Q9FPS3SH9
date_creation: 2026-12-05
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Modérer de façon distribuée un contenu avant sa publication**

## Résumé

La charte des Tilleuls prévoit que tout nouveau contenu est modéré avant d'être affiché. Le contenu d'Alice, la première version d'un Problème ou d'une Proposition d'Action (scénario 14a), est soumis à trois membres tirés au sort. Ils ne jugent ni le fond, ni la pertinence, ni la qualité, seulement le respect des personnes et de la charte. S'ils ne disent rien \[au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], le contenu est publié. Un refus doit citer le passage en cause et la règle enfreinte.

Chaque avis accepté est journalisé puis donne lieu à un reçu signé `rKA-recu-acte-v1`, selon le §9 de [[rKA Dossiers de calcul et seuils entiers]], avec la visibilité propre au contenu en attente et aux avis. Avant la transition, le Vérificateur rapproche reçus, journal `rKA-journal-scrutin-v1` et liste des avis retenus. Une omission prouvée après publication ou refus donne lieu à un recalcul déterministe et à un nouvel enregistrement qui supplée l'ancien ; les publications, chiffrements, notifications et travaux de groupe dépendants sont réexaminés avec des effets idempotents ou compensés, sans double effet. Une allégation sans preuve ne change pas automatiquement la décision.

## Acteurs en jeu

- **Alice** : l'autrice du contenu (scénario 14a).
- **Trois modérateurs** : membres tirés au sort, hors de l'autrice, qui ne jugent que la forme.
- **Application reteKuneAgi** : calcule le tirage, notifie et publie.
- **Dépôt de communauté** : porte le contenu en attente, les avis signés et la charte.
- **Vérificateur** : les scripts de contrôle, hébergés hors des dépôts, qui contrôlent la légalité de la transition avant qu'une autorité la fusionne.

## Prérequis

- La charte des Tilleuls prévoit que tout nouveau contenu, comme la première version d'un Problème ou d'une Proposition d'Action, est relu avant d'être affiché ; elle fixe le nombre de modérateurs (trois par défaut) et la durée de la modération (quinze jours dans les spécifications de 2011 de KuneAgi, sept jours en 2017).
- Une graine publique imprévisible est disponible pour le tirage, comme au scénario 3b.
- Alice vient de publier la première version de son contenu (scénario 14a) ; il réside dans le dépôt de communauté.

## Étapes du scénario

1. Le contenu d'Alice entre dans le dépôt de communauté à l'état « en attente de modération ». Les applications ne l'affichent qu'à son autrice et aux modérateurs ; il est temporairement laissé en clair dans le dépôt, personne n'étant informé de son existence, ce qui le laisse sans conséquence.
2. Trois modérateurs sont tirés au sort de façon vérifiable, comme au scénario 3b : le rang de chaque membre est l'empreinte de la graine publique et de son identifiant, les premiers sont désignés, hors de l'autrice ; le résultat est le même sur tous les appareils.
3. Les modérateurs sont notifiés à leur prochaine synchronisation ; un rappel leur parvient avant l'échéance \[fixée par la charte et repérée grâce à l'horloge centrale / *pas de solution identifiée pour fixer cette échéance sans horloge*\].
4. Chacun lit le contenu et dépose un avis signé : conforme, ou non conforme. Ils ne jugent ni le fond, ni la pertinence, ni la qualité du contenu, seulement le respect des personnes et de la charte.
5. Un avis « non conforme » n'est accepté que s'il cite le passage en cause et la règle de la charte enfreinte. Chaque avis accepté est ajouté au journal, puis l'autorité ou la copie réceptrice délivre un reçu signé `rKA-recu-acte-v1` liant le contrôle, l'`acte_id`, la `revision_acte`, l'empreinte de l'avis et l'événement de journal.
6. À l'échéance, ou dès que les trois ont répondu : le contenu est refusé si la majorité des avis exprimés est défavorable ; il est publié sinon, y compris si personne ne s'est prononcé ou si les avis favorables et défavorables s'équilibrent : le silence vaut approbation, et l'égalité aussi. Un contenu publié peut alors être pris en charge par un groupe de travail, dont l'ouverture relève du scénario 14b.
7. Le vérificateur contrôle la légalité de la transition, tirage recalculé et avis recomptés, avant qu'une autorité la fusionne dans le dépôt de communauté. Il rapproche aussi les avis acceptés, les reçus signés, la chaîne du journal et la liste close, puis journalise toute omission alléguée selon le §9 de [[rKA Dossiers de calcul et seuils entiers]].
8. Alice est notifiée du résultat et, en cas de refus, des motifs. Les avis sont publics, signés, et portent le pseudonyme de leur modérateur : le tirage au sort étant vérifiable et reproductible par chacun, son résultat est accessible à tous les membres, et l'anonymat de trois membres serait illusoire pour les protéger des pressions.
9. Un contenu refusé reste dans l'historique sans être affiché : il est chiffré à destination des seuls modérateurs et de son autrice. Alice peut ainsi le relire et en publier une nouvelle version, qui sera soumise à une nouvelle modération.

10. Après la transition, une réclamation `rKA-reclamation-omission-v1` est jointe au reçu ou à la preuve signée du journal. Si un avis valide reçu dans les temps a été omis, le Vérificateur recalcule la majorité et produit un dossier `rKA-correction-scrutin-v1` qui supplée l'ancien sans l'effacer. Si le résultat change, la publication ou le refus, le chiffrement, les notifications et les travaux de groupe dépendants sont réexaminés ; une nouvelle modération est requise si une entrée a changé et les effets déjà produits sont idempotents ou compensés une seule fois. Sans preuve, la décision demeure inchangée automatiquement.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Al as Alice
    participant C as Dépôt de communauté
    participant A as Application reteKuneAgi
    participant Mo as Modérateurs tirés au sort
    Al->>C: Publie son contenu (scénario 14a)
    C->>C: État en attente de modération
    A->>A: Tire au sort trois modérateurs (graine publique)
    C-->>Mo: Notification à la synchronisation
    A-->>Mo: Rappel avant l'échéance
    Mo->>C: Déposent leurs avis signés
    C-->>Mo: Reçus signés liant avis, révision et événement de journal
    A->>A: Rapproche avis acceptés, reçus, journal et liste close
    alt Majorité d'avis défavorables
        C->>C: Contenu refusé, chiffré aux modérateurs et à l'autrice
        C-->>Al: Refus et motifs
    else Majorité favorable, silence ou égalité
        C->>C: Contenu affiché à tous
        C-->>Al: Contenu publié, groupe de travail à ouvrir (scénario 14b)
    end
    opt Omission prouvée après transition
        Mo->>A: Réclamation avec reçu ou preuve signée du journal
        A->>A: Recalcule la majorité sur le dossier corrigé
        C->>C: Correction suppléant l'ancienne, effets idempotents ou compensés
    end
```

Ce diagramme montre la modération répartie de KuneAgi, distincte du signalement, qui intervient après coup : un jury tiré au sort peut alors masquer un contenu, qui reste dans l'historique. Le silence vaut ici approbation, alors qu'il vaut refus pour une admission (scénario 3b) : le doute profite à l'expression, pas à l'entrée d'une inconnue. Différence avec KuneReti, où la modération portait sur des contributions au dépôt d'idées : elle porte ici sur les Problèmes et Propositions d'Action, dont la première version publiée par son autrice réside dans le dépôt de communauté (scénario 14a), et la transition est contrôlée par le vérificateur, tirage recalculé et avis recomptés, avant la fusion par une autorité. Trois règles, désormais tranchées, complètent le tableau : les modérateurs ne sont pas anonymes, leurs avis sont signés et portent leur pseudonyme, le tirage au sort étant reproductible par chacun, son résultat est accessible à tous les membres et un anonymat entre trois membres serait illusoire pour les protéger des pressions (différence avec KuneReti) ; l'égalité des avis exprimés ne rejette pas le contenu, il faut une majorité d'avis négatifs pour cela, le silence comme l'équilibre profitant à la publication ; et le contenu en attente est temporairement laissé en clair dans le dépôt de communauté, personne n'étant informé de son existence, c'est seulement le contenu refusé qui est chiffré, à destination des seuls modérateurs et de son autrice.

Cas d'utilisation : « Recueillir les contributions et tenir les idées ». Retour à l'analyse : [[rKA Analyse]].