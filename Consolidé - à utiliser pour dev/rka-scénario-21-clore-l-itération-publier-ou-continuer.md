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
resume: 'Scénario de fin d''itération : en mode wiki, la période de modification est écoulée et la dernière version du contenu (Problème ou Proposition d''Action) est figée et signée (scénario 16) ; en mode avec amendements, le scrutin est dépouillé et la nouvelle version est produite et figée (scénarios 19 et 20) ; avant les votes, l''application affiche le texte complet à publier, fusionné en mode avec amendements, sans afficher le diff ni l''empreinte ; le groupe vote simultanément sur trois éléments : à la majorité simple, la publication, qui soumet le contenu à la priorisation (Problème, scénario 30a) ou au jugement (Proposition d''Action, scénario 30b) de toute la communauté, ou la poursuite du travail par un nouveau tour d''amendements, la poursuite étant retenue par défaut en cas d''égalité des voix ; au jugement majoritaire, les durées de l''itération suivante (durée de la période de modification et durée du vote, choisies conjointement entre plusieurs options combinant ces deux valeurs, dont la liste par défaut est donnée dans le Glossaire métier), avec application de la règle R si certains participants n''ont pas jugé toutes les paires et conservation de la paire courante de l''itération qui se termine, figée par empreinte à l''ouverture des votes, en cas d''égalité parfaite et, distinctement, en l''absence de toute voix sur les durées ; à la majorité simple, son mode de travail (wiki ou avec amendements, le mode avec amendements étant retenu par défaut en cas d''égalité) ; aucun résultat n''est publié avant la clôture et le dépouillement des trois scrutins ; ces deux derniers votes sont tenus même en cas de publication et fournissent les paramètres qui serviront que le groupe poursuive ou qu''un refus du contrôle de conformité le ramène au travail ; à la publication, le contenu est d''abord soumis au contrôle de conformité (scénario 47) : rejeté, le groupe reprend le travail avec ces paramètres ; validé, les participants s''attribuent mutuellement des notes de comportement coopératif (scénario 45), le groupe est clos et le nombre de groupes de travail de chaque participant est diminué de un. Les trois votes figent la charte et les participants par empreinte et déclarent leurs assiettes ; leurs bulletins acceptés ont des reçus signés et des journaux distincts, avec contrôle de complétude, publication simultanée et correction après publication à effets idempotents ou compensés.'
schema_version: 1
uid: 01M9ZQ4XN8KTPB6C2VHD5JRGW7
date_creation: 2026-12-06
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Clore l'itération : publier ou continuer**

## Résumé

Dans le cas d'un travail en mode wiki, la période de modification est écoulée et la dernière version du contenu est figée et signée (scénario 16). Dans le cas d'un travail en mode avec amendements, le scrutin sur les amendements est dépouillé et la nouvelle version est produite et figée (scénarios 19 et 20). Avant l'ouverture des votes, l'application affiche à chaque participant le texte complet à publier, fusionné en mode avec amendements, sans afficher le diff ni l'empreinte. Le groupe vote simultanément sur trois éléments : publier le contenu, et donc le soumettre à la priorisation (pour un Problème) ou au jugement (pour une Proposition d'Action) à toute la communauté, ou continuer le travail par un nouveau tour d'amendements, à la majorité simple, la poursuite étant retenue par défaut en cas d'égalité des voix ; les durées de l'itération suivante, durée de la période de modification et durée du vote, votées au jugement majoritaire entre plusieurs options combinant ces deux valeurs (liste par défaut donnée dans le Glossaire métier) ; et son mode de travail (wiki ou avec amendements), voté à la majorité simple, le mode avec amendements étant retenu par défaut en cas d'égalité ; aucun résultat n'est connu avant la clôture et le dépouillement des trois scrutins, les résultats étant communiqués simultanément ; et ces deux derniers votes sont tenus même en cas de publication. \[Au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], ces votes sont clos. Si le groupe continue, une nouvelle itération de modification du texte commence. S'il publie, le contenu est d'abord soumis au contrôle de conformité (scénario 47) : rejeté, le groupe reprend le travail dans une nouvelle itération reprenant les paramètres votés ; validé, les participants s'attribuent mutuellement des notes de comportement coopératif (scénario 45), le groupe de travail est clos et le nombre de groupes de travail de chaque participant est diminué de un.

