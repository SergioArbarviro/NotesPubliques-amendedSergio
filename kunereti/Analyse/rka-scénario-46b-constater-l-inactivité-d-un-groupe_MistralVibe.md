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
titre: rKA Scénario 46b Constater l'inactivité d'un groupe
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Le groupe de travail animé par Chloé n''a plus eu d''activité depuis la durée maximale d''inactivité d''un groupe, fixée par la charte. L''échéance est dépassée : le groupe est clos, les participants s''attribuent mutuellement la note de comportement coopératif, et l''archive du groupe reste disponible pour une reprise à tout moment.'
schema_version: 1
uid: 01M9ZHC5K8P2R7T4W9X3Y6A1BE
date_creation: 2026-12-09
langue: fr
date_modification: 2026-12-09
metadata_verifiees: false
---

# **Constater l'inactivité d'un groupe**

## Résumé

Le groupe de travail animé par Chloé autour du Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité » n'a plus eu d'activité depuis la durée maximale d'inactivité d'un groupe, fixée par la charte. \[Le système le constate en comparant les dates / *Émile le constate et demande la clôture du groupe ; le système vérifie que la demande est légale*\]. Le groupe de travail est clos : tous ses participants en sont informés, s'attribuent mutuellement une note de Comportement Coopératif (scénario 45), le nombre de groupes de travail auxquels ils participent est diminué de 1, et l'archive du groupe reste disponible : son contenu peut être repris par une nouvelle création de groupe à tout moment (scénario 22).

## Acteurs en jeu

- **Chloé** : anime le groupe de travail inactif.
- **Émile** : membre de la communauté ; dans l'option sans horloge centrale, c'est lui qui constate l'inactivité et demande la clôture du groupe.
- **Les participants du groupe** : informés de la clôture, s'attribuent mutuellement la note de Comportement Coopératif.
- **Application reteKuneAgi** : compare les dates de l'historique, avertit les participants avant l'échéance, les informe de la clôture.
- **Dépôt du groupe** : porte l'historique des dates (création du groupe, atteinte du quorum, adoption de la dernière version du document) à partir duquel le calcul se fait.

## Prérequis

- La charte fixe la durée maximale d'inactivité d'un groupe (60 jours par défaut, valeur héritée de KuneAgi) et le délai d'avertissement avant l'échéance (15 jours par défaut), et la date est disponible \[par une horloge commune / *sans horloge centrale, seuls les fichiers signés datés de l'historique font foi*\].
- L'activité d'un groupe se lit dans l'historique par ses dates : date de création du groupe, date où le quorum a été atteint pour la dernière fois, date d'adoption de la dernière version du document sur lequel le groupe travaillait (Problème ou Proposition d'Action, selon la nature de ce document).
- Le groupe n'a pas encore publié son document : la publication amène à la clôture naturelle du groupe (scénario 31). Si elle a eu lieu, le groupe n'existe plus et ce scénario ne s'applique pas.

## Étapes du scénario

1. Avertissement : avant l'échéance, pendant le délai fixé par la charte (15 jours par défaut), les applications des participants du groupe les avertissent que la limite d'inactivité du groupe approche.
2. \[Le système compare la date actuelle fournie par l'horloge commune avec la date de dernière activité du groupe animé par Chloé autour du Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité » (nombre de participants inférieur au quorum, adoption d'une nouvelle version du document sur lequel le groupe travaillait, selon la nature de ce document) et constate qu'elle est supérieure à la durée fixée d'inactivité maximale d'un groupe / *Émile constate que le groupe animé par Chloé n'a pas eu d'activité (nombre de participants inférieur au quorum, adoption d'une nouvelle version du document sur lequel le groupe travaillait, selon la nature de ce document) depuis la durée fixée d'inactivité maximale d'un groupe. Il demande la clôture du groupe. Le système vérifie que la date de dernière activité du groupe (date de création du groupe, date où le quorum a été atteint pour la dernière fois, date d'adoption de la dernière version du document sur lequel le groupe travaillait, selon la nature de ce document) remonte à une durée supérieure à cette durée, et donc que la demande est légale. Si c'est le cas,*\] le groupe de travail est clos.
3. La transition n'est légale que si les dates de l'historique la justifient, ce que chaque application peut vérifier en refaisant le calcul.
4. Le groupe de travail est clos : tous ses participants en sont informés.
5. Tous ses participants s'attribuent mutuellement une note de Comportement Coopératif (scénario 45).
6. Le nombre de groupes de travail auxquels ils participent est diminué de 1, ce qui leur ouvre la possibilité de participer à un nouveau groupe de travail, dans la limite du nombre maximal de groupes de travail auxquels un même membre peut participer.
7. L'archive du groupe de travail reste disponible, et son contenu peut être repris par une nouvelle création de groupe à tout moment (scénario 22 Dupliquer une proposition).

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Em as Émile
    participant G as Dépôt du groupe
    participant A as Application reteKuneAgi
    participant P as Participants du groupe
    A-->>P: Avertit de la limite d'inactivité du groupe proche
    Em->>A: Demande la clôture du groupe
    A->>G: Lit les dates de dernière activité du groupe
    A-->>Em: Demande légale, échéance dépassée
    G-->>P: Groupe clos, et informés
    P->>P: Appréciation réciproque (scénario 45)
```

## Discussion

Dans KuneAgi, et dans la version de reteKuneAgi avec une horloge centrale, une minuterie dissolvait les groupes infructueux. Sans serveur, personne ne déclenche rien tout seul : une échéance est un fait que tous peuvent lire dans l'historique. À la différence de l'éviction d'un participant, qui ne peut être demandée que par un participant du groupe (scénario 46a), la clôture d'un groupe endormi peut être demandée par tout membre de la communauté : c'est le silence des participants eux-mêmes qui a laissé le groupe s'endormir. Et si personne ne demande la transition, il ne se passe rien : un groupe endormi ne gêne personne. Un groupe qui a publié son document, lui, n'attend pas cette échéance : la publication amène elle-même à la clôture naturelle du groupe (scénario 31) ; ce scénario ne concerne que les groupes qui n'ont pas publié. Rien n'est perdu : l'archive du groupe de travail reste disponible, et son contenu peut être repris par une nouvelle création de groupe à tout moment (scénario 22).

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].