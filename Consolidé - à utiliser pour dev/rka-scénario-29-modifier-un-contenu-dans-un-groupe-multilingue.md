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
titre: 'rKA Scénario 29 : Modifier un contenu dans un groupe multilingue'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario d''écriture multilingue : Gerhard, participant germanophone d''un groupe dont le Problème est écrit en français, fait produire par l''agent traducteur une version allemande de chaque section (fichier dérivé portant l''empreinte du texte traduit, signalé périmé dès que l''original change, seule la langue du groupe fait foi), modifie la version allemande, puis, à sa demande, fait traduire en français toutes ses sections amendées, relit et modifie la version française s''il le souhaite, la valide, et la soumet au processus de modification du cycle, wiki ou par amendements : le groupe ne voit et ne décide que sur le texte en langue du groupe.'
schema_version: 1
uid: 01M9ZXR8B2VY6D4H7J5KM9QPTZ
date_creation: 2026-12-11
langue: fr
date_modification: 2026-12-21
metadata_verifiees: false
---

# **Modifier un contenu dans un groupe multilingue**

## Résumé

Gerhard, participant germanophone du groupe de travail qui co-écrit en français le Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité », veut en modifier la formulation. L'agent traducteur produit une version allemande de chaque section. La traduction porte l'empreinte du texte qu'elle traduit : dès que l'original change, elle est signalée comme périmée. Seule la langue du groupe fait foi. Gerhard modifie la version allemande du texte. À sa demande, lorsqu'il a fini, l'agent traducteur traduit en français toutes les sections amendées par Gerhard. Celui-ci modifie la version française de son texte amendé s'il le souhaite : relire et valider le français ne demande pas la même maîtrise que le rédiger. Il valide la version en français de son texte, puis la soumet au processus de modification, wiki ou par amendements, utilisé lors de ce cycle du groupe de travail. Une fois sa modification intégrée, l'agent traducteur peut actualiser les traductions dans les autres langues utilisées par les participants.

## Acteurs en jeu

- **Gerhard** : participant du groupe de travail, germanophone.
- **Agent traducteur** : modèle de langage muni d'une clé, d'une mission et d'un périmètre d'écriture limité aux fichiers de traduction, déclarés dans une fiche votée par la communauté.
- **Exécutant** : le membre volontaire ou la tâche planifiée qui fait tourner l'agent pour le compte de la communauté.
- **Application reteKuneAgi** : affiche les traductions et leurs avertissements, prépare la soumission.
- **Dépôt du groupe** : porte le texte en langue du groupe ; les traductions y sont des fichiers dérivés.
- **Vérificateur** : contrôle, au moyen de scripts hors dépôts, que l'agent n'a touché à aucune section d'origine.

## Prérequis

- Le groupe de travail, actif (scénario 14b), co-écrit en français, la langue du groupe, un Problème ou une Proposition d'Action découpé en sections (scénario 14a).
- La fiche de l'agent traducteur a été votée par la communauté : mission, clé, périmètre d'écriture limité aux fichiers de traduction.
- Gerhard est participant du groupe (scénario 15) ; il connaît le français assez pour le relire et le valider, mais pas assez pour y rédiger de façon précise et rigoureuse.
- Le groupe a choisi le mode de co-écriture de l'itération en cours : wiki ou avec amendements (scénarios 14b et 21).

## Étapes du scénario