L'ouverture des trois votes fige par empreinte la charte applicable, la même liste des participants et la paire courante de durées inscrite dans la notice du groupe pour l'itération qui se termine, selon [[rKA Dossiers de calcul et seuils entiers]]. Chaque résultat référence son dossier de calcul. Pour les deux votes à la majorité simple, le seuil est la fraction stricte `1/2` des suffrages exprimés : `2 × X > M`, avec `X` voix pour l'option retenue et application de la règle de départage en cas d'égalité. Le vote sur les durées applique le classement majoritaire défini dans [[rKA Jugement majoritaire : algorithme et vecteurs de test]]. Si certains participants du groupe n'ont pas porté de jugement sur les paires de durées, la règle R s'applique selon [[rKA Dossiers de calcul et seuils entiers]]. En cas d'égalité parfaite entre des paires ayant reçu des voix, la paire courante est conservée. Si aucune voix n'est exprimée sur les durées, la paire courante est également conservée par défaut. Ces deux cas restent distincts. Ces votes n'ajoutent pas de quorum de participation.

Chacun des trois votes possède un `calcul_id` distinct et suit le §9 de [[rKA Dossiers de calcul et seuils entiers]] : toute acceptation est journalisée et donne lieu à un reçu signé `rKA-recu-acte-v1`. Avant la publication simultanée, le Vérificateur rapproche les trois journaux, les reçus et les listes de clôture. Une correction prouvée après publication supplée le dossier concerné sans l'effacer, déclenche le réexamen des deux autres votes et de leurs effets, et ne modifie le résultat que selon les règles figées. Les publications corrigées restent simultanées et les effets sont idempotents ou compensés une seule fois.

## Acteurs en jeu

- **Les participants** du groupe de travail.
- **Application reteKuneAgi** : affiche le texte complet à publier avant les votes, conduit les votes et produit les résultats.
- **Dépôt du groupe** : porte le contenu en cours de modification.
- **Dépôt de communauté** : reçoit le contenu publié, soumis à toute la communauté.

## Prérequis

- Un groupe de travail actif (scénario 14b) a travaillé une itération sur son contenu, en mode wiki ou avec amendements.
- L'itération est échue : en mode wiki, la période de modification s'est écoulée et la dernière version est figée et signée (scénario 16) ; en mode avec amendements, les amendements soumis ont été votés au jugement majoritaire (scénario 19) et le scrutin dépouillé, la nouvelle version est produite (scénario 20).
- La version du contenu visée par le vote de publication est désignée techniquement par son empreinte (scénario 16) et son texte complet est disponible pour être affiché avant le vote.

## Étapes du scénario

