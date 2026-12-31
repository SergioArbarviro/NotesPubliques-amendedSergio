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
titre: 'rKA Scénario 20 : Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario de réunion des bulletins, de clôture et de dépouillement du scrutin de Jugement Majoritaire : le scrutin se clôt à l''échéance ou avant si tous les votants inscrits ont déposé un bulletin valide ; la clôture signée par l''autorité du groupe fige l''empreinte de la liste des bulletins reçus, sans quorum de participation ; en l''absence d''amendement, le texte d''origine est retenu en l''état et constitue la nouvelle version ; en présence d''amendements, si aucun vote n''a été porté autour d''un amendement, le texte d''origine est retenu par défaut sans algorithme de Jugement Majoritaire ni règle R ; sinon, les votes incomplets sont traités par R, qui prend en compte les non-votants et les bulletins partiels à l''échéance, et seulement les bulletins partiels après une clôture anticipée ; calcul de la mention majoritaire par médiane inférieure et du classement majoritaire selon le document commun, tirage vérifiable en cas d''égalité parfaite entre amendements ; visualisation en couleurs faisant apparaître la mention majoritaire et la justification du choix ; calcul refaisable par chaque participant sur son téléphone ou son ordinateur, conformité formelle validée par le Vérificateur puis fusion des amendements retenus appliquée dans le dépôt du groupe par l''autorité, la transition accepted de l''amendement gagnant devenant alors légale et les autres passant à rejected ; dans le cas avec amendements, la nouvelle version produite conserve la trace des votes qui y ont mené. Le dépouillement référence un dossier haché, sans quorum ajouté.'
schema_version: 1
uid: 01M9ZT5W8KXQ7VB3YD2H4RC6JN
date_creation: 2026-12-09
langue: fr
date_modification: 2026-12-31
metadata_verifiees: false
---

# **Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version**

## Résumé

