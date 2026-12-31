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
titre: 'rKA Scénario 40 : Suspendre et rétablir les droits d''un membre'
type: document
themes:
- genie-logiciel
- scenarios
- gouvernance
- workflow
- kuneagi
resume: 'Scénario des droits conditionnels : une communauté peut lier le droit de vote à une condition (cotisation, part sociale) ou le suspendre par sanction ; la date de fin de validité, inscrite dans la fiche du membre par l''application où s''effectue le paiement ou par le trésorier élu, est lue par chaque application et par le vérificateur, qui en tirent les conséquences. Les suspensions et rétablissements produisent une liste électorale dérivée et hachée, hors suspendus. La copie du membre suspendu reste active et C est inchangé.'
schema_version: 1
uid: 01M9ZEGR40811HXH41BAZEP4EC
date_creation: 2026-12-05
langue: fr
date_modification: 2026-12-31
metadata_verifiees: false
---

# **Suspendre et rétablir les droits d'un membre**

## Résumé

La Coopérative des Tilleuls réserve le vote aux membres à jour de leur cotisation. Celle d'Alice est échue \[Cet événement est détecté parce que le logiciel tournant sur le dépôt de la communauté compare la date courante fournie par l'horloge centrale à celle de fin de validité de la cotisation d'Alice / *pas de solution identifiée pour détecter cette fin de validité de cotisation sans horloge*\] : ses droits de vote sont suspendus, puis rétablis dès qu'elle a payé. Cela est manuel ou automatisé : la date de validité est inscrite dans la fiche d'Alice par l'application où s'effectue le paiement ou par le trésorier élu, et chaque application en tire la conséquence.

Chaque suspension ou rétablissement produit, pour les calculs suivants, une liste électorale dérivée des membres susceptibles de voter, sérialisée sous forme canonique et identifiée par empreinte selon [[rKA Dossiers de calcul et seuils entiers]]. Les membres suspendus en sont exclus. Lorsque la suspension résulte automatiquement d'une date, la vue de calcul contient la référence temporelle exacte et sa source signée, sans écriture rétroactive. Les dossiers clos conservent leurs anciennes références.

La suspension des droits de vote d'Alice conserve son unique copie inscrite et active dans le registre des copies. Elle ne change ni la version du registre ni `C`, et la copie peut continuer à attester techniquement une vue. Alice reste en revanche exclue du corps électoral démocratique. Une suspension technique de la copie pour faute serait un cas distinct, certifié séparément selon [[rKA Coordination des vues et certificats de quorum]] ; une copie simplement hors ligne demeure en outre comptée dans `C`.

## Acteurs en jeu

- **Alice** : la membre concernée, dont les droits de vote sont suspendus puis rétablis.
- **Application où s'effectue le paiement** : inscrit la date de fin de validité dans la fiche d'Alice (inscription automatisée).
- **Trésorier** : membre élu à ce rôle, qui inscrit la date sous sa signature (inscription manuelle).
- **Dépôt de communauté** : porte les fiches de membres, dont celle d'Alice avec sa date de fin de validité.
- **Applications** : celles de tous les membres, qui lisent la date et en tirent la conséquence.
- **Vérificateur** : les scripts de contrôle, hébergés hors des dépôts, qui cessent d'accepter les bulletins d'une membre suspendue.

## Prérequis

