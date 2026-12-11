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
resume: 'Chloé signale un message insultant, si elle n''a pas épuisé le nombre maximal de signalements fixé par la charte sur une période glissante. Pas de modérateur attitré : un jury tiré au sort parmi les membres vote pour maintenir ou masquer. Masquer n''est pas effacer : le message reste dans l''historique. Le silence maintient le message publié, un masquage doit être motivé.'
schema_version: 1
uid: 01M9ZHE7K2P4R9T6W3X8Y5B2DE
date_creation: 2026-12-11
langue: fr
date_modification: 2026-12-11
metadata_verifiees: false
---

# **Signaler un contenu et le faire juger**

## Résumé

Chloé lit dans un fil un message insultant. Si le nombre de signalements faits par Chloé au cours des derniers 7 jours est inférieur au nombre maximal fixé par la charte, elle le signale. Il n'y a pas de modérateur attitré : un jury est tiré au sort parmi les membres et vote sur la décision de maintenir le message ou de le masquer. Masquer n'est pas effacer : le message n'est plus affiché, mais il reste dans l'historique. \[Au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], le silence des jurés maintient le message publié. Une décision de masquage doit citer le passage en cause et la règle enfreinte.

## Acteurs en jeu

- **Chloé** : la membre qui signale. L'**agent veilleur de modération** peut aussi signaler ; il ne peut jamais masquer.
- **Le jury** : des membres tirés au sort parmi les membres de la communauté.
- **L'auteur du message** signalé.
- **Application reteKuneAgi** : publie le signalement, tire au sort le jury, applique la décision.
- **Dépôt** : celui, de communauté ou de groupe, où se trouve le message.

## Prérequis

- La charte définit les motifs de signalement, la taille du jury et la durée de son examen.
- La charte fixe le nombre maximal de signalements qu'un membre peut faire sur une période glissante de 7 jours (7 par défaut, valeur du glossaire métier) : ce plafond empêche qu'un membre sature les jurys de signalements.
- Une graine publique est disponible pour le tirage au sort vérifiable.

## Étapes du scénario

1. Chloé veut signaler le message et indique le motif : si elle a déjà atteint son plafond de signalements des 7 derniers jours, l'application ne lui en propose pas d'autre.
2. L'application publie le signalement : un message signé qui cite le message visé et porte le motif, transmis tel quel au jury. Le message reste affiché, marqué comme signalé.
3. Le jury est tiré au sort de façon vérifiable, à partir d'une graine publique, en écartant l'auteur du message et la personne qui signale.
4. Les jurés en sont informés à leur synchronisation, et avertis avant l'échéance. Chacun lit le message, son contexte, le motif et la charte.
5. Chaque juré dépose un avis signé : maintenir ou masquer.
6. \[Au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], le message est masqué si la majorité simple des avis exprimés le demande ; il est maintenu sinon, y compris si aucun juré ne s'est prononcé. Une décision de masquage doit citer le passage en cause et la règle enfreinte.
7. Si le jury masque : les applications n'affichent plus le texte, mais « Message masqué par décision d'un jury », avec le lien vers la décision. L'auteur, la personne qui a signalé et les jurés sont informés du résultat. Masquer n'est pas effacer : le message reste dans l'historique.
8. Un message maintenu ne peut pas être signalé de nouveau avant la durée de validité d'une décision fixée par la charte, sauf s'il a été modifié. L'auteur d'un message masqué peut demander un second jury, si la charte le prévoit.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Ch as Chloé
    participant A as Application reteKuneAgi
    participant R as Dépôt
    participant J as Jury tiré au sort
    Ch->>A: Signale le message, donne le motif
    A->>R: Publie le signalement, message signé qui cite le message visé
    A->>A: Tire au sort le jury (graine publique)
    R-->>J: Jurés informés à leur synchronisation
    J->>R: Lisent le message, le motif et la charte
    J->>R: Déposent leurs avis signés
    alt Majorité simple des avis exprimés pour masquer
        R->>R: Message masqué, conservé dans l'historique
    else Autres cas, dont le silence
        R->>R: Message maintenu publié
    end
    R-->>Ch: Décision du jury
```

## Discussion

C'est la modération après coup, à ne pas confondre avec la relecture avant publication (scénario 41) : le signalement intervient quand le contenu est déjà affiché, et n'importe quel membre peut le déclencher. Il n'y a pas de modérateur attitré : le jury est tiré au sort de façon vérifiable, comme tous les tirages au sort de reteKuneAgi, et l'agent veilleur de modération peut signaler, jamais masquer. Le plafond de signalements par période glissante protège le système : sans lui, un membre en colère pourrait mobiliser des jurys sans fin. La décision se prend à la majorité simple des avis exprimés : seul le masquage l'exige, et le doute profite au maintien du message, y compris en cas d'égalité ou de silence des jurés. Enfin, la limite est à dire clairement : un historique signé et copié ne s'efface pas (scénario 38a) ; masquer n'est pas effacer, le message reste dans l'historique.

Cas d'utilisation : « Discuter ». Retour à l'analyse : [[rKA Analyse]].