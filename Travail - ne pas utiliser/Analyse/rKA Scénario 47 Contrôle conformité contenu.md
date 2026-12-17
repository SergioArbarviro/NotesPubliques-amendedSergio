
---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 47 — Contrôler la conformité d’une proposition avant sa soumission'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - cryptographie
  - reteKuneAgi
resume: 'Après le vote d’un groupe en faveur de la publication de son document, des membres tirés au sort contrôlent le respect des principes de la communauté et l’attribution des passages repris d’autres textes. Si les avis défavorables ne représentent pas une majorité simple des avis exprimés, ou si aucun avis n’est déposé, le document est publié. En cas de refus, le groupe reprend son travail dans une nouvelle itération.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Contrôler la conformité d'une proposition avant sa soumission

## Résumé

Le groupe de travail animé par Alice a achevé l'élaboration de son document et a voté en faveur de sa publication, selon le scénario 21.

Avant que le document soit soumis à l'ensemble de la communauté — pour priorisation s'il s'agit d'un Problème, ou pour jugement majoritaire s'il s'agit d'une Proposition d'Action — des membres tirés au sort en contrôlent la conformité.

Ce contrôle porte sur deux aspects :
- le respect des principes de la communauté définis dans sa Charte ;
- la citation des textes dont le document reprend des passages.

L'application compare le document aux contenus déjà publiés et à l'historique du dépôt du groupe, afin de signaler les passages susceptibles d'avoir été repris et de vérifier que leur origine est citée. Les contrôleurs examinent le document, les principes de la Charte et le rapport établi par l'application.

Un avis défavorable doit identifier le passage concerné et préciser le principe enfreint ou le texte repris sans attribution.

Si aucun avis n'est déposé, le document est publié. Il en va de même si les avis défavorables ne représentent pas une majorité simple des avis exprimés. Dans le cas contraire, le document n'est pas publié et le groupe reprend son travail dans une nouvelle itération, avec les paramètres qu'il avait choisis lors du vote ayant abouti à la tentative de publication.

## Acteurs

- Les membres de la communauté tirés au sort pour contrôler la conformité ;
- les participants du groupe de travail ayant élaboré le document ;
- l'application reteKuneAgi ;
- le dépôt du groupe de travail ;
- le dépôt de la communauté.

## Prérequis

- Le groupe de travail a voté en faveur de la publication de son document, conformément au scénario 21.
- Le document est prêt à être soumis à la communauté. Il peut s'agir d'un Problème ou d'une Proposition d'Action.
- La Charte de la communauté définit :
  - les principes auxquels les documents doivent se conformer ;
  - le nombre de contrôleurs de conformité ;
  - la durée du contrôle et le délai laissé aux contrôleurs pour déposer leur avis.
- Les valeurs par défaut définies dans le glossaire métier sont de trois contrôleurs et dix jours.
- Le dépôt du groupe contient le document et son historique, qui permettent notamment d'identifier les contributions et les passages repris de versions antérieures.
- Le contrôle est effectué par des membres tirés au sort, autres que les participants du groupe ayant élaboré le document.

## Déroulement

1. **Ouverture du contrôle**

   Le vote du groupe en faveur de la publication déclenche le contrôle de conformité. Tant que celui-ci n'est pas achevé, le document n'est pas encore soumis à l'ensemble de la communauté.

2. **Tirage au sort des contrôleurs**

   L'application tire au sort le nombre de contrôleurs défini par la Charte, parmi les membres de la communauté qui ne participent pas au groupe ayant élaboré le document.

3. **Analyse automatique des reprises**

   L'application compare le document aux contenus déjà publiés et à l'historique du dépôt du groupe. Elle identifie les passages susceptibles d'avoir été repris d'autres textes et vérifie si leur origine est citée.

   Cette comparaison est un traitement automatisé des textes. Elle produit un rapport destiné à faciliter le travail des contrôleurs ; elle ne constitue pas à elle seule une décision de conformité.

4. **Mise à disposition des éléments de contrôle**

   L'application met à la disposition de chaque contrôleur :
   - le document soumis au contrôle ;
   - les principes de la communauté définis dans la Charte ;
   - le rapport d'analyse des passages susceptibles d'avoir été repris.

5. **Examen par les contrôleurs**

   Chaque contrôleur examine le document et le rapport. Il vérifie :
   - que le document respecte les principes de la communauté ;
   - que les passages repris d'autres textes sont correctement attribués à leurs sources.

   Les contrôleurs ne jugent pas l'opportunité de la proposition, sa pertinence par rapport aux besoins de la communauté ou la qualité de la solution proposée. Ces questions relèvent des processus ultérieurs de priorisation des Problèmes et de sélection des Propositions d'Action.

