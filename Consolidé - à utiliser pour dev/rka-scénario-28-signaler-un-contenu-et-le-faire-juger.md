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
titre: rKA Scénario 28 Signaler un contenu et le faire juger
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Chloé signale un contenu insultant (message, Problème ou Proposition d''Action), si elle n''a pas épuisé le nombre maximal de signalements fixé par la charte sur une période glissante. Pas de modérateur attitré : un jury tiré au sort parmi les membres vote pour maintenir ou masquer. Masquer n''est pas effacer : le contenu reste dans l''historique. Le silence maintient le contenu publié, un masquage doit être motivé. Les avis acceptés ont des reçus signés et un journal en ajout seul, avec contrôle de complétude et correction déterministe des omissions prouvées sans convoquer automatiquement le jury.'
schema_version: 1
uid: 01M9ZHE7K2P4R9T6W3X8Y5B2DE
date_creation: 2026-12-11
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Signaler un contenu et le faire juger**

## Résumé

Chloé lit dans un fil un message insultant. Si le nombre de signalements faits par Chloé au cours des derniers 7 jours est inférieur au nombre maximal fixé par la charte, elle le signale. La procédure vaut pour tout contenu : un message dans un fil de discussion, un Problème, une Proposition d'Action. Il n'y a pas de modérateur attitré : un jury est tiré au sort parmi les membres et vote sur la décision de maintenir le contenu ou de le masquer. Masquer n'est pas effacer : le contenu n'est plus affiché, mais il reste dans l'historique. \[Au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], le silence des jurés maintient le contenu publié. Une décision de masquage doit citer le passage en cause et la règle enfreinte.

Chaque avis accepté est journalisé puis donne lieu à un reçu signé `rKA-recu-acte-v1`, selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. Le Vérificateur rapproche reçus, journal `rKA-journal-scrutin-v1` et liste des avis retenus avant de calculer la majorité. Une omission prouvée est corrigée par un nouvel enregistrement qui supplée l'ancien et compense les effets sans doublon. Le jury conserve son rôle dans le signalement, mais n'est pas convoqué automatiquement pour trancher un recalcul déterministe ; une allégation sans preuve ne change pas la décision.

## Acteurs en jeu

- **Chloé** : la membre qui signale. L'**agent veilleur de modération** peut aussi signaler ; il ne peut jamais masquer.
- **Le jury** : des membres tirés au sort parmi les membres de la communauté.
- **L'auteur du contenu** signalé : membre dans le cas d'un message, groupe dans le cas d'un Problème ou d'une Proposition d'Action.
- **Application reteKuneAgi** : publie le signalement, tire au sort le jury, applique la décision.
- **Dépôt** : celui, de communauté ou de groupe, où se trouve le contenu.

## Prérequis

- La charte définit les motifs de signalement, la taille du jury, la durée de son examen et la durée de validité d'une décision, pendant laquelle un nouveau signalement du même contenu n'est pas recevable.
- La charte fixe le nombre maximal de signalements qu'un membre peut faire sur une période glissante de 7 jours (7 par défaut, valeur du glossaire métier) : ce plafond empêche qu'un membre sature les jurys de signalements.
- Une graine publique est disponible pour le tirage au sort vérifiable.
- Le contenu visé n'a pas déjà fait l'objet d'une décision dont la durée de validité interdit un nouveau signalement.

## Étapes du scénario

