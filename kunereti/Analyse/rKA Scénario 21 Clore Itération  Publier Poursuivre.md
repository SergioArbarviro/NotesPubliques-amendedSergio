---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 21 — Clore l’itération : publier ou continuer'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - cryptographie
  - reteKuneAgi
resume: 'À la fin d’une itération, les participants votent simultanément sur la publication du document ou la poursuite du travail, la durée de l’itération suivante et son mode de travail. Si le groupe choisit de continuer, ou si le contrôle de conformité refuse la publication, la nouvelle itération utilise les paramètres déterminés par ces votes. Le groupe n’est clôturé qu’après acceptation de la publication par les contrôleurs et attribution mutuelle des notes de comportement coopératif.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Clore l'itération : publier ou continuer

## Résumé

Le groupe de travail animé par Alice vient de terminer une itération de modification d’un document, qui peut être un Problème ou une Proposition d’Action.

À la fin de chaque itération, les participants votent simultanément sur trois questions :

1. Publier le document ou continuer le travail, à la majorité simple. En cas d’égalité, la poursuite du travail est retenue.
2. La durée de la prochaine itération, selon le Jugement Majoritaire.
3. Le mode de travail de la prochaine itération (mode wiki ou mode avec amendements), à la majorité simple. En cas d’égalité, le mode avec amendements est retenu.

Les trois scrutins se déroulent pendant la même période. Les participants ne connaissent pas le résultat du vote sur la publication ou la poursuite avant d’avoir également voté sur la durée et le mode de la prochaine itération.

Si le groupe choisit de continuer, une nouvelle itération commence avec les paramètres retenus. S’il choisit de publier, le document est soumis au contrôle de conformité du scénario 47.

Si les contrôleurs acceptent la publication, les participants s’attribuent mutuellement des notes de comportement coopératif selon le scénario 45. Ce n’est qu’après cette attribution que le groupe est clôturé et que le nombre de groupes de travail auxquels participe chaque membre est diminué de un.

Si les contrôleurs refusent la publication, le groupe reprend son travail dans une nouvelle itération, avec la durée et le mode déterminés lors des scrutins simultanés initiaux.

## Acteurs

- Alice, Bob et les autres participants du groupe de travail.
- Application reteKuneAgi.
- Dépôt du groupe de travail.
- Dépôt de communauté.
- Vérificateur logiciel.
- Membres tirés au sort pour le contrôle de conformité.

## Prérequis

- Le groupe de travail est actif et l’itération en cours arrive à son terme.
- Le document travaillé est un Problème ou une Proposition d’Action.
- Les amendements ont été traités et le dépouillement du scénario 20 a produit une nouvelle version du document.
- La Charte définit les règles des scrutins, les durées possibles et les modes de travail disponibles.
- Le groupe dispose d’un mode de travail pour l’itération qui vient de s’achever.

## Déroulement

1. **Clôture de l’itération de travail**

   À l’échéance de l’itération, l’application dispose de la nouvelle version du document produite selon le scénario 20. Cette version constitue la version sur laquelle porte la décision de publication ou de poursuite.

2. **Ouverture simultanée des trois scrutins**

   L’application ouvre simultanément les trois scrutins suivants :

   - publication du document ou poursuite du travail, par vote à la majorité simple ;
   - durée de la prochaine itération, par Jugement Majoritaire ;
   - mode de travail de la prochaine itération (wiki ou avec amendements), par vote à la majorité simple.

   En cas d’égalité dans le scrutin sur la publication, la poursuite du travail est retenue. En cas d’égalité dans le scrutin sur le mode de travail, le mode avec amendements est retenu.

3. **Vote et dépouillement**

   Les participants votent sur les trois questions pendant la même période. Ils ne connaissent pas le résultat du scrutin sur la publication ou la poursuite avant la clôture des trois scrutins.

   À la clôture, l’application dépouille les trois scrutins et communique simultanément leurs résultats aux participants.

4. **Enregistrement des paramètres de la prochaine itération**

   L’application enregistre la durée et le mode de travail retenus pour la prochaine itération, indépendamment du résultat du scrutin sur la publication ou la poursuite.

   Ces paramètres seront utilisés si le groupe décide de continuer immédiatement ou si les contrôleurs refusent ultérieurement la publication du document.

5. **Poursuite directe du travail**

   Si le groupe a voté pour poursuivre le travail, l’application démarre une nouvelle itération avec la durée et le mode de travail déterminés par les deux scrutins correspondants.

   La nouvelle itération prend pour point de départ la version du document produite à la fin de l’itération précédente.