6. **Dépôt des avis**

   Chaque contrôleur dépose un avis signé dans le dépôt de la communauté.

   Un avis défavorable doit obligatoirement :
   - identifier le passage du document concerné ;
   - préciser le principe de la Charte qui n'est pas respecté, ou le texte repris dont la source n'est pas citée.

7. **Clôture du contrôle**

   À l'échéance définie par la Charte, l'application examine les avis déposés :
   - si aucun avis n'a été déposé, le document est publié ;
   - si les avis défavorables ne représentent pas une majorité simple des avis exprimés, le document est publié ;
   - si les avis défavorables représentent une majorité simple des avis exprimés, le contrôle échoue et le document n'est pas publié.

8. **Publication ou reprise du travail**

   Si le contrôle est satisfaisant, le document est publié et soumis au processus collectif correspondant :
   - un Problème est soumis à la priorisation par les Jetons de Priorité ;
   - une Proposition d'Action est soumise au Jugement Majoritaire.

   Si le contrôle échoue, le document n'est pas publié. Le groupe reprend son travail dans une nouvelle itération. Il utilise alors les paramètres de cette itération — notamment sa durée et son mode de travail — qu'il avait choisis lors du vote ayant abouti à la tentative de publication du document.

## Diagramme de séquence

```mermaid id="f1s0h1"
sequenceDiagram
    participant P as Participants du groupe
    participant A as Application rKA
    participant D as Dépôt du groupe
    participant C as Dépôt de communauté
    participant K as Contrôleurs tirés au sort

    P->>A: Vote en faveur de la publication (scénario 21)
    A->>A: Tire au sort les contrôleurs
    A->>D: Compare le document aux contenus publiés et à l'historique
    D-->>A: Fournit le document et son historique
    A->>C: Met à disposition le document et le rapport de reprises
    C-->>K: Transmet le document, la Charte et le rapport

    K->>K: Examine la conformité du document
    K->>C: Dépose un avis signé
    Note over K,C: Tout avis défavorable doit identifier le passage et la règle enfreinte

    A->>A: Attend l'échéance du contrôle
    A->>A: Examine les avis déposés

    alt Aucun avis ou pas de majorité simple d'avis défavorables
        A->>C: Enregistre la publication du document
        Note over A,C: Soumission à la priorisation ou au Jugement Majoritaire
    else Majorité simple d'avis défavorables
        A->>C: Enregistre le refus et ses motifs
        A-->>P: Informe du refus et des motifs
        Note over P: Reprise du travail dans une nouvelle itération avec les paramètres déjà choisis (scénario 21)
    end
```

## Conclusion

Le contrôle de conformité intervient après le vote du groupe en faveur de la publication et avant la soumission du document à l'ensemble de la communauté.

Il est effectué par des membres tirés au sort, qui vérifient le respect des principes de la Charte et l'attribution des passages repris d'autres textes. L'application facilite ce travail en signalant automatiquement les reprises potentielles.

Le contrôle ne porte pas sur l'opportunité ou la qualité de la proposition : ces questions sont laissées aux processus démocratiques de priorisation et de sélection.

Le document est publié si aucun avis n'est déposé ou si les avis défavorables ne représentent pas une majorité simple des avis exprimés. Dans le cas contraire, le document est refusé et le groupe reprend son travail dans une nouvelle itération, avec les paramètres qu'il avait choisis lors du vote ayant conduit à la tentative de publication.

## Points restant à préciser

1. **Clôture sans horloge centrale** : l'analyse de reteKuneAgi ne fournit pas de solution permettant de déterminer de manière univoque et incontestable la fin du délai de contrôle en l'absence d'horloge centrale. Le mécanisme de publication en cas d'absence d'avis ne peut donc pas être appliqué de façon déterministe dans cette hypothèse.
2. **Contrôle des reprises** : les modalités techniques de comparaison des textes et la manière dont les contrôleurs exploitent le rapport automatisé restent à préciser.

## Références

- Présentation générale de reteKuneAgi : §§ 4.2 (catégories de documents), 4.4 (première contribution) et 5.7 (travail par itérations).
- Analyse succincte de reteKuneAgi : scénarios 21 et 47.
- Glossaire métier : Charte, Dépôt, Contrôleur de conformité.
- KuneReti Scénario 47 — Contrôler la conformité d'une proposition avant sa soumission.