1. Chloé veut signaler le contenu et indique le motif : si elle a déjà atteint son plafond de signalements des 7 derniers jours, l'application refuse le signalement et ne lui en propose plus jusqu'à ce que l'un de ses signalements précédents sorte de la fenêtre glissante de 7 jours.
2. L'application publie le signalement : un message signé qui cite le contenu visé et porte le motif, transmis tel quel au jury. Le contenu reste affiché, marqué comme signalé.
3. Le jury est tiré au sort de façon vérifiable, à partir d'une graine publique, en écartant l'auteur du contenu et la personne qui signale.
4. Les jurés en sont informés à leur synchronisation, et avertis avant l'échéance. Chacun lit le contenu, son contexte, le motif et la charte.
5. Chaque juré dépose un avis signé : maintenir ou masquer. Après validation, l'autorité ou la copie réceptrice inscrit l'acceptation dans le journal et délivre un reçu signé `rKA-recu-acte-v1` liant le signalement, l'`acte_id`, la `revision_acte`, l'empreinte de l'avis et l'événement de journal.
6. \[Au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], le Vérificateur rapproche les avis acceptés, les reçus signés, le journal et la liste close avant de recompter les avis exprimés. Le contenu est masqué si la majorité simple des avis exprimés le demande ; il est maintenu sinon, y compris si aucun juré ne s'est prononcé. Une décision de masquage doit citer le passage en cause et la règle enfreinte.
7. Si le jury masque : les applications n'affichent plus le texte, mais « Contenu masqué par décision d'un jury », avec le lien vers la décision. L'auteur, la personne qui a signalé et les jurés sont informés du résultat. L'auteur du contenu (membre dans le cas d'un message, groupe dans le cas d'un Problème ou d'une Proposition d'Action) conserve la visibilité sur son contenu masqué, de façon à pouvoir le republier une fois amendé, s'il le souhaite. Masquer n'est pas effacer : le contenu reste dans l'historique.
8. Un contenu maintenu ne peut pas être signalé de nouveau avant la durée de validité d'une décision fixée par la charte, sauf s'il a été modifié.

9. Après la décision, une réclamation `rKA-reclamation-omission-v1` accompagne le reçu ou la preuve signée du journal. Si un avis valide reçu dans les temps a été omis, le Vérificateur recalcule la majorité et publie une correction `rKA-correction-scrutin-v1` qui supplée la décision antérieure sans effacer son historique. Le masquage, le maintien, les notifications et la durée de validité sont réexaminés avec des effets idempotents ou des compensations journalisées, sans double effet. Sans preuve, la décision demeure inchangée automatiquement ; le jury ne tranche que les litiges non déterministes que la charte lui attribue expressément.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Ch as Chloé
    participant A as Application reteKuneAgi
    participant R as Dépôt
    participant J as Jury tiré au sort
    Ch->>A: Signale le contenu, donne le motif
    A->>A: Vérifie son plafond de signalements des 7 derniers jours
    alt Plafond atteint
        A-->>Ch: Refuse le signalement jusqu'à la sortie de la fenêtre glissante
    else Plafond non atteint
        A->>R: Publie le signalement, message signé qui cite le contenu visé
        A->>A: Tire au sort le jury (graine publique)
        R-->>J: Jurés informés à leur synchronisation
        J->>R: Lisent le contenu, le motif et la charte
        J->>R: Déposent leurs avis signés
        R-->>J: Reçus signés liant avis, révision et événement de journal
        A->>A: Rapproche les avis acceptés, les reçus, le journal et la liste close
        alt Majorité simple des avis exprimés pour masquer
            R->>R: Contenu masqué, conservé dans l'historique
        else Autres cas, dont le silence
            R->>R: Contenu maintenu publié
        end
        opt Omission prouvée après décision
            J->>A: Réclamation avec reçu ou preuve signée du journal
            A->>A: Recalcule la majorité sans convoquer automatiquement le jury
            R->>R: Correction suppléant l'ancienne décision, effets compensés sans doublon
        end
        R-->>Ch: Décision du jury
    end
```

## Discussion

C'est la modération après coup, à ne pas confondre avec la relecture avant publication (scénario 41) : le signalement intervient quand le contenu est déjà affiché, et n'importe quel membre peut le déclencher, sur tout contenu affiché : un message dans un fil de discussion, un Problème, une Proposition d'Action. Il n'y a pas de modérateur attitré : le jury est tiré au sort de façon vérifiable, comme tous les tirages au sort de reteKuneAgi, et l'agent veilleur de modération peut signaler, jamais masquer. Le plafond de signalements par période glissante protège le système : sans lui, un membre en colère pourrait mobiliser des jurys sans fin, et la durée de validité d'une décision empêche qu'un même contenu, inchangé, fasse l'objet de signalements répétés. La décision se prend à la majorité simple des avis exprimés : seul le masquage l'exige, et le doute profite au maintien du contenu, y compris en cas d'égalité ou de silence des jurés. Enfin, la limite est à dire clairement : un historique signé et copié ne s'efface pas (scénario 38a) ; masquer n'est pas effacer, le contenu reste dans l'historique, et son auteur en conserve la visibilité, qui lui permet de le republier une fois amendé.

Cas d'utilisation : « Discuter ». Retour à l'analyse : [[rKA Analyse]].