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
resume: 'Scénario de réunion des bulletins, de clôture et de dépouillement du scrutin de Jugement Majoritaire : le scrutin se clôt à l''échéance ou avant si tous les votants inscrits ont déposé un bulletin valide ; la clôture signée par l''autorité du groupe fige l''empreinte de la liste des bulletins reçus, sans quorum de participation ; en l''absence d''amendement, le texte d''origine est retenu en l''état et constitue la nouvelle version ; en présence d''amendements, si aucun vote n''a été porté autour d''un amendement, le texte d''origine est retenu par défaut sans algorithme de Jugement Majoritaire ni règle R ; si la liste des bulletins est vide, la clôture signée porte sur cette liste vide, aucune médiane n''est calculée et le dépouillement vide est validé formellement avant le passage au scénario 21 ; sinon, les votes incomplets sont traités par R, qui prend en compte les non-votants et les bulletins partiels à l''échéance, et seulement les bulletins partiels après une clôture anticipée ; calcul de la mention majoritaire par médiane inférieure et du classement majoritaire selon le document commun, tirage vérifiable en cas d''égalité parfaite entre amendements ; si le texte d''origine est retenu, par défaut ou en tête du classement, sa conservation sans fusion et le passage des amendements concurrents à rejected sont validés formellement, sans amendement accepted ni gagnant fictif ; visualisation en couleurs faisant apparaître la mention majoritaire et la justification du choix ; calcul refaisable par chaque participant sur son téléphone ou son ordinateur, conformité formelle validée par le Vérificateur ; si un amendement gagne, fusion des amendements retenus appliquée dans le dépôt du groupe par l''autorité, la transition accepted de l''amendement gagnant devenant alors légale et les autres passant à rejected ; dans le cas où un amendement est retenu, la nouvelle version produite conserve la trace des votes qui y ont mené. Le dépouillement, y compris vide, référence un dossier haché, sans quorum ajouté, avec contrôle de complétude par reçus signés et journal, recours et correction d''un bulletin omis à tort après publication.'
schema_version: 1
uid: 01M9ZT5W8KXQ7VB3YD2H4RC6JN
date_creation: 2026-12-09
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version**

## Résumé

