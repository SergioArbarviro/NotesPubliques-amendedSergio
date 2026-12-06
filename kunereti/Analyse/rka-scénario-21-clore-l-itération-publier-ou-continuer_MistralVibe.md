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
titre: 'rKA Scénario 21 : Clore l''itération : publier ou continuer'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario de fin d''itération : les amendements sont dépouillés et la nouvelle version du contenu (Problème ou Proposition d''Action) est produite (scénarios 19 et 20) ; le groupe vote, à la majorité simple, la publication, qui soumet le contenu à la priorisation (Problème, scénario 30a) ou au jugement (Proposition d''Action, scénario 30b) de toute la communauté, ou la poursuite du travail par un nouveau tour d''amendements, la poursuite étant retenue par défaut en cas d''égalité des voix ; s''il continue, il vote au jugement majoritaire la durée de l''itération suivante et, à la majorité simple, son mode de travail (wiki ou avec amendements, le mode avec amendements étant retenu par défaut en cas d''égalité) ; à la publication, les participants s''attribuent mutuellement des notes de comportement coopératif (scénario 45), le contenu est soumis au contrôle de conformité (scénario 47) et le nombre de groupes de travail de chaque participant est diminué de un.'
schema_version: 1
uid: 01M9ZQ4XN8KTPB6C2VHD5JRGW7
date_creation: 2026-12-06
langue: fr
date_modification: 2026-12-06
metadata_verifiees: false
---

# **Clore l'itération : publier ou continuer**

## Résumé

Les amendements sont dépouillés et la nouvelle version du contenu est produite (scénarios 19 et 20). Le groupe vote sur trois éléments : publier le contenu, et donc le soumettre à la priorisation (pour un Problème) ou au jugement (pour une Proposition d'Action) à toute la communauté, ou continuer le travail par un nouveau tour d'amendements, à la majorité simple, la poursuite étant retenue par défaut en cas d'égalité des voix ; et, seulement s'il continue, la durée de l'itération suivante, votée au jugement majoritaire entre plusieurs options possibles, puis son mode de travail (wiki ou avec amendements), voté à la majorité simple, le mode avec amendements étant retenu par défaut en cas d'égalité. \[Au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], ces votes sont clos. Si le groupe continue, une nouvelle itération de modification du texte commence. S'il publie, les participants s'attribuent mutuellement des notes de comportement coopératif (scénario 45), le contenu est soumis au contrôle de conformité (scénario 47) et le nombre de groupes de travail de chaque participant est diminué de un.

## Acteurs en jeu

- **Les participants** du groupe de travail.
- **Application reteKuneAgi** : conduit les votes et produit les résultats.
- **Dépôt du groupe** : porte le contenu en cours de modification.
- **Dépôt de communauté** : reçoit le contenu publié, soumis à toute la communauté.

## Prérequis

- Un groupe de travail actif (scénario 14b) a travaillé une itération sur son contenu, en mode wiki ou avec amendements.
- Les amendements soumis ont été votés au jugement majoritaire (scénario 19) et le scrutin dépouillé : la nouvelle version est produite (scénario 20).
- La version du contenu visée par le vote de publication est désignée par son empreinte (scénario 16).

## Étapes du scénario

1. Les amendements sont dépouillés et la nouvelle version du contenu est produite (scénarios 19 et 20).
2. Le groupe vote sur trois éléments, la version du contenu visée par la publication étant désignée par son empreinte (scénario 16) :
   - à la majorité simple : publier le contenu, et donc le soumettre à la priorisation (pour un Problème) ou au jugement (pour une Proposition d'Action) à toute la communauté, ou continuer le travail par un nouveau tour d'amendements, la poursuite étant retenue par défaut en cas d'égalité des voix ;
   - si le choix est fait de continuer, au jugement majoritaire entre plusieurs options possibles : la durée de l'itération suivante ;
   - si le choix est fait de continuer, à la majorité simple : le mode de travail (wiki ou avec amendements) de cette itération suivante, le mode avec amendements étant retenu par défaut en cas d'égalité.
3. \[Au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], ces votes sont clos.
4. Si le groupe vote pour la poursuite du travail, une nouvelle itération de modification du texte commence ; la durée et le mode votés sont inscrits dans la notice du dépôt du groupe, qui porte toujours ceux de l'itération en cours.
5. Si le groupe vote en faveur de la publication du contenu : les participants s'attribuent mutuellement des notes de comportement coopératif (scénario 45) ; le contenu est soumis au contrôle de conformité (scénario 47) ; et le nombre de groupes de travail de chaque participant est diminué de un, ce qui lui libère de la capacité pour participer à un nouveau groupe de travail s'il avait atteint son nombre maximal.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant P as Participants
    participant A as Application reteKuneAgi
    participant G as Dépôt du groupe
    participant C as Dépôt de communauté
    G-->>P: Trois votes de fin d'itération, sur la version désignée par son empreinte (scénario 16)
    P->>G: Publier ou continuer à la majorité simple, poursuivre par défaut si égalité
    P->>G: Si continuer, durée au jugement majoritaire, mode à la majorité simple
    A->>G: Clôture des votes (durée fixée par la charte)
    alt Continuer
        G->>G: Nouvelle itération, durée et mode inscrits dans la notice
        G-->>P: Reprise de la modification du texte
    else Publier
        G->>G: Notes de comportement coopératif mutuelles (scénario 45)
        G->>C: Contrôle de conformité (scénario 47) du contenu publié
        G->>P: Compte des groupes de travail diminué de un
        C-->>P: Contenu soumis à la priorisation (30a) ou au jugement (30b)
    end
```

Ce diagramme illustre le *timeboxing* repris des méthodes agiles : les cycles courts évitent l'enlisement, et ce sont les participants, non l'outil, qui règlent le rythme et la méthode ; les deux derniers votes n'ont d'objet que si le groupe choisit de continuer, et le choix de publier les rend sans objet. Le vote de publication et le vote du mode de travail sont tranchés à la majorité simple des suffrages exprimés : chaque décision se joue entre deux termes d'alternative seulement, et la moindre majorité suffit à trancher ; en cas d'égalité des voix, la poursuite du travail est retenue par défaut pour le premier, et le mode avec amendements pour le second. La durée de l'itération suivante, elle, est tranchée au jugement majoritaire, comme les amendements (scénario 19), parce que plusieurs options sont possibles : la mention médiane la plus haute l'emporte. La publication est la porte de sortie du travail en groupe : elle soumet le contenu à toute la communauté, à la priorisation pour un Problème (scénario 30a) ou au jugement pour une Proposition d'Action (scénario 30b), et nul autre chemin ne mène à ce jugement. Elle referme aussi le groupe : les participants s'attribuent mutuellement des notes de comportement coopératif (scénario 45), qui gardent trace de la coopération au terme du travail commun ; le contenu passe le contrôle de conformité (scénario 47) ; et le compte de groupes de travail de chaque participant, diminué de un, lui rend de la capacité : les places sont rares (cinq groupes par membre au plus), et la clôture d'un groupe en libère. La version soumise à ces votes est désignée par son empreinte (scénario 16) : le groupe vote sur un texte précis, qu'il soit publié tel quel ou repris pour un nouveau tour.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].