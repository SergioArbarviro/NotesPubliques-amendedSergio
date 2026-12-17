---
statut: brouillon
para: projet
domaines:
  - recherche
auteurs:
  - Sergio Arbarviro
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: rKA Scénario 40 : Suspendre et rétablir les droits d'un membre
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - gouvernance
  - reteKuneAgi
resume: La Coopérative des Tilleuls réserve le droit de vote aux membres dont la cotisation est à jour. La date de fin de validité de la cotisation est inscrite dans la fiche du membre, soit par le trésorier élu, soit par l'application où le paiement est effectué. Chaque application et le vérificateur en tirent les conséquences : les droits de vote sont suspendus à l'échéance, puis rétablis après renouvellement de la cotisation.
schema_version: 1
langue: fr
metadata_verifiees: false
---

# rKA Scénario 40 : Suspendre et rétablir les droits d'un membre

## Résumé

La Coopérative des Tilleuls réserve le droit de vote aux membres dont la cotisation est à jour.

Alice a payé sa cotisation annuelle. La date de fin de validité de celle-ci est inscrite dans sa fiche de membre, sous la signature du trésorier élu ou de l'application où le paiement a été effectué.

À l'approche de cette échéance, l'application d'Alice l'en avertit. Si la date de fin de validité est dépassée sans renouvellement de la cotisation, ses droits de vote sont suspendus : elle ne peut plus voter dans les scrutins qui s'ouvrent après cette échéance. Elle conserve toutefois ses autres droits de membre, notamment celui de lire les contenus, de contribuer et de discuter.

Lorsqu'Alice renouvelle sa cotisation, une nouvelle date de fin de validité est inscrite dans sa fiche, sous la signature du trésorier ou de l'application de paiement. Ses droits de vote sont alors rétablis.

La suspension et le rétablissement ne nécessitent pas de décision collective supplémentaire : chaque application et le vérificateur interprètent les informations signées figurant dans la fiche de membre.

## Acteurs en jeu

- **Alice** : membre dont les droits de vote sont conditionnés au paiement d'une cotisation.
- **Trésorier** : membre élu chargé, entre autres, d'attester le paiement d'une cotisation et d'inscrire la date de fin de validité correspondante.
- **Application de paiement** : application externe à reteKuneAgi dans laquelle Alice règle sa cotisation ; elle peut également inscrire la date de fin de validité dans la fiche de membre.
- **Dépôt de la communauté** : contient les fiches de membres et les dates de validité qui y sont inscrites.
- **Application reteKuneAgi d'Alice** : avertit Alice de l'approche de l'échéance et tient compte de la validité de sa cotisation pour lui permettre ou non de voter.
- **Vérificateur** : vérifie la validité des écritures et des signatures et refuse les bulletins de vote qui ne satisfont pas aux conditions définies par la Charte.

## Prérequis

- La Charte de la Coopérative des Tilleuls prévoit que le droit de vote est réservé aux membres à jour de leur cotisation.
- La Charte précise la périodicité de la cotisation et les modalités de calcul de sa date de fin de validité.
- Le rôle de trésorier a été attribué par scrutin, conformément au scénario 06.
- Alice est membre de la Coopérative des Tilleuls.
- Alice a payé sa cotisation pour la période en cours.

## Étapes du scénario

1. **Enregistrement du paiement et de la date de validité.** Lorsqu'Alice règle sa cotisation, la date de fin de validité correspondante est inscrite dans sa fiche de membre. Cette inscription est effectuée soit manuellement par le trésorier, soit automatiquement par l'application dans laquelle le paiement a été réalisé. Dans les deux cas, l'inscription est signée par son auteur.

2. **Avertissement avant l'échéance.** À l'approche de la date de fin de validité, l'application d'Alice l'avertit que sa cotisation doit être renouvelée pour qu'elle conserve son droit de vote. Le délai de cet avertissement est celui prévu par la Charte.