Le scrutin, qui ne comporte pas de quorum de participation, se clôt \[au terme de la durée fixée au démarrage du groupe (scénario 14b) ou au terme de l'itération précédente (scénario 21) / *pas de solution identifiée pour fixer la fin du processus sans horloge*\]. Il peut aussi se clore avant ce terme dès que tous les votants inscrits ont déposé un bulletin valide. Dans les deux cas, la clôture, signée par l'autorité du groupe, fige l'empreinte de la liste des bulletins reçus. En l’absence d’amendement, le texte d’origine est retenu en l’état et constitue la nouvelle version. En présence d'amendements, si aucun vote n'a été porté autour d'un amendement, le texte d'origine est retenu par défaut, sans appliquer l'algorithme du Jugement Majoritaire ni la règle R. **Aucun bulletin** : si la liste figée est vide, la clôture signée porte explicitement sur cette liste vide, aucune médiane n'est calculée, le texte d'origine est conservé, les amendements éventuels passent à `rejected` et le Vérificateur valide formellement ce dépouillement vide, avec son dossier haché, avant le passage au scénario 21. Sinon, les votes incomplets sont traités par la règle R selon [[rKA Dossiers de calcul et seuils entiers]] : à l'échéance, elle prend en compte les non-votants et les bulletins partiels ; après une clôture anticipée, elle ne prend en compte que les bulletins partiels. Les mentions synthétiques ajoutées servent au classement sans devenir des jugements réels. Lorsque des jugements ont été portés, le dépouillement calcule sur les profils réels ou adaptés, selon le cas, la mention majoritaire par médiane inférieure et le classement majoritaire selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]]. En cas d'égalité parfaite entre amendements, un tirage vérifiable désigne l'amendement retenu à partir d'une graine publique à l'échelle du groupe si possible, sinon à l'échelle de la communauté. Les jugements sur chaque amendement sont représentés par une visualisation en couleurs, sous forme d'une barre horizontale en ordre croissant d'approbation qui fait apparaître la mention majoritaire sous forme d'une droite verticale : la justification du choix est ainsi visible. De surcroît, chaque participant peut refaire le calcul sur son téléphone ou son ordinateur. Le résultat du calcul est validé dans sa conformité formelle par le Vérificateur. **Texte original gagnant** : si le texte d'origine est retenu, par défaut ou parce qu'il arrive en tête du classement, il est conservé sans fusion, tous les amendements concurrents passent à `rejected` et aucun amendement n'est marqué `accepted` ni créé comme gagnant fictif. Si un amendement gagne, l'autorité du groupe applique la fusion des amendements retenus dans le dépôt, sa transition `accepted` devient légale et les autres passent à `rejected`. Dans le cas où un amendement est retenu, la nouvelle version produite conserve la trace des votes qui y ont mené. Le statut `rejected` est une conséquence de procédure du scrutin clos, pas une mention « À rejeter » attribuée par un votant.

La clôture fige la vue canonique des bulletins et produit un dossier de dépouillement qui référence la charte, la liste des votants et les bulletins par empreinte, selon [[rKA Dossiers de calcul et seuils entiers]]. La liste figée à l'ouverture permet de constater la clôture anticipée et, à l'échéance, d'identifier les non-votants. Le résultat et, lorsqu'elle a lieu, la fusion référencent l'empreinte de ce dossier. Pour une liste vide, le dossier enregistre explicitement l'absence de bulletins, l'absence de médiane et la conservation du texte d'origine. Aucun quorum de participation ni seuil proportionnel n'est ajouté.

Le dépouillement contrôle la complétude des entrées selon le §9 de [[rKA Dossiers de calcul et seuils entiers]] : signatures et révisions des bulletins, reçus `rKA-recu-acte-v1`, chaîne du journal `rKA-journal-scrutin-v1` et correspondance avec la liste close. Un bulletin valide prouvé reçu dans les temps mais omis à tort est réintégré par un recalcul déterministe dans un nouveau dossier qui supplée l'ancien. Un bulletin réellement tardif reste exclu et une allégation sans reçu ni autre preuve signée est seulement journalisée.

## Acteurs en jeu

- **Les participants** du groupe de travail : déposent leurs bulletins au scénario 19 et peuvent refaire le calcul.
- **Autorité du groupe** : signe la clôture du scrutin, à l'échéance ou anticipée, y compris sur une liste vide, puis applique la fusion seulement si un amendement est retenu, ou conserve le texte d'origine sans fusion.
- **Application reteKuneAgi** : constate la clôture anticipée lorsque tous les votants inscrits ont déposé un bulletin valide, calcule le dépouillement, distingue la liste vide, le texte d'origine gagnant et l'amendement gagnant, et produit la visualisation.
- **Vérificateur** : rejoue le dépouillement, en valide la conformité formelle, y compris lorsqu'il est vide, contrôle l'absence de faux amendement gagnant et refuse toute écriture qu'aucun scrutin dépouillé ne justifie (scénario 33).
- **Dépôt du groupe** : porte le scrutin, ses bulletins, y compris une liste vide à la clôture, les dossiers de dépouillement, les statuts des amendements et les versions du contenu.

## Prérequis

- Le groupe travaille en mode avec amendements (scénarios 18 à 20), à l'issue d'une itération.
- Les amendements au texte d’origine, s’ils existent, ont été soumis (scénario 18) puis votés au Jugement Majoritaire (scénario 19) : les bulletins signés portent les mentions effectivement attribuées parmi les sept que la charte définit (valeurs par défaut du Glossaire métier : Excellent, Très bien, Bien, Assez bien, Passable, Insuffisant, À rejeter). Un participant peut ne pas avoir jugé toutes les versions, du texte d'origine aux amendements concurrents d'un même passage.
- La liste des votants est figée à l'ouverture du scrutin et permet de comparer les bulletins valides reçus ; la liste des bulletins reçus, qui peut être vide, est figée par la clôture signée. Le texte d'origine est un candidat à part entière.

## Étapes du scénario

1. Le scrutin se clôt \[au terme de la durée fixée au démarrage du groupe (scénario 14b) ou au terme de l'itération précédente (scénario 21) / *pas de solution identifiée pour fixer la fin du processus sans horloge*\]. Il peut aussi se clore avant ce terme dès que tous les votants inscrits ont déposé un bulletin valide, ce que l'application constate en comparant les bulletins valides reçus à la liste figée. Dans les deux cas, la clôture est signée par l'autorité du groupe, ce qui fige l'empreinte de la liste des bulletins reçus et la tête du journal. Le Vérificateur rapproche les bulletins acceptés, les reçus signés, le journal et cette liste. Un bulletin absent de la liste est refusé, quelle que soit la date qu'il porte, sauf si un reçu valide ou un événement signé du journal prouve qu'il a été accepté dans les temps et omis à tort : cette omission prouvée ouvre une correction selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. Un bulletin réellement tardif reste refusé et une allégation sans preuve est conservée sans modifier automatiquement le résultat. Le scrutin ne comporte pas de quorum de participation : lorsqu'il a lieu, le dépouillement porte sur les bulletins de la liste figée, quel que soit leur nombre, y compris zéro.
2. En l’absence d’amendement, le texte d’origine est retenu en l’état et constitue la nouvelle version.
3. En présence d'amendements, si aucun vote n'a été porté autour d'un amendement, le texte d'origine est retenu par défaut : l'algorithme du Jugement Majoritaire et la règle R ne sont pas appliqués, et aucune mention majoritaire n'est calculée. **Aucun bulletin** : si la liste figée des bulletins est vide, la clôture signée porte explicitement sur cette liste vide et le dossier de dépouillement vide est constitué sans médiane ; sa validation formelle à l'étape 9 est requise avant le passage au scénario 21. Dans ce cas comme dans celui où des bulletins existent sans vote sur un amendement, les amendements du scrutin passent à `rejected` après validation formelle, sans amendement `accepted` ni fusion ; ce statut de procédure ne transforme pas le silence en mention « À rejeter ».
4. Sinon, les votes incomplets sont traités par la règle R selon [[rKA Dossiers de calcul et seuils entiers]] : à l'échéance, elle prend en compte les non-votants et les bulletins partiels ; après une clôture anticipée, elle ne prend en compte que les bulletins partiels. Le profil adapté de chaque version est construit pour le classement et les mentions synthétiques « À rejeter » ajoutées restent distinguées des jugements réels.
5. Lorsque des jugements ont été portés, le dépouillement calcule sur les profils réels ou adaptés, selon le cas, la mention majoritaire de chaque version par médiane inférieure, puis leur classement majoritaire selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]]. Le dossier conserve les profils réels et adaptés, les mentions majoritaires, les valeurs majoritaires et le classement, en distinguant le texte d'origine en tête d'un amendement en tête.
6. Lorsque des jugements ont été portés et qu'une égalité parfaite subsiste entre amendements après application éventuelle de R, un tirage vérifiable désigne l'amendement retenu à partir d'une graine publique à l'échelle du groupe si possible, sinon à l'échelle de la communauté, selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]]. Le dossier consigne la graine, son périmètre, sa source et le résultat du tirage.
7. Les jugements sur chaque amendement sont représentés par une visualisation en couleurs (chaque mention ayant une couleur) sous forme d'une barre horizontale, en ordre croissant d'approbation et faisant apparaître la mention majoritaire sous forme d'une droite verticale (voir un exemple sur [cette page](https://mieuxvoter.fr/presse/mj-tracker-2027) de l'association « Mieux voter »). L'intersection de la droite verticale avec le graphique représentant les jugements reçus par chaque amendement fait apparaître la mention majoritaire, et rend ainsi visible la justification du choix.
8. De surcroît, chaque participant peut refaire le calcul sur son téléphone ou son ordinateur ; les applications de plusieurs participants le refont.
9. Le Vérificateur valide la conformité formelle du dépouillement, y compris les profils adaptés par R et le tirage éventuel. Pour une liste vide, il vérifie aussi la clôture signée sur cette liste, l'absence de médiane et le dossier vide ; le passage au scénario 21 ne peut avoir lieu qu'après cette validation. **Texte original gagnant** : si le texte d'origine est retenu, par défaut ou en tête du classement, il est conservé sans fusion, tous les amendements concurrents passent à `rejected` et aucun amendement `accepted` ou gagnant fictif n'est créé. Si un amendement gagne, sa transition `accepted` devient légale et les autres amendements passent à `rejected`. Le statut `rejected` est une conséquence de procédure du scrutin clos, pas une mention « À rejeter » attribuée par un votant.
10. Si un amendement est retenu, l'autorité du groupe applique la fusion des amendements retenus dans le dépôt du groupe, ce qui produit la nouvelle version ; celle-ci conserve la trace des votes qui y ont mené, chaque modification portant référence à l'amendement retenu et au scrutin dont il résulte. Si le texte d'origine est retenu, l'autorité le conserve en l'état sans fusion et sans référence à un amendement gagnant. Dans les deux cas, le passage au scénario 21 suit la validation formelle du dépouillement, y compris lorsqu'il est vide.