Le scrutin, qui ne comporte pas de quorum de participation, se clôt \[au terme de la durée fixée au démarrage du groupe (scénario 14b) ou au terme de l'itération précédente (scénario 21) / *pas de solution identifiée pour fixer la fin du processus sans horloge*\]. Il peut aussi se clore avant ce terme dès que tous les votants inscrits ont déposé un bulletin valide. Dans les deux cas, la clôture, signée par l'autorité du groupe, fige l'empreinte de la liste des bulletins reçus. En l’absence d’amendement, le texte d’origine est retenu en l’état et constitue la nouvelle version. En présence d'amendements, si aucun vote n'a été porté autour d'un amendement, le texte d'origine est retenu par défaut, sans appliquer l'algorithme du Jugement Majoritaire ni la règle R. Sinon, les votes incomplets sont traités par la règle R selon [[rKA Dossiers de calcul et seuils entiers]] : à l'échéance, elle prend en compte les non-votants et les bulletins partiels ; après une clôture anticipée, elle ne prend en compte que les bulletins partiels. Les mentions synthétiques ajoutées servent au classement sans devenir des jugements réels. Lorsque des jugements ont été portés, le dépouillement calcule sur les profils réels ou adaptés, selon le cas, la mention majoritaire par médiane inférieure et le classement majoritaire selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]]. En cas d'égalité parfaite entre amendements, un tirage vérifiable désigne l'amendement retenu à partir d'une graine publique à l'échelle du groupe si possible, sinon à l'échelle de la communauté. Les jugements sur chaque amendement sont représentés par une visualisation en couleurs, sous forme d'une barre horizontale en ordre croissant d'approbation qui fait apparaître la mention majoritaire sous forme d'une droite verticale : la justification du choix est ainsi visible. De surcroît, chaque participant peut refaire le calcul sur son téléphone ou son ordinateur. Le résultat du calcul est validé dans sa conformité formelle par le Vérificateur : l'autorité du groupe applique alors la fusion des amendements retenus dans le dépôt, la transition `accepted` de l'amendement gagnant devenant légale et les autres passant à `rejected`. Dans le cas avec amendements, la nouvelle version produite conserve la trace des votes qui y ont mené.

La clôture fige la vue canonique des bulletins et produit un dossier de dépouillement qui référence la charte, la liste des votants et les bulletins par empreinte, selon [[rKA Dossiers de calcul et seuils entiers]]. La liste figée à l'ouverture permet de constater la clôture anticipée et, à l'échéance, d'identifier les non-votants. Le résultat et la fusion référencent l'empreinte de ce dossier. Aucun quorum de participation ni seuil proportionnel n'est ajouté.

## Acteurs en jeu

- **Les participants** du groupe de travail : déposent leurs bulletins au scénario 19 et peuvent refaire le calcul.
- **Autorité du groupe** : signe la clôture du scrutin, à l'échéance ou anticipée, puis applique la fusion des amendements retenus dans le dépôt du groupe.
- **Application reteKuneAgi** : constate la clôture anticipée lorsque tous les votants inscrits ont déposé un bulletin valide, calcule le dépouillement et produit la visualisation.
- **Vérificateur** : rejoue le dépouillement, en valide la conformité formelle et refuse toute écriture qu'aucun scrutin dépouillé ne justifie (scénario 33).
- **Dépôt du groupe** : porte le scrutin, ses bulletins et les versions du contenu.

## Prérequis

- Le groupe travaille en mode avec amendements (scénarios 18 à 20), à l'issue d'une itération.
- Les amendements au texte d’origine, s’ils existent, ont été soumis (scénario 18) puis votés au Jugement Majoritaire (scénario 19) : les bulletins signés portent les mentions effectivement attribuées parmi les sept que la charte définit (valeurs par défaut du Glossaire métier : Excellent, Très bien, Bien, Assez bien, Passable, Insuffisant, À rejeter). Un participant peut ne pas avoir jugé toutes les versions, du texte d'origine aux amendements concurrents d'un même passage.
- La liste des votants est figée à l'ouverture du scrutin et permet de comparer les bulletins valides reçus.

## Étapes du scénario

1. Le scrutin se clôt \[au terme de la durée fixée au démarrage du groupe (scénario 14b) ou au terme de l'itération précédente (scénario 21) / *pas de solution identifiée pour fixer la fin du processus sans horloge*\]. Il peut aussi se clore avant ce terme dès que tous les votants inscrits ont déposé un bulletin valide, ce que l'application constate en comparant les bulletins valides reçus à la liste figée. Dans les deux cas, la clôture est signée par l'autorité du groupe, ce qui fige l'empreinte de la liste des bulletins reçus ; un bulletin absent de cette liste est refusé, quelle que soit la date qu'il porte. Le scrutin ne comporte pas de quorum de participation : lorsqu'il a lieu, le dépouillement porte sur les bulletins de la liste figée, quel que soit leur nombre.
2. En l’absence d’amendement, le texte d’origine est retenu en l’état et constitue la nouvelle version.
3. Si aucun vote n'a été porté autour d'un amendement, le texte d'origine est retenu par défaut : l'algorithme du Jugement Majoritaire et la règle R ne sont pas appliqués, et aucune mention majoritaire n'est calculée.
4. Sinon, les votes incomplets sont traités par la règle R selon [[rKA Dossiers de calcul et seuils entiers]] : à l'échéance, elle prend en compte les non-votants et les bulletins partiels ; après une clôture anticipée, elle ne prend en compte que les bulletins partiels. Le profil adapté de chaque version est construit pour le classement et les mentions synthétiques « À rejeter » ajoutées restent distinguées des jugements réels.
5. Lorsque des jugements ont été portés, le dépouillement calcule sur les profils réels ou adaptés, selon le cas, la mention majoritaire de chaque version par médiane inférieure, puis leur classement majoritaire selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]]. Le dossier conserve les profils réels et adaptés, les mentions majoritaires, les valeurs majoritaires et le classement.
6. Lorsque des jugements ont été portés et qu'une égalité parfaite subsiste entre amendements après application éventuelle de R, un tirage vérifiable désigne l'amendement retenu à partir d'une graine publique à l'échelle du groupe si possible, sinon à l'échelle de la communauté, selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]]. Le dossier consigne la graine, son périmètre, sa source et le résultat du tirage.
7. Les jugements sur chaque amendement sont représentés par une visualisation en couleurs (chaque mention ayant une couleur) sous forme d'une barre horizontale, en ordre croissant d'approbation et faisant apparaître la mention majoritaire sous forme d'une droite verticale (voir un exemple sur [cette page](https://mieuxvoter.fr/presse/mj-tracker-2027) de l'association « Mieux voter »). L'intersection de la droite verticale avec le graphique représentant les jugements reçus par chaque amendement fait apparaître la mention majoritaire, et rend ainsi visible la justification du choix.
8. De surcroît, chaque participant peut refaire le calcul sur son téléphone ou son ordinateur ; les applications de plusieurs participants le refont.
9. Le Vérificateur valide la conformité formelle du dépouillement, y compris les profils adaptés par R et le tirage éventuel : la transition `accepted` de l'amendement gagnant devient légale, les autres amendements passant à `rejected`.
10. L'autorité du groupe applique alors la fusion des amendements retenus dans le dépôt du groupe, ce qui produit la nouvelle version ; celle-ci conserve la trace des votes qui y ont mené, chaque modification portant référence à l'amendement retenu et au scrutin dont il résulte.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant P as Participants
    participant U as Autorité du groupe
    participant A as Application reteKuneAgi
    participant G as Dépôt du groupe
    participant V as Vérificateur
    alt Clôture à l'échéance
        U->>G: Signe la clôture au terme, fige l'empreinte des bulletins
    else Clôture anticipée
        A->>A: Tous les votants inscrits ont déposé un bulletin valide
        U->>G: Signe la clôture anticipée, fige l'empreinte des bulletins
    end
    alt Absence d'amendement
        G->>G: Retient le texte d'origine en l'état comme nouvelle version
        G-->>P: Nouvelle version du contenu, sans amendement
    else Présence d'amendements
        alt Aucun vote autour d'un amendement
            G->>G: Retient le texte d'origine par défaut, sans Jugement Majoritaire ni R
        else Au moins un vote porté
            alt Clôture à l'échéance
                opt Votes incomplets
                    A->>A: Applique R aux non-votants et aux bulletins partiels
                end
            else Clôture anticipée
                opt Bulletins partiels
                    A->>A: Applique R aux seuls bulletins partiels
                end
            end
            A->>A: Calcule mentions majoritaires et classement selon le document commun
            opt Égalité parfaite entre amendements
                A->>A: Tirage vérifiable sur graine publique de groupe, sinon de communauté
            end
            A->>G: Écrit le résultat, barre de couleurs avec mention majoritaire en droite verticale
            P->>P: Refont le calcul sur leur téléphone ou ordinateur
            V->>V: Rejoue le dépouillement, les profils R et le tirage éventuel
            G->>G: Amendement gagnant accepted, les autres rejected
            U->>G: Applique la fusion des amendements retenus, ce qui produit la nouvelle version
            G-->>P: Nouvelle version du contenu, avec la trace des votes
        end
    end
