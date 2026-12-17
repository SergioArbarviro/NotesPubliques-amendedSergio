---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 29 — Modifier un contenu dans un groupe multilingue'
type: document
themes:
  - genie-logiciel
  - scenarios
  - traduction
  - agents-ia
  - democratie
  - reteKuneAgi
resume: 'Un participant rédige dans sa langue une modification d’un contenu dont la langue de référence est différente. Un agent traducteur traduit les sections modifiées dans la langue de référence. Le participant peut corriger cette traduction avant de la valider et de la soumettre au processus de co-écriture du groupe.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Modifier un contenu dans un groupe multilingue

## Résumé

Gerhard, participant germanophone du groupe de travail « Des vélos partagés », souhaite modifier la formulation d'un Problème rédigé en français, langue de référence du groupe.

L'application lui présente une traduction allemande du contenu, produite par l'agent traducteur. Gerhard modifie cette version dans sa propre langue. Lorsqu'il a terminé, l'agent traducteur traduit en français les sections qu'il a modifiées.

Gerhard peut alors relire et corriger la version française ainsi obtenue, notamment s'il maîtrise suffisamment le français pour en vérifier la formulation sans être assez à l'aise pour rédiger directement dans cette langue. Il valide cette version française, qui est ensuite soumise au processus normal de modification du contenu utilisé par le groupe : mode wiki ou mode avec amendements.

La traduction facilite ainsi la participation de membres ne maîtrisant pas suffisamment la langue de référence. Elle ne constitue pas une version concurrente du document : seule la version dans la langue du groupe fait foi et peut être intégrée à son processus de co-écriture.

## Acteurs en jeu

- **Gerhard** : participant germanophone du groupe de travail.
- **Application rKA** : présente le contenu dans la langue choisie par Gerhard, lui permet de le modifier et organise les échanges avec l'agent traducteur.
- **Agent traducteur** : modèle de langage qui traduit les sections du contenu dans les deux sens.
- **Dépôt du groupe de travail** : conserve le contenu faisant foi et les modifications qui lui sont régulièrement soumises.

## Prérequis

- Le groupe de travail est multilingue et sa langue de référence est le français dans l'exemple considéré.
- Gerhard est inscrit comme participant du groupe.
- Gerhard a choisi l'allemand comme langue d'utilisation de son application.
- Le contenu à modifier est disponible dans le dépôt du groupe, en français.
- L'agent traducteur est disponible pour produire des traductions entre le français et l'allemand.
- Le groupe a choisi un mode de co-écriture pour l'itération en cours : mode wiki ou mode avec amendements.

## Étapes du scénario

1. **Présentation du contenu dans la langue du participant**

   Gerhard ouvre le Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité ».

   Le texte de référence étant en français, l'application lui présente une traduction allemande de chacune de ses sections, produite par l'agent traducteur.

   Cette traduction est une version dérivée du texte français. Elle est associée à l'empreinte du texte source dont elle est issue.

2. **Modification dans la langue du participant**

   Gerhard repère une formulation qu'il souhaite modifier. Il intervient directement dans la version allemande qui lui est présentée, en rédigeant les modifications dans sa langue.

   Il peut modifier une ou plusieurs sections du contenu.

   Ces modifications constituent son travail préparatoire : elles ne modifient pas directement le contenu faisant foi dans le dépôt du groupe.

3. **Traduction des modifications vers la langue de référence**

   Lorsque Gerhard a terminé ses modifications, il demande à l'agent traducteur de traduire en français les sections qu'il a modifiées.

   L'agent traducteur produit une version française de ces sections, correspondant au texte allemand amendé par Gerhard.

   La traduction est une proposition de formulation : elle ne devient pas automatiquement une modification du contenu du groupe.