11. Après publication du résultat ou application de la fusion, une réclamation `rKA-reclamation-omission-v1` est journalisée avec le reçu ou une autre preuve signée. Si l'omission d'un bulletin valide reçu dans les temps est prouvée, le Vérificateur recalcule les profils, la règle R, les mentions majoritaires, le classement et le tirage éventuel, puis publie un dossier `rKA-correction-scrutin-v1` qui supplée l'ancien sans l'effacer. Si le gagnant change, la nouvelle version et les transitions `accepted` ou `rejected` sont réexaminées ; les fusions et autres effets déjà produits sont idempotents ou compensés une seule fois, et le scénario 21 est alerté pour réexaminer ses votes dépendants. Sans preuve, le résultat demeure inchangé automatiquement et aucun jury n'est convoqué pour un simple recalcul.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant P as Participants
    participant U as Autorité du groupe
    participant A as Application reteKuneAgi
    participant G as Dépôt du groupe
    participant V as Vérificateur
    alt Clôture à l'échéance
        U->>G: Signe la clôture au terme, fige l'empreinte de la liste, éventuellement vide
    else Clôture anticipée
        A->>A: Tous les votants inscrits ont déposé un bulletin valide
        U->>G: Signe la clôture anticipée, fige l'empreinte de la liste, éventuellement vide
    end
    V->>V: Rapproche les bulletins acceptés, les reçus signés, le journal et la liste close
    alt Absence d'amendement
        G->>G: Retient le texte d'origine en l'état comme nouvelle version
        G-->>P: Nouvelle version du contenu, sans amendement
    else Présence d'amendements
        alt Aucun vote autour d'un amendement
            alt Liste de bulletins vide
                A->>A: Clôture signée sur liste vide constatée
                A->>A: Aucune médiane, dossier de dépouillement vide
                V->>V: Valide formellement le dépouillement vide
                G->>G: Conserve l'original, amendements rejected, aucune fusion
                G-->>P: Passage au scénario 21 après validation
            else Bulletins présents sans vote sur un amendement
                G->>G: Retient le texte d'origine par défaut, sans Jugement Majoritaire ni R
                V->>V: Valide le résultat sans amendement gagnant
                G->>G: Amendements rejected, aucune fusion
                G-->>P: Passage au scénario 21 après validation
            end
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
            alt Texte d'origine en tête
                V->>V: Valide la conservation de l'original et les rejets
                G->>G: Conserve l'original sans fusion, amendements rejected
                G->>G: Aucun amendement accepted ou gagnant fictif
                G-->>P: Passage au scénario 21 après validation formelle
            else Amendement en tête
                G->>G: Amendement gagnant accepted, les autres rejected
                U->>G: Applique la fusion des amendements retenus, ce qui produit la nouvelle version
                G-->>P: Nouvelle version du contenu, avec la trace des votes
            end
        end
    end
    opt Omission prouvée après publication
        P->>V: Réclamation avec reçu ou preuve signée du journal
        V->>V: Recalcule les profils, le classement et le tirage éventuel
        G->>G: Nouveau dossier supplée l'ancien, effets idempotents ou compensés
    end
