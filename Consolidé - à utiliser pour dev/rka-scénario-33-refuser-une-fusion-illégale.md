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
titre: 'rKA Scénario 33 : Refuser une fusion illégale'
type: document
themes:
- genie-logiciel
- scenarios
- securite
- workflow
- kuneagi
resume: 'Scénario d''erreur : une autorité tente de fusionner un amendement non adopté ; le vérificateur refuse la transition en rejouant le scrutin, son dossier de calcul, le classement majoritaire, les profils R et le tirage éventuel. Lorsque la transition appartient au périmètre de coordination, il refuse aussi tout certificat absent, invalide, périmé ou ne satisfaisant pas `3X > 2C` sous l''hypothèse `3B < C`. Le contrôle refuse aussi les doublons de membres et de copies. Il exporte les reçus signés, journaux, réclamations et corrections, contrôle la complétude et n''accepte qu''un dossier corrigé valide pour justifier une fusion.'
schema_version: 1
uid: 01MAZHHG00YV62970EE4V6TNE9
date_creation: 2026-12-29
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Refuser une fusion illégale**

## Résumé

Une autorité du groupe, pressée ou de mauvaise foi, tente de fusionner un amendement que le scrutin n'a pas retenu. Elle détient le bouton de fusion, mais pas la décision. Le vérificateur, hébergé hors du dépôt et épinglé, constate qu'aucun scrutin dépouillé ne justifie la transition et refuse. Si l'autorité passe outre, chaque application le voit.

Le contrôle porte aussi sur les empreintes de la charte, des listes et des actes, ainsi que sur le recalcul entier des seuils. Pour un Jugement Majoritaire, il recalcule les mentions majoritaires, le classement majoritaire, les profils adaptés par la règle R et le tirage vérifiable éventuel selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]]. Règles communes de vue et de dossier : [[rKA Dossiers de calcul et seuils entiers]].

Lorsque la transition appartient au périmètre de [[rKA Coordination des vues et certificats de quorum]], le contrôle porte aussi sur le registre source, les attestations, le certificat strict `3X > 2C`, la liaison avec le dossier et la précédence de l’époque. L’hypothèse de garantie reste `3B < C`. Cette exigence conditionnelle ne l’étend pas automatiquement à l’amendement de charte qui illustre ce scénario.

Le contrôle de légalité exporte aussi les reçus signés, le journal en ajout seul, les réclamations et les corrections selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. Le Vérificateur rapproche les actes acceptés, les reçus et la liste close avant de rejouer le résultat. Seule une correction valide, avec les nouvelles empreintes et, lorsque requis, une époque supérieure et un nouveau certificat, peut justifier une fusion fondée sur le résultat corrigé. Une allégation sans preuve ne légalise pas la fusion et une fusion non justifiée demeure refusée.

## Acteurs en jeu

- **Vérificateur** : les scripts de contrôle, hébergés hors du dépôt qu'ils contrôlent, qui rejouent aussi les certificats lorsque la transition les exige.
- **Copies éligibles** : produisent les attestations de vue lorsque la transition appartient au périmètre de coordination.
- **Autorité du groupe** : tente la fusion.
- **Dépôt du groupe**.
- **Applications des membres**.

## Prérequis

- Un amendement est à l'état `rejected`, ou `to_vote` sans scrutin dépouillé.
- Le vérificateur est actif sur la forge, dans la version désignée par le manifeste de la communauté.
- Le scrutin et son dossier de calcul sont disponibles lorsque la transition invoque un vote.
- Lorsque la transition exige une coordination, le registre source, le registre cible éventuel, les attestations et le certificat sont également exportés avec le dossier.

## Étapes du scénario