1. L'itération est échue : en mode wiki, la dernière version du contenu est figée et signée (scénario 16) ; en mode avec amendements, le scrutin est dépouillé et la nouvelle version du contenu est produite et figée (scénarios 19 et 20).
2. Avant l'ouverture des votes, l'application affiche à chaque participant le texte complet à publier, fusionné en mode avec amendements, sans afficher le diff ni l'empreinte.
3. Le groupe vote simultanément sur trois éléments, sur le texte complet affiché à l'étape 2 :
   - à la majorité simple des suffrages exprimés : publier le contenu, et donc le soumettre à la priorisation (pour un Problème) ou au jugement (pour une Proposition d'Action) à toute la communauté, ou continuer le travail par un nouveau tour d'amendements, la poursuite étant retenue par défaut en cas d'égalité des voix ;
   - au jugement majoritaire : les durées de l'itération suivante, durée de la période de modification et durée du vote, choisies conjointement entre plusieurs options combinant ces deux valeurs, dont la liste par défaut est donnée dans le Glossaire métier. Un participant peut ne pas porter de jugement sur toutes les paires ;
   - à la majorité simple des suffrages exprimés : le mode de travail (wiki ou avec amendements) de cette itération suivante, le mode avec amendements étant retenu par défaut en cas d'égalité.

   Les deux derniers votes sont tenus même si le groupe vote la publication : ils fournissent les paramètres de l'itération qui suivra si le contrôle de conformité rejette le contenu. Chaque bulletin ou remplacement accepté dans l'un des trois votes est inscrit dans le journal de son `calcul_id` et donne lieu à un reçu signé `rKA-recu-acte-v1`, sans publier de résultat avant la clôture.
4. \[Au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], ces votes sont clos, puis dépouillés : le Vérificateur contrôle d'abord les signatures, les révisions courantes et la correspondance entre les reçus, les trois journaux et les listes de clôture. Le résultat de chacun n'est publié qu'à cet instant, les trois résultats étant communiqués simultanément, si bien que personne ne connaît le résultat du vote sur la publication avant d'avoir voté sur les durées et sur le mode. Le dépouillement des durées applique [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et, si certains participants du groupe n'ont pas porté de jugement sur les paires de durées, la règle R définie dans [[rKA Dossiers de calcul et seuils entiers]]. Deux branches distinctes conservent la paire courante : l'égalité parfaite entre des paires ayant reçu des voix et l'absence de toute voix exprimée sur les durées. La paire courante est celle inscrite dans la notice du groupe pour l'itération qui se termine, figée par empreinte à l'ouverture des votes.
5. Si le groupe vote pour la poursuite du travail, une nouvelle itération de modification du texte commence ; les durées retenues et le mode voté sont inscrits dans la notice du dépôt du groupe, qui porte toujours ceux de l'itération en cours.
6. Si le groupe vote en faveur de la publication, le contenu est soumis au contrôle de conformité (scénario 47) :
   - si le contrôle rejette le contenu, le groupe de travail continue avec une nouvelle itération reprenant les durées retenues et le mode de travail voté en même temps que la publication, inscrits dans la notice du dépôt du groupe ;
   - si le contrôle valide le contenu, les participants s'attribuent mutuellement des notes de comportement coopératif (scénario 45), le groupe de travail est clos, et le nombre de groupes de travail de chaque participant est diminué de un, ce qui lui libère de la capacité pour participer à un nouveau groupe de travail s'il avait atteint son nombre maximal.

7. Après la publication simultanée ou le début de ses effets, une omission prouvée par un reçu ou le journal donne lieu à un dossier `rKA-correction-scrutin-v1` pour le vote concerné. Le nouveau dossier supplée l'ancien sans l'effacer ; les trois résultats corrigés sont republiés simultanément si leurs entrées ou leurs effets dépendants changent. La poursuite, la publication, le contrôle de conformité, les appréciations et la clôture du groupe sont réexaminés : un nouveau vote est requis si une entrée a changé, et les inscriptions, notifications, restitutions ou clôtures déjà effectuées sont idempotentes ou compensées une seule fois. Une allégation sans preuve ou un vote réellement tardif ne rouvre pas l'itération close.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant P as Participants
    participant A as Application reteKuneAgi
    participant G as Dépôt du groupe
    participant C as Dépôt de communauté
    A-->>P: Affiche le texte complet à publier avant les votes
    G-->>P: Trois votes de fin d'itération, sur le texte complet affiché
    P->>G: Publier ou continuer à la majorité simple, poursuivre par défaut si égalité
    P->>G: Durées (période de modification, vote) choisies conjointement au jugement majoritaire, mode à la majorité simple, tenus même si le groupe publie
    G-->>P: Reçus signés des bulletins acceptés et journaux en ajout seul
    A->>G: Clôture des votes (durée fixée par la charte)
    A->>A: Rapproche les trois journaux, les reçus et les listes de clôture
    A->>A: Dépouille les durées selon le document commun et R si jugements partiels
    alt Égalité parfaite entre paires ayant reçu des voix
        A->>G: Conserve la paire courante
    else Absence de toute voix sur les durées
        A->>G: Conserve la paire courante par défaut, cas distinct
    else Paire départagée
        A->>G: Retient la paire en tête du classement majoritaire
    end
    A-->>P: Publie les trois résultats ensemble
    opt Omission prouvée après publication
        P->>A: Réclamation avec reçu ou preuve signée du journal
        A->>A: Recalcule et publie un dossier qui supplée l'ancien
        A-->>P: Republie simultanément les trois résultats corrigés si nécessaire
    end
    alt Continuer
        G->>G: Nouvelle itération, durées et mode inscrits dans la notice
        G-->>P: Reprise de la modification du texte
    else Publier
        G->>G: Contrôle de conformité du contenu (scénario 47)
        alt Rejeté
            G-->>P: Nouvelle itération, avec les durées et le mode votés
        else Validé
            G->>G: Notes de comportement coopératif mutuelles (scénario 45)
            G->>P: Groupe de travail clos, compte de groupes de travail diminué de un
            G->>C: Contenu publié à toute la communauté
            C-->>P: Soumis à la priorisation (30a) ou au jugement (30b)
        end
    end
```

Ce diagramme illustre le *timeboxing* repris des méthodes agiles : les cycles courts évitent l'enlisement, et ce sont les participants, non l'outil, qui règlent le rythme et la méthode ; les trois votes sont simultanés, et aucun résultat n'est publié avant la clôture et le dépouillement des trois scrutins, si bien que le résultat du vote sur la publication ne peut influencer ni le vote sur les durées ni celui sur le mode ; les deux derniers sont tenus quel que soit le choix du groupe, car ils règlent d'avance l'itération suivante, que le groupe poursuive de lui-même ou qu'un refus du contrôle de conformité le ramène au travail (scénario 47). Le vote de publication et le vote du mode de travail sont tranchés à la majorité simple des suffrages exprimés : chaque décision se joue entre deux termes d'alternative seulement, et la moindre majorité suffit à trancher ; en cas d'égalité des voix, la poursuite du travail est retenue par défaut pour le premier, et le mode avec amendements pour le second. Les durées de l'itération suivante, période de modification puis vote, sont, elles, tranchées au jugement majoritaire, comme les amendements (scénario 19), entre des options qui combinent chacune les deux durées, comme au démarrage du groupe (scénario 14b). Le classement suit [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et, si certains participants n'ont pas jugé toutes les paires, la règle R de [[rKA Dossiers de calcul et seuils entiers]]. En cas d'égalité parfaite entre des paires ayant reçu des voix, la paire courante est conservée. Si aucune voix n'est exprimée sur les durées, elle est aussi conservée par défaut, sans confondre ce cas avec une égalité. Dans les deux cas, il s'agit de la paire inscrite dans la notice pour l'itération qui se termine, figée par empreinte à l'ouverture des votes. La publication est la porte de sortie du travail en groupe, mais elle ne s'ouvre qu'après le contrôle de conformité (scénario 47) : tant que celui-ci ne l'a pas validé, le groupe n'est pas clos et le contenu n'est pas soumis ; s'il le rejette, le groupe reprend le travail avec les paramètres votés. Validé, le contenu est soumis à toute la communauté, à la priorisation pour un Problème (scénario 30a) ou au jugement pour une Proposition d'Action (scénario 30b), et nul autre chemin ne mène à ce jugement. La validation referme aussi le groupe : les participants s'attribuent mutuellement des notes de comportement coopératif (scénario 45), qui gardent trace de la coopération au terme du travail commun ; et le compte de groupes de travail de chaque participant, diminué de un, lui rend de la capacité : les places sont rares (cinq groupes par membre au plus), et la clôture d'un groupe en libère. La version soumise à ces votes est désignée techniquement par son empreinte (scénario 16), mais les participants relisent le texte complet affiché avant le vote, fusionné en mode avec amendements. Ni le diff ni l'empreinte ne sont affichés dans l'interface de vote. Cet affichage permet de repérer d'éventuelles incompatibilités sémantiques, sans constituer un contrôle automatique de cohérence : le groupe vote sur un texte précis, qu'il soit publié tel quel ou repris pour un nouveau tour.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].