```

Ce scénario est celui où les bulletins des participants sont réunis puis dépouillés, à la suite du vote individuel du scénario 19. Le scrutin se clôt au terme de la durée du vote ou avant, dès que tous les votants inscrits ont déposé un bulletin valide ; dans les deux cas, la clôture signée par l'autorité du groupe fige l'empreinte de la liste des bulletins reçus, si bien qu'un bulletin déposé après la clôture ne compte pas, quelle que soit la date qu'il porte. En l’absence d’amendement, il n’y a pas de dépouillement : le texte d’origine est retenu en l’état et constitue la nouvelle version. En présence d'amendements, si aucun vote n'a été porté autour d'un amendement, le texte d'origine est retenu par défaut, sans appliquer l'algorithme du Jugement Majoritaire ni la règle R, car le silence ne vaut ni approbation ni rejet. Sinon, les votes incomplets sont traités par la règle R selon [[rKA Dossiers de calcul et seuils entiers]], sans transformer les absences en rejets réels : à l'échéance, elle prend en compte les non-votants et les bulletins partiels ; après une clôture anticipée, elle ne prend en compte que les bulletins partiels. Lorsque des jugements ont été portés, le dépouillement applique [[rKA Jugement majoritaire : algorithme et vecteurs de test]] aux profils réels ou adaptés : chaque version reçoit une mention majoritaire calculée par médiane inférieure, puis les versions sont comparées par leur classement majoritaire. Une égalité parfaite entre amendements est tranchée par le tirage vérifiable prévu dans le document commun. Ce qui a changé depuis KuneAgi, ce n'est pas le scrutin, mais sa vérification : personne n'a à être cru, puisque chacun peut recompter ; le résultat n'est adopté que lorsque le Vérificateur en a validé la conformité formelle, y compris les profils R et le tirage éventuel. L'autorité du groupe applique alors la fusion des amendements retenus dans le dépôt du groupe, la transition `accepted` de l'amendement gagnant devenant légale et les autres passant à `rejected`. La visualisation y contribue : la barre horizontale en couleurs, en ordre croissant d'approbation, fait apparaître la mention majoritaire sous forme d'une droite verticale, et l'intersection des deux rend visible la justification du choix, comme sur l'exemple publié par l'association « Mieux voter ». Le Vérificateur refuse toute écriture qu'aucun scrutin dépouillé ne justifie (scénario 33). Dans le cas avec amendements, la nouvelle version produite, qui conserve la trace des votes qui y ont mené, chaque modification portant référence à l'amendement retenu et au scrutin dont il résulte, est celle sur laquelle portent les votes de fin d'itération du scénario 21.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].