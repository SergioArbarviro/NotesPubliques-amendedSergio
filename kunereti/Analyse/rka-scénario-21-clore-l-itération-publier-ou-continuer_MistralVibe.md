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
resume: 'Scénario de fin d''itération : les amendements sont dépouillés et la nouvelle version du contenu (Problème ou Proposition d''Action) est produite (scénarios 19 et 20) ; le groupe vote, à la majorité simple, la publication, qui soumet le contenu à la priorisation (Problème, scénario 30a) ou au jugement (Proposition d''Action, scénario 30b) de toute la communauté, ou la poursuite du travail par un nouveau tour d''amendements, la poursuite étant retenue par défaut en cas d''égalité des voix ; dans le même scrutin, il vote au jugement majoritaire la durée de l''itération suivante et, à la majorité simple, son mode de travail (wiki ou avec amendements, le mode avec amendements étant retenu par défaut en cas d''égalité), paramètres qui serviront que le groupe poursuive ou qu''un refus du contrôle de conformité le ramène au travail ; à la publication, le contenu est d''abord soumis au contrôle de conformité (scénario 47) : rejeté, le groupe reprend le travail avec ces paramètres ; validé, les participants s''attribuent mutuellement des notes de comportement coopératif (scénario 45), le groupe est clos et le nombre de groupes de travail de chaque participant est diminué de un.'
schema_version: 1
uid: 01M9ZQ4XN8KTPB6C2VHD5JRGW7
date_creation: 2026-12-06
langue: fr
date_modification: 2026-12-11
metadata_verifiees: false
---

# **Clore l'itération : publier ou continuer**

## Résumé

Les amendements sont dépouillés et la nouvelle version du contenu est produite (scénarios 19 et 20). Le groupe vote sur trois éléments : publier le contenu, et donc le soumettre à la priorisation (pour un Problème) ou au jugement (pour une Proposition d'Action) à toute la communauté, ou continuer le travail par un nouveau tour d'amendements, à la majorité simple, la poursuite étant retenue par défaut en cas d'égalité des voix ; la durée de l'itération suivante, votée au jugement majoritaire entre plusieurs options possibles ; et son mode de travail (wiki ou avec amendements), voté à la majorité simple, le mode avec amendements étant retenu par défaut en cas d'égalité, ces deux derniers votes étant tenus même en cas de publication. \[Au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], ces votes sont clos. Si le groupe continue, une nouvelle itération de modification du texte commence. S'il publie, le contenu est d'abord soumis au contrôle de conformité (scénario 47) : rejeté, le groupe reprend le travail dans une nouvelle itération reprenant les paramètres votés ; validé, les participants s'attribuent mutuellement des notes de comportement coopératif (scénario 45), le groupe de travail est clos et le nombre de groupes de travail de chaque participant est diminué de un.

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
   - à la majorité simple des suffrages exprimés : publier le contenu, et donc le soumettre à la priorisation (pour un Problème) ou au jugement (pour une Proposition d'Action) à toute la communauté, ou continuer le travail par un nouveau tour d'amendements, la poursuite étant retenue par défaut en cas d'égalité des voix ;
   - au jugement majoritaire entre plusieurs options possibles : la durée de l'itération suivante ;
   - à la majorité simple des suffrages exprimés : le mode de travail (wiki ou avec amendements) de cette itération suivante, le mode avec amendements étant retenu par défaut en cas d'égalité.

   Les deux derniers votes sont tenus même si le groupe vote la publication : ils fournissent les paramètres de l'itération qui suivra si le contrôle de conformité rejette le contenu.
3. \[Au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], ces votes sont clos.
4. Si le groupe vote pour la poursuite du travail, une nouvelle itération de modification du texte commence ; la durée et le mode votés sont inscrits dans la notice du dépôt du groupe, qui porte toujours ceux de l'itération en cours.
5. Si le groupe vote en faveur de la publication, le contenu est soumis au contrôle de conformité (scénario 47) :
   - si le contrôle rejette le contenu, le groupe de travail continue avec une nouvelle itération reprenant la durée et le mode de travail votés en même temps que la publication ;
   - si le contrôle valide le contenu, les participants s'attribuent mutuellement des notes de comportement coopératif (scénario 45), le groupe de travail est clos, et le nombre de groupes de travail de chaque participant est diminué de un, ce qui lui libère de la capacité pour participer à un nouveau groupe de travail s'il avait atteint son nombre maximal.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant P as Participants
    participant A as Application reteKuneAgi
    participant G as Dépôt du groupe
    participant C as Dépôt de communauté
    G-->>P: Trois votes de fin d'itération, sur la version désignée par son empreinte (scénario 16)
    P->>G: Publier ou continuer à la majorité simple, poursuivre par défaut si égalité
    P->>G: Durée au jugement majoritaire, mode à la majorité simple, tenus même si le groupe publie
    A->>G: Clôture des votes (durée fixée par la charte)
    alt Continuer
        G->>G: Nouvelle itération, durée et mode inscrits dans la notice
        G-->>P: Reprise de la modification du texte
    else Publier
        G->>G: Contrôle de conformité du contenu (scénario 47)
        alt Rejeté
            G-->>P: Nouvelle itération, avec la durée et le mode votés
        else Validé
            G->>G: Notes de comportement coopératif mutuelles (scénario 45)
            G->>P: Groupe de travail clos, compte de groupes de travail diminué de un
            G->>C: Contenu publié à toute la communauté
            C-->>P: Soumis à la priorisation (30a) ou au jugement (30b)
        end
    end
```

Ce diagramme illustre le *timeboxing* repris des méthodes agiles : les cycles courts évitent l'enlisement, et ce sont les participants, non l'outil, qui règlent le rythme et la méthode ; les deux derniers votes sont tenus quel que soit le choix du groupe, car ils règlent d'avance l'itération suivante, que le groupe poursuive de lui-même ou qu'un refus du contrôle de conformité le ramène au travail (scénario 47). Le vote de publication et le vote du mode de travail sont tranchés à la majorité simple des suffrages exprimés : chaque décision se joue entre deux termes d'alternative seulement, et la moindre majorité suffit à trancher ; en cas d'égalité des voix, la poursuite du travail est retenue par défaut pour le premier, et le mode avec amendements pour le second. La durée de l'itération suivante, elle, est tranchée au jugement majoritaire, comme les amendements (scénario 19), parce que plusieurs options sont possibles : la mention médiane la plus haute l'emporte. La publication est la porte de sortie du travail en groupe, mais elle ne s'ouvre qu'après le contrôle de conformité (scénario 47) : tant que celui-ci ne l'a pas validé, le groupe n'est pas clos et le contenu n'est pas soumis ; s'il le rejette, le groupe reprend le travail avec les paramètres votés. Validé, le contenu est soumis à toute la communauté, à la priorisation pour un Problème (scénario 30a) ou au jugement pour une Proposition d'Action (scénario 30b), et nul autre chemin ne mène à ce jugement. La validation referme aussi le groupe : les participants s'attribuent mutuellement des notes de comportement coopératif (scénario 45), qui gardent trace de la coopération au terme du travail commun ; et le compte de groupes de travail de chaque participant, diminué de un, lui rend de la capacité : les places sont rares (cinq groupes par membre au plus), et la clôture d'un groupe en libère. La version soumise à ces votes est désignée par son empreinte (scénario 16) : le groupe vote sur un texte précis, qu'il soit publié tel quel ou repris pour un nouveau tour.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].