- La charte définit les statuts de membre et leurs conditions : par exemple membre ordinaire, qui contribue et discute, et coopérateur, qui vote, à condition de détenir une part sociale et d'être à jour de sa cotisation annuelle (glossaire : « Statut de membre », un droit peut être suspendu et rétabli). Elle précise la périodicité de la cotisation, le calcul de sa date de fin de validité et le délai d'avertissement avant échéance.
- Le paiement a lieu hors des dépôts ; seule son inscription dans la fiche est manuelle (trésorier) ou automatisée (application où s'effectue le paiement).
- Le rôle de trésorier a été pourvu par scrutin, ou la charte prévoit l'inscription automatisée par l'application où s'effectue le paiement.

## Étapes du scénario

1. À l'encaissement de la cotisation d'Alice, la date de fin de validité est inscrite dans sa fiche de membre : par l'application où s'effectue le paiement (inscription automatisée) ou par le trésorier élu (inscription manuelle, sous sa signature) ; dans les deux cas, l'inscription est signée par son auteur.
2. Quelques semaines avant cette date (le délai d'avertissement fixé par la charte), l'application d'Alice l'en avertit, en comparant sur son appareil la date courante, fournie par l'horloge centrale, à celle de fin de validité portée par sa fiche.
3. La date passe sans renouvellement. Aucun acte n'est nécessaire : le logiciel tournant sur le dépôt de la communauté compare la date courante fournie par l'horloge centrale à celle de fin de validité de la cotisation d'Alice \[*pas de solution identifiée pour détecter cette fin de validité de cotisation sans horloge*\] ; toutes les applications et le vérificateur lisent la date et cessent d'accepter les bulletins d'Alice. Elle n'est plus inscrite dans le corps électoral des scrutins qui s'ouvrent. Son unique copie reste néanmoins inscrite et active dans le registre technique, qui conserve la même version et le même `C` ; elle peut continuer à attester une vue, sans rétablir les droits démocratiques d'Alice.
4. Alice continue de lire, de contribuer et de discuter. Si elle exerce un mandat, il est suspendu, pas perdu.
5. Elle paie sa cotisation, hors des dépôts. La nouvelle date de fin de validité est inscrite dans sa fiche, par l'application où s'effectue le paiement ou, si l'inscription n'est pas automatisée, sous la signature du trésorier élu, à qui Alice transmet la preuve de son paiement.
6. À la synchronisation suivante, Alice vote de nouveau : elle participe aux scrutins qui s'ouvrent après cette mise à jour, et son mandat est rétabli.
7. Une sanction suit le même chemin, avec une autre origine : elle est prononcée par l'instance de médiation élue, et inscrite dans la fiche avec sa date de fin.
8. Un membre ordinaire qui veut devenir coopérateur garde son pseudonyme ; en mode d'admission robuste, il s'appuie sur la vérification d'identité passée lors de son admission (scénario 3b) ; en mode léger, la communauté ne dispose d'aucun moyen de vérifier son identité, et la charte décide ce qu'elle exige du coopérateur.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant P as Application de paiement ou trésorier
    participant C as Dépôt de communauté
    participant A as Application d'Alice
    participant Al as Alice
    participant V as Vérificateur
    P->>C: Inscrit la date de fin de validité, signée
    A->>Al: Avertit de l'échéance proche (horloge centrale)
    Al->>C: Dépose un bulletin
    C->>V: Demande le contrôle
    V-->>C: Refus, droits de vote suspendus (date dépassée)
    C->>C: Copie d'Alice conservée active, registre et C inchangés
    Al->>P: Paie sa cotisation, hors des dépôts
    P->>C: Inscrit la nouvelle date, signée
    C-->>Al: Droits rétablis à la synchronisation suivante
```

Ce diagramme illustre les statuts gradués apparus avec AlirPunkto en 2023. Le « balayage quotidien » d'un serveur devient une date que chacun lit : aucune écriture n'est nécessaire pour suspendre Alice, il suffit que chaque application et le vérificateur comparent la date courante, fournie par l'horloge centrale, à celle de fin de validité inscrite dans sa fiche, et le vérificateur refuse alors les bulletins qu'elle dépose. Ni la suspension ni le rétablissement ne demandent de décision collective : chaque application et le vérificateur interprètent l'information signée portée par la fiche. Toutes les communautés n'en ont pas besoin : c'est une option de la charte. Différence avec KuneReti, où l'inscription n'était que manuelle, signée par le trésorier élu : reteKuneAgi admet qu'elle soit automatisée par l'application où s'effectue le paiement. La suspension n'est pas un départ : Alice garde son pseudonyme, son enregistrement, sa note de comportement coopératif et son historique, sa clé n'est pas révoquée, et elle continue de lire, contribuer et discuter (le contraste est le scénario 38a, où la clé est révoquée, la date de sortie enregistrée et la quarantaine ouverte). Deux points restent à trancher : la détection de l'échéance, qui compare la date courante à la date de fin de validité et suppose donc une horloge centrale (un serveur de temps libre comme freeTSA, fournissant des certificats compatibles RFC 3161, peut la fournir), aucune solution n'ayant été identifiée sans horloge ; et la clé sous laquelle signe l'application où s'effectue le paiement, que le vérificateur doit reconnaître : une clé déclarée dans la charte ou pourvue par scrutin, comme celles des agents, reste à spécifier.

Cas d'utilisation : « Faire vivre la communauté ». Retour à l'analyse : [[rKA Analyse]].