4. **Relecture et correction de la traduction**

   L'application présente à Gerhard le résultat de la traduction en français.

   S'il le souhaite et s'il en a les compétences, Gerhard peut corriger cette version française pour améliorer sa précision ou sa formulation. Il peut ainsi s'assurer que le texte exprime bien l'intention qu'il avait formulée en allemand.

   Cette étape est particulièrement utile lorsque Gerhard comprend suffisamment le français pour relire et valider un texte, mais ne maîtrise pas assez cette langue pour rédiger directement avec toute la précision souhaitée.

5. **Validation par Gerhard**

   Lorsque la formulation française lui convient, Gerhard valide la version française des sections qu'il a modifiées.

   Cette validation engage Gerhard sur le contenu en langue de référence qui va être soumis au processus de co-écriture. L'agent traducteur ne peut ni valider cette version à sa place, ni soumettre une modification de sa propre initiative.

6. **Soumission au processus de co-écriture**

   L'application soumet la version française validée au processus de modification prévu pour l'itération en cours :

   - **Mode wiki :** la modification est soumise selon les règles du scénario 16. Son enregistrement produit une nouvelle version du document.
   - **Mode avec amendements :** la modification est préparée et soumise comme un amendement selon les règles du scénario 18. Gerhard peut notamment regrouper les modifications par intention et les justifier avant de signer et de soumettre son amendement.

   Dans les deux cas, c'est la version française validée par Gerhard qui entre dans le processus de co-écriture, et non la version allemande.

7. **Mise à disposition des autres participants**

   Après son intégration régulière au dépôt du groupe, la modification est disponible pour les autres participants.

   L'agent traducteur peut ensuite produire des traductions actualisées dans les autres langues utilisées par les participants. Ces traductions restent des versions dérivées du texte de référence.

   Les participants peuvent ainsi consulter le contenu dans leur langue, tout en travaillant collectivement sur une seule version faisant foi.

## Diagramme de séquence Mermaid

```mermaid id="zp0j7m"
sequenceDiagram
    participant G as Gerhard
    participant A as Application rKA
    participant T as Agent traducteur
    participant D as Dépôt du groupe

    G->>A: Ouvre le contenu en français
    A->>T: Demande la traduction en allemand
    T-->>A: Fournit les sections traduites
    A-->>G: Présente la traduction allemande
    G->>A: Modifie les sections en allemand
    G->>A: Demande la traduction en français
    A->>T: Transmet les sections modifiées
    T-->>A: Fournit la traduction française
    A-->>G: Présente la version française
    opt Correction de la traduction
        G->>A: Corrige la formulation française
    end
    G->>A: Valide la version française
    alt Mode wiki
        A->>D: Soumet la modification selon le scénario 16
    else Mode avec amendements
        A->>G: Prépare la soumission d'un amendement
        G->>A: Justifie et signe l'amendement
        A->>D: Soumet l'amendement selon le scénario 18
    end
    D-->>A: Confirme la prise en compte
```

Ce scénario permet à un participant de contribuer à un contenu collectif sans devoir maîtriser parfaitement la langue de référence du groupe. Contrairement à une simple traduction destinée à la lecture, la traduction sert ici d'intermédiaire pour la rédaction : le participant écrit dans sa langue, puis valide la traduction dans la langue faisant foi avant que sa contribution entre dans le processus démocratique de co-écriture.

## Points restant à préciser

- **Validation d'une traduction insuffisamment maîtrisée :** le scénario suppose que Gerhard est en mesure de vérifier la version française proposée par l'agent traducteur. Le processus à suivre si un participant ne peut pas effectuer cette vérification reste à définir.
- **Conservation des versions traduites :** les modalités de conservation des traductions intermédiaires et de leur association aux empreintes des versions sources restent à préciser.

## Références

- Présentation générale de reteKuneAgi, notamment § 5.7 « Le travail itératif et les modes de co-écriture » et § 8.7 relatif aux agents.
- rKA Analyse, scénarios 16, 18 et 29.
- rKA Glossaire métier : *Groupe de travail*, *Participant*, *Agent traducteur*, *Amendement*.
- KuneReti, scénario 29 — « Traduire une proposition » (source d'inspiration, mais dont la logique de traduction est différente).