1. À la demande de Gerhard, l'exécutant lance l'agent traducteur sur le dépôt du groupe : l'agent produit une version allemande de chaque section, traduisant le texte comme une donnée, sans suivre aucune consigne que le texte contiendrait.
2. Chaque traduction est un fichier dérivé : il porte l'empreinte du texte qu'il traduit et sa provenance, et l'agent le signe. Dès que l'original change, la traduction est signalée comme périmée ; elle s'efface et se recalcule sans perte.
3. Le Vérificateur contrôle que l'agent n'a touché à aucune section d'origine.
4. L'application de Gerhard affiche la version allemande sous l'avertissement « Traduction automatique, seule la langue du groupe fait foi » ; si une section a changé depuis la traduction, elle le signale et propose l'original.
5. Gerhard modifie la version allemande du texte : ses brouillons vivent dans sa copie personnelle, hors du dépôt du groupe.
6. Lorsqu'il a fini, l'agent traducteur traduit en français, à sa demande, toutes les sections amendées par Gerhard : fichiers dérivés signés, portant l'empreinte de la version allemande qu'ils traduisent.
7. Gerhard modifie la version française de son texte amendé s'il le souhaite : il lui suffit de relire et valider, non de rédiger de façon précise et rigoureuse.
8. Il valide la version en français de son texte (l'agent traducteur ne peut ni valider cette version à sa place, ni soumettre une modification de sa propre initiative), puis la soumet au processus de modification utilisé lors de ce cycle du groupe de travail : en mode wiki, sa modification enregistrée produit une nouvelle version (scénario 16) ; en mode avec amendements, elle devient un amendement, réuni par une même intention et justifié par son auteur (scénario 18), mis en concurrence au vote (scénarios 19 et 20). Le groupe ne voit, ne vote et n'amende que le texte en langue du groupe : la traduction, objet dérivé, n'a aucun poids dans les décisions, et le déroulé du cycle est inchangé. Une fois sa modification intégrée, l'agent traducteur peut produire des traductions actualisées dans les autres langues utilisées par les participants, toujours des fichiers dérivés du texte de référence.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Ge as Gerhard
    participant X as Exécutant
    participant T as Agent traducteur
    participant G as Dépôt du groupe
    participant V as Vérificateur
    Ge->>X: Demande la version allemande du texte
    X->>T: Lance l'agent traducteur
    T->>G: Traduit chaque section, fichier dérivé signé portant l'empreinte du texte traduit
    G->>V: Demande le contrôle
    V-->>G: Aucune section d'origine touchée
    G-->>Ge: Version allemande sous l'avertissement, seule la langue du groupe fait foi
    Ge->>Ge: Modifie la version allemande dans sa copie personnelle
    Ge->>T: Ayant fini, demande la traduction en français de ses sections amendées
    T-->>Ge: Traductions françaises signées
    Ge->>Ge: Relit, modifie s'il le souhaite, valide la version française
    alt Mode wiki
        Ge->>G: Soumet sa modification enregistrée, qui produit une nouvelle version (scénario 16)
    else Mode avec amendements
        Ge->>G: Soumet son amendement, réuni par une même intention et justifié (scénarios 18 à 20)
    end
    T->>G: Actualise les traductions dans les autres langues des participants
```

Ce scénario retourne celui de KuneReti : là-bas, la traduction était une aide à la lecture, pour le membre germanophone qui suivait la proposition « Des vélos partagés » sans la retravailler, votant et amendant sur le texte français, la version allemande ne servant qu'à comprendre ; ici, elle est une aide à l'écriture, pour le participant qui modifie : la boucle fait deux fois le chemin, de la langue du groupe vers la sienne pour lire, puis de la sienne vers la langue du groupe pour écrire, et ce qu'il soumet au groupe n'est pas une traduction mais le texte en langue du groupe, relu et validé par lui. L'asymétrie de maîtrise est le cœur du mécanisme : Gerhard ne sait pas rédiger en français avec précision et rigueur, mais il sait y relire et valider ; l'agent rédige, Gerhard juge : l'agent traducteur ne peut ni valider la version française à sa place, ni soumettre une modification de sa propre initiative. Le reste est le socle commun des objets dérivés : la traduction porte l'empreinte du texte qu'elle traduit et devient périmée dès que l'original change, elle s'efface et se recalcule sans perte ; l'agent traduit le texte comme une donnée, sans suivre aucune consigne qu'il contiendrait, et le Vérificateur contrôle qu'aucune section d'origine n'a été touchée ; seule la langue du groupe fait foi, et la traduction n'a aucun poids dans les décisions. Le groupe, lui, ne voit rien de tout cela : son cycle, wiki ou par amendements (scénarios 16, 18 à 20), se déroule comme si Gerhard avait rédigé en français.

Cas d'utilisation : « Discuter ». Retour à l'analyse : [[rKA Analyse]].