```

Ce scénario est celui où les bulletins des participants sont réunis puis dépouillés, à la suite du vote individuel du scénario 19. Le scrutin se clôt au terme de la durée du vote ou avant, dès que tous les votants inscrits ont déposé un bulletin valide ; dans les deux cas, la clôture signée par l'autorité du groupe fige l'empreinte de la liste des bulletins reçus, si bien qu'un bulletin déposé après la clôture ne compte pas, quelle que soit la date qu'il porte. En l’absence d’amendement, il n’y a pas de dépouillement : le texte d’origine est retenu en l’état et constitue la nouvelle version. En présence d'amendements, si aucun vote n'a été porté autour d'un amendement, le texte d'origine est retenu par défaut, sans appliquer l'algorithme du Jugement Majoritaire ni la règle R. **Aucun bulletin** : si la liste figée est vide, la clôture signée porte sur cette liste vide, aucune médiane n'est calculée et le Vérificateur valide formellement le dépouillement vide avant le passage au scénario 21. Dans ce cas comme lorsque des bulletins existent sans vote sur un amendement, les amendements passent à `rejected` après validation, sans amendement `accepted` ni fusion. Ce statut de procédure ne transforme pas le silence en approbation ou en mention « À rejeter ». Sinon, les votes incomplets sont traités par la règle R selon [[rKA Dossiers de calcul et seuils entiers]], sans transformer les absences en rejets réels : à l'échéance, elle prend en compte les non-votants et les bulletins partiels ; après une clôture anticipée, elle ne prend en compte que les bulletins partiels. Lorsque des jugements ont été portés, le dépouillement applique [[rKA Jugement majoritaire : algorithme et vecteurs de test]] aux profils réels ou adaptés : chaque version reçoit une mention majoritaire calculée par médiane inférieure, puis les versions sont comparées par leur classement majoritaire. Une égalité parfaite entre amendements est tranchée par le tirage vérifiable prévu dans le document commun. Ce qui a changé depuis KuneAgi, ce n'est pas le scrutin, mais sa vérification : personne n'a à être cru, puisque chacun peut recompter ; le résultat n'est adopté que lorsque le Vérificateur en a validé la conformité formelle, y compris les profils R et le tirage éventuel. **Texte original gagnant** : lorsque le texte d'origine arrive en tête du classement, le Vérificateur valide sa conservation, tous les amendements concurrents passent à `rejected` et aucun amendement `accepted`, gagnant fictif ou fusion n'est créé. Lorsqu'un amendement gagne, l'autorité du groupe applique la fusion des amendements retenus dans le dépôt du groupe, la transition `accepted` de l'amendement gagnant devenant légale et les autres passant à `rejected`. La visualisation y contribue : la barre horizontale en couleurs, en ordre croissant d'approbation, fait apparaître la mention majoritaire sous forme d'une droite verticale, et l'intersection des deux rend visible la justification du choix, comme sur l'exemple publié par l'association « Mieux voter ». Le Vérificateur refuse toute écriture qu'aucun scrutin dépouillé ne justifie (scénario 33). Lorsque des amendements sont retenus, la nouvelle version produite conserve la trace des votes qui y ont mené, chaque modification portant référence à l'amendement retenu et au scrutin dont il résulte. Lorsque le texte d'origine est conservé, il reste la version de référence sans modification ni référence à un amendement gagnant. Dans les deux cas, c'est cette version, après validation formelle du dépouillement, y compris vide, qui est soumise aux votes de fin d'itération du scénario 21.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].