6. **Soumission au contrôle de conformité**

   Si le groupe a voté en faveur de la publication, l’application soumet le document au contrôle de conformité décrit dans le scénario 47.

   Les membres tirés au sort examinent le respect des principes de la communauté et la citation des textes dont le document reprend des passages. Ils ne jugent ni l’opportunité ni la qualité du document.

7. **Décision des contrôleurs**

   Si le contrôle est satisfaisant, le document est publié. Un Problème est alors soumis à la priorisation par Jetons de Priorité ; une Proposition d’Action est soumise au Jugement Majoritaire.

   Si le contrôle est défavorable, le document n’est pas publié. Le groupe reprend son travail dans une nouvelle itération, avec la durée et le mode de travail déterminés lors des trois scrutins simultanés initiaux, conformément au scénario 47. Le groupe n’est pas clôturé.

8. **Appréciation mutuelle et clôture effective du groupe**

   Lorsque la publication a été acceptée par les contrôleurs au terme du scénario 47, les participants s’attribuent mutuellement une note de comportement coopératif, selon le scénario 45.

   **Après cette attribution mutuelle**, le groupe est clôturé et le nombre de groupes de travail auxquels participe chacun de ses membres est diminué de un. Cette diminution libère, le cas échéant, une place permettant à chaque membre de rejoindre un autre groupe de travail.

   En cas de refus de publication par les contrôleurs, ces opérations ne sont pas effectuées : le groupe reste actif et reprend son travail dans une nouvelle itération.

## Diagramme de séquence

```mermaid
sequenceDiagram
    participant P as Participants
    participant A as Application rKA
    participant D as Dépôt du groupe
    participant C as Dépôt de communauté
    participant V as Contrôleurs

    A->>D: Enregistre la nouvelle version du document (scénario 20)
    A->>P: Ouvre simultanément les trois scrutins

    Note over P,A: Publication ou poursuite : majorité simple
    Note over P,A: Durée de la prochaine itération : Jugement Majoritaire
    Note over P,A: Mode de travail : majorité simple

    P->>A: Vote sur les trois questions
    A->>A: Attend la clôture des trois scrutins
    A->>A: Dépouille les trois scrutins
    A-->>P: Communique les trois résultats

    A->>D: Enregistre la durée et le mode de travail retenus

    alt Poursuite du travail retenue
        A->>D: Démarre une nouvelle itération avec les paramètres retenus
        Note over P,D: Le document précédent constitue le point de départ
    else Publication retenue
        A->>V: Soumet le document au contrôle de conformité (scénario 47)
        V->>V: Contrôle de conformité

        alt Publication acceptée
            V-->>A: Accepte la publication
            A->>C: Publie le document
            Note over A,C: Problème : priorisation ; Proposition d'Action : Jugement Majoritaire
            P->>P: Attribution mutuelle des notes (scénario 45)
            A->>C: Clôture le groupe et diminue de un le nombre de groupes de chaque participant
        else Publication refusée
            V-->>A: Refuse la publication et communique les motifs
            A->>D: Démarre une nouvelle itération avec les paramètres retenus
            Note over P,D: Le groupe reprend le travail (scénario 47)
        end
    end
```

## Conclusion

La fin d’une itération donne lieu à trois scrutins simultanés : publication ou poursuite, durée de l’itération suivante et mode de travail de celle-ci. Les résultats ne sont communiqués qu’après la clôture des trois scrutins.

Si le groupe choisit de poursuivre, ou si les contrôleurs refusent la publication, une nouvelle itération commence avec les paramètres déterminés par ces scrutins.

La clôture du groupe n’intervient qu’après acceptation de la publication par les contrôleurs, puis attribution mutuelle des notes de comportement coopératif par les participants. Le nombre de groupes de travail de chaque participant est alors diminué de un.

## Points restant à préciser

- **Clôture des scrutins sans horloge centrale :** déterminer comment fixer de manière univoque et incontestable la date de fin des scrutins.

## Références

- Présentation générale de reteKuneAgi.
- Analyse succincte de reteKuneAgi : scénarios 14b, 19, 20, 21, 45 et 47.
- Glossaire métier de reteKuneAgi : Groupe de travail, Participant, Itération, Mode wiki, Mode avec amendements, Jugement Majoritaire, Note de Comportement Coopératif.
- KuneReti, scénario 21 — Clore l’itération : publier ou continuer.
