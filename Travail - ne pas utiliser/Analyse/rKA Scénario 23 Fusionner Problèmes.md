---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 23 — Fusionner deux Problèmes concurrents'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - cryptographie
  - reteKuneAgi
resume: 'Scénario de fusion de deux Problèmes concurrents ayant un ancêtre commun : reprise des sections identiques, transformation des divergences en amendements concurrents, puis départage par Jugement Majoritaire au sein d’un nouveau groupe de travail indépendant.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Fusionner deux Problèmes concurrents

## Résumé

Deux formulations concurrentes d'un même Problème concernant le stationnement des vélos ont été publiées dans la communauté. Elles se partagent les Jetons de Priorité attribués par les membres.

Émile propose de les réunir au sein d'un nouveau groupe de travail. Les deux dépôts ont un ancêtre commun, car l'un des Problèmes a été obtenu par duplication de l'autre. Le nouveau groupe est constitué à partir de ces deux dépôts : les sections identiques sont reprises directement, tandis que les sections divergentes sont présentées côte à côte et transformées en amendements concurrents.

Les participants du nouveau groupe examinent ces amendements lors de sa première itération et les départagent par Jugement Majoritaire. Le groupe poursuit ensuite son travail sur une formulation commune du Problème.

Les deux groupes d'origine et leurs dépôts restent indépendants et consultables.

## Acteurs en jeu

- **Émile** : membre qui propose la fusion et ouvre le nouveau groupe de travail.
- **L'application reteKuneAgi** : elle compare les deux dépôts, prépare le dépôt de fusion et recense le nouveau groupe.
- **Les deux dépôts d'origine** : ils contiennent les deux versions concurrentes du Problème et leur historique.
- **Le dépôt du groupe de fusion** : il contient le nouveau Problème, les amendements concurrents et l'historique de la fusion.
- **Les participants des deux groupes d'origine** : ils sont invités à rejoindre le nouveau groupe de travail.
- **Les participants du groupe de fusion** : ils examinent les amendements et poursuivent l'élaboration du Problème commun.

## Prérequis

- Deux Problèmes portant sur une même situation ont été publiés dans la communauté.
- Les deux Problèmes ont un ancêtre commun identifiable, notamment parce que l'un des groupes a été constitué par duplication du dépôt de l'autre (scénario 22).
- Les deux Problèmes se partagent les Jetons de Priorité attribués par les membres.
- Émile est membre de la communauté et participe à moins de cinq groupes de travail.
- Les deux dépôts d'origine sont accessibles en lecture à Émile.

## Étapes du scénario

1. **Choisir de fusionner deux Problèmes concurrents.**

   Émile consulte l'un des deux Problèmes et choisit l'option « Fusionner avec un autre Problème ».

   Il désigne le second Problème avec lequel il souhaite le fusionner.
2. **Comparer les deux dépôts à partir de leur ancêtre commun.**

   L'application récupère les deux dépôts et identifie leur ancêtre commun.

   Elle compare les versions des sections des deux Problèmes en tenant compte de cet ancêtre, afin de distinguer :
   - les sections dont le contenu est identique dans les deux versions ;
   - les sections dont le contenu diverge.
3. **Créer le nouveau dépôt de groupe de fusion.**

   L'application crée un nouveau dépôt de groupe de travail, distinct des deux dépôts d'origine.

   Elle prépare le document initial du nouveau groupe :
   - les sections identiques des deux Problèmes sont reprises telles quelles ;
   - pour chaque section divergente, le texte de l'ancêtre commun est conservé comme texte d'origine ;
   - deux amendements concurrents sont créés pour cette section, correspondant respectivement aux versions produites par chacun des deux groupes d'origine.

   Chaque amendement conserve une référence vers le dépôt et le groupe d'origine dont provient la version correspondante.
4. **Créer et recenser le nouveau groupe de travail.**

   Le nouveau dépôt est associé à une notice propre au groupe de fusion.

   Émile en est le premier participant. L'application recense le nouveau groupe dans le dépôt de communauté.

   Le nouveau groupe est destiné à travailler en mode avec amendements, afin que les versions divergentes soient soumises au Jugement Majoritaire dès sa première itération.