1. L'autorité propose une fusion qui fait passer l'amendement à `accepted` et modifie la section.
2. La forge appelle le vérificateur.
3. Le vérificateur lit la définition du processus : cette transition exige un scrutin clos, dépouillé, dont le résultat désigne cet amendement.
4. Il cherche ce scrutin, vérifie les empreintes de sa vue et rejoue son dépouillement. Il exporte et contrôle aussi les reçus signés, le journal en ajout seul, les réclamations et les corrections : signatures, révisions courantes, réception dans les temps, chaîne du journal, correspondance avec la liste close et recalcul de toute omission prouvée selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. Il recalcule les populations, les mesures et les comparaisons entières de chaque quorum ou majorité selon [[rKA Dossiers de calcul et seuils entiers]]. Pour un Jugement Majoritaire, il recalcule aussi les mentions majoritaires par médiane inférieure, les valeurs et le classement majoritaires, les profils réels et adaptés par R ainsi que le tirage vérifiable éventuel selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]]. Si la transition est soumise à coordination, il vérifie en outre les registres source et cible, la version et l’époque, l’éligibilité et les signatures des copies, les doublons de `copie_id`, de `membre_id` ou de clef publique parmi les copies inscrites, les équivocations, le quorum strict `3X > 2C` et la liaison du certificat avec le dossier et le résultat selon [[rKA Dossiers de calcul et seuils entiers]].
5. Il refuse la fusion si le résultat désigne une autre version, si une empreinte ne correspond pas, si un seuil échoue ou si une entrée nécessaire est absente. Une omission prouvée n'est prise en compte que dans un dossier `rKA-correction-scrutin-v1` valide qui supplée l'ancien et porte les nouvelles empreintes ainsi que, lorsque requis, une époque supérieure et un nouveau certificat. Une réclamation sans preuve, un ancien dossier suppléé ou une correction invalide ne justifie aucune fusion. Lorsque la coordination est requise, il refuse également tout certificat absent, invalide, périmé, équivoque ou ne satisfaisant pas `3X > 2C`. Il indique la cause, par exemple : « transition `accepted` non justifiée par un scrutin ».
6. L'autorité, qui administre le dépôt, désactive le contrôle et force la fusion.
7. À leur synchronisation, les applications des membres rejouent les mêmes contrôles : elles refusent la version forcée, restent sur la dernière version légale et alertent leurs propriétaires.
8. Les membres demandent la révocation de l'autorité ou poursuivent sur un autre miroir du dépôt.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant U as Autorité du groupe
    participant G as Dépôt du groupe
    participant V as Vérificateur
    participant M as Applications des membres
    U->>G: Propose la fusion d'un amendement non adopté
    G->>V: Demande le contrôle
    V->>V: Vérifie les empreintes et rejoue le dépouillement
    V->>V: Recalcule les seuils entiers
    V->>V: Recalcule mentions majoritaires, classement, profils R et tirage éventuel
    V->>V: Contrôle reçus, journal, réclamations et complétude de la liste close
    opt Correction d'omission présentée
        V->>V: Valide le nouveau dossier, la nouvelle époque et le nouveau certificat requis
    end
    opt Transition soumise à coordination
        V->>V: Vérifie registre, unicité des membres et copies, attestations et certificat 3X > 2C
        V->>V: Contrôle époque, équivocation et liaison au dossier
    end
    V-->>G: Refuse si la transition n'est pas justifiée
    opt L'autorité force la fusion
        U->>G: Désactive le contrôle et fusionne
        M->>G: Synchronise
        M->>M: Rejoue les contrôles
        M-->>U: Refuse la version et alerte les membres
    end
```

La légitimité vient des signatures et des calculs rejouables, pas de l'hébergement. Pour un Jugement Majoritaire, le rejeu couvre le document commun, les profils R et le tirage éventuel, pas seulement les seuils entiers. Lorsque la coordination est requise, ce rejeu inclut le certificat et sa précédence, sans présumer que l’hypothèse `3B < C` est vraie du seul fait des signatures. Le vérificateur de la forge est un premier filet. Le filet de fond est que chaque membre contrôle lui-même ce qu'il reçoit.

Cas d'utilisation : « Garantir la confiance sans serveur ». Retour à l'analyse : [[rKA Analyse]].