3. **Expiration de la cotisation.** La date de fin de validité est dépassée et aucune nouvelle date n'a été inscrite dans la fiche d'Alice.
   
   - **Avec serveur de temps central :** le logiciel compare la date courante fournie par le serveur de temps à la date de fin de validité inscrite dans la fiche. Il en déduit que les droits de vote d'Alice sont suspendus.
   - *Sans serveur de temps central :* aucune solution n'est identifiée à ce stade pour détecter de façon fiable et univoque le dépassement de la date de fin de validité.

4. **Application de la suspension.** À partir de cette échéance, les applications et le vérificateur refusent les bulletins de vote signés par Alice pour les scrutins qui s'ouvrent après la fin de validité de sa cotisation. Alice n'est plus inscrite dans le corps électoral de ces scrutins. Elle conserve ses autres droits de membre : elle peut continuer à lire les contenus, à contribuer et à discuter. Si elle exerce un mandat, celui-ci est suspendu, mais non perdu.

5. **Renouvellement de la cotisation.** Alice règle sa nouvelle cotisation, hors de reteKuneAgi. L'application de paiement peut alors inscrire directement dans sa fiche la nouvelle date de fin de validité. Si cette opération n'est pas automatisée, Alice transmet la preuve de son paiement au trésorier, qui inscrit cette nouvelle date sous sa signature.

6. **Rétablissement des droits.** À la synchronisation suivante, les applications et le vérificateur prennent en compte la nouvelle date de fin de validité. Les droits de vote d'Alice sont rétablis. Elle peut participer aux scrutins qui s'ouvrent après cette mise à jour. Si elle exerçait un mandat avant la suspension, celui-ci est également rétabli.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    actor Alice
    participant P as Application de paiement
    participant T as Trésorier
    participant D as Dépôt de la communauté
    participant A as Application d'Alice
    participant V as Vérificateur

    alt Enregistrement manuel
        Alice->>T: Paie sa cotisation
        T->>D: Inscrit la date de fin de validité, sous sa signature
    else Enregistrement automatisé
        Alice->>P: Paie sa cotisation
        P->>D: Inscrit la date de fin de validité, sous sa signature
    end

    A->>Alice: Avertit de l'approche de l'échéance

    Note over D,V: La date de fin de validité est dépassée

    opt Avec serveur de temps central
        A->>D: Consulte la date de fin de validité
        A->>A: Constate l'expiration de la cotisation
        Note over A,V: Les droits de vote sont suspendus
        Alice->>D: Soumet un bulletin de vote
        D->>V: Demande la vérification du bulletin
        V-->>D: Refuse le bulletin
    end

    Alice->>P: Renouvelle sa cotisation

    alt Enregistrement automatisé
        P->>D: Inscrit la nouvelle date de fin de validité, sous sa signature
    else Enregistrement manuel
        Alice->>T: Informe du paiement
        T->>D: Inscrit la nouvelle date de fin de validité, sous sa signature
    end

    Note over A,V: Synchronisation suivante
    A->>D: Consulte la nouvelle date de fin de validité
    A->>Alice: Informe du rétablissement du droit de vote
    Note over A,V: Les droits de vote et le mandat éventuel sont rétablis
```

## Conclusion

La suspension et le rétablissement des droits de vote reposent sur une information signée, la date de fin de validité de la cotisation, inscrite dans la fiche de membre.

Cette règle permet de distinguer le droit de vote des autres droits attachés à la qualité de membre : l'expiration de la cotisation suspend le premier sans supprimer les seconds.

Le mécanisme peut être manuel, par intervention du trésorier, ou automatisé, par l'application de paiement. En revanche, la détection automatique de l'expiration suppose une référence temporelle commune : sans serveur de temps central, aucune solution n'est identifiée à ce stade.

## Références

- Présentation générale de reteKuneAgi.
- rKA Analyse, scénario 40 : Suspendre et rétablir les droits d'un membre.
- rKA Glossaire métier.
- KR Scénario 40 : Suspendre et rétablir les droits d'un membre.
- rKA Scénario 06 : Attribuer un rôle par scrutin.