5. **Inviter les participants des deux groupes d'origine.**

   L'application informe les participants des deux groupes d'origine de la création du groupe de fusion et leur propose de le rejoindre.

   Les membres qui souhaitent participer s'inscrivent selon les modalités du scénario 15.

   Le nouveau groupe ne peut accueillir que douze participants au maximum par défaut. Les demandes d'inscription sont donc traitées dans cette limite, selon les règles ordinaires d'admission dans un groupe de travail.
6. **Activer le groupe de fusion.**

   Le groupe devient actif lorsque le nombre de participants requis est atteint, conformément aux règles du scénario 14b.

   Les participants peuvent alors commencer à travailler sur le Problème commun.
7. **Départager les versions divergentes lors de la première itération.**

   Les participants examinent les amendements concurrents créés pour chaque section divergente.

   Lors de la première itération, les versions concurrentes sont soumises au Jugement Majoritaire, texte d'origine compris, conformément aux scénarios 19 et 20.

   Les amendements retenus sont appliqués au document pour produire une nouvelle version du Problème.
8. **Poursuivre le travail collectif sur le Problème fusionné.**

   Le groupe poursuit le cycle ordinaire de travail par itérations, selon les modalités des scénarios 18 à 21.

   Le Problème résultant de la fusion pourra ainsi être amendé, puis soumis au vote de publication du groupe.
9. **Conserver les deux Problèmes d'origine.**

   Les deux dépôts d'origine restent consultables et ne sont pas modifiés par l'opération de fusion.

   Leurs groupes respectifs décident eux-mêmes de les archiver ou non. La création du groupe de fusion ne provoque donc ni la suppression ni la clôture automatique des groupes d'origine.

## Diagramme de séquence Mermaid
```
sequenceDiagram
    participant E as Émile
    participant A as Application rKA
    participant D as Deux dépôts d'origine
    participant N as Dépôt du groupe de fusion
    participant P as Participants des deux groupes
    participant C as Dépôt de communauté

    E->>A: Demande la fusion de deux Problèmes
    A->>D: Récupère les deux dépôts
    A->>A: Compare les versions depuis l'ancêtre commun
    A->>N: Reprend les sections identiques
    A->>N: Conserve l'ancêtre et crée deux amendements par section divergente
    A->>N: Inscrit Émile comme premier participant
    A->>C: Recense le nouveau groupe
    A-->>P: Invite les participants des deux groupes d'origine
    P->>N: Rejoignent le groupe selon le scénario 15
    Note over N,P: Activation lorsque le quorum est atteint
    P->>N: Votent les amendements concurrents au Jugement Majoritaire
    N->>N: Produit une nouvelle version du Problème
    Note over D,N: Les deux dépôts d'origine restent indépendants
```

## Conclusion

La fusion permet de réunir deux formulations concurrentes d'un même Problème au sein d'un nouveau groupe de travail, sans imposer la disparition de l'une ou l'autre des formulations d'origine.

L'ancêtre commun fournit une base de comparaison objective : les sections identiques sont conservées, tandis que les divergences deviennent des amendements concurrents. Les participants du nouveau groupe les départagent démocratiquement par Jugement Majoritaire.

Le nouveau groupe dispose de son propre dépôt et de son propre historique. Les deux groupes d'origine conservent leurs dépôts et restent libres de poursuivre ou d'archiver leur travail.

## Références

- Présentation générale de reteKuneAgi :
  - § 5.4 — Les groupes de travail ;
  - § 5.7 — Le travail par itérations.
- rKA Analyse :
  - Scénario 14b — Ouvrir un groupe de travail ;
  - Scénario 15 — Rejoindre ou quitter un groupe de travail ;
  - Scénario 18 — Préparer et soumettre un amendement ;
  - Scénario 19 — Voter les amendements au Jugement Majoritaire ;
  - Scénario 20 — Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version ;
  - Scénario 21 — Clore l'itération : publier ou continuer ;
  - Scénario 22 — Dupliquer une proposition ;
  - Scénario 23 — Fusionner deux Problèmes concurrents.
- rKA Glossaire métier :
  - Problème ;
  - Section ;
  - Groupe de travail ;
  - Participant ;
  - Dépôt ;
  - Amendement ;
  - Itération ;
  - Mode avec amendements ;
  - Jugement majoritaire.
- KuneReti :
  - Scénario 23 — Fusionner deux propositions concurrentes.