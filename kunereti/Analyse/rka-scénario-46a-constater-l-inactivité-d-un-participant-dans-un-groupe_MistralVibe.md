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
titre: rKA Scénario 46a Constater l'inactivité d'un participant dans un groupe  
type: document  
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi  
resume: 'Bob n''a plus contribué au groupe de travail (vote ou amendement) depuis la durée maximale d''inactivité fixée par la charte. L''échéance est dépassée : Bob est évincé du groupe, la première personne de la liste d''attente est admise à sa place, et la sortie déclenche l''appréciation réciproque du comportement coopératif.'  
schema\_version: 1  
uid: 01M9ZHB7K4P9R2T5W8X3Y6A1CD  
date\_creation: 2026-12-09  
langue: fr  
date\_modification: 2026-12-09  
metadata\_verifiees: false

---

# **Constater l'inactivité d'un participant dans un groupe**

## Résumé

Bob n'a plus fait de contribution (vote ou amendement) au groupe de travail constitué autour du Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité » depuis la durée maximale d'inactivité d'un participant dans un groupe, fixée par la charte. \[Le système le constate en comparant les dates / *Fatou, participante du groupe, le constate et demande l'éviction de Bob*\]. Bob est évincé du groupe de travail et en est informé ; la première personne sur la liste d'attente, si elle existe, est admise dans le groupe et en est informée ; cette sortie déclenche l'appréciation réciproque du comportement coopératif (scénario 45).

## Acteurs en jeu

- **Bob** : participant du groupe, inactif depuis la durée fixée.
- **Fatou** : participante du groupe ; dans l'option sans horloge centrale, c'est elle qui constate le dépassement et demande l'éviction. C'est parce qu'elle appartient au groupe qu'elle peut le faire : les personnes sur la liste d'attente n'ont aucun droit sur le groupe.
- **Application reteKuneAgi** : compare les dates de l'historique, avertit Bob avant l'échéance, l'informe de l'éviction, informe la personne admise.
- **Dépôt du groupe** : porte l'historique des contributions signées (votes et amendements) à partir duquel le calcul se fait.

## Prérequis

- La charte fixe la durée maximale d'inactivité d'un participant dans un groupe (30 jours par défaut, valeur héritée de KuneAgi), le délai d'avertissement avant l'échéance (15 jours par défaut), et la date est disponible \[par une horloge commune / *sans horloge centrale, seuls les fichiers signés datés de l'historique font foi*\].
- Est une contribution au groupe, au sens de l'activité : un vote ou un amendement.

## Étapes du scénario

1. Avertissement : avant l'échéance, pendant le délai fixé par la charte (15 jours par défaut), l'application de Bob l'avertit qu'il approche de la limite d'inactivité : il a le temps de l'éviter en contribuant.
2. \[Le système compare la date actuelle fournie par l'horloge commune avec la date de la dernière contribution de Bob (vote ou amendement) au groupe de travail et constate qu'elle est supérieure à la durée fixée d'inactivité maximale d'un participant dans un groupe / *Fatou constate que Bob n'a pas fait de contribution (vote ou amendement) au groupe depuis la durée fixée d'inactivité maximale d'un participant dans un groupe. Elle demande l'éviction de Bob. Le système vérifie que la date de dernière contribution de Bob au groupe de travail remonte à une durée supérieure à cette durée, et donc que la demande est légale. Si c'est le cas,*\] Bob est évincé du groupe de travail.
3. La transition n'est légale que si les dates de l'historique la justifient : la dernière contribution signée de Bob remonte à plus que la durée fixée, ce que chaque application peut vérifier en refaisant le calcul.
4. Bob est évincé du groupe de travail : il en est informé, et le nombre de groupes de travail auxquels il participe est diminué de 1.
5. La première personne sur la liste d'attente, si elle existe, est admise dans le groupe (après contrôle a priori de la composition du groupe, le cas échéant, scénario 44) et en est informée.
6. Cette sortie déclenche l'appréciation réciproque du comportement coopératif entre Bob et les participants restants (scénario 45).

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Bo as Bob
    participant Fa as Fatou
    participant G as Dépôt du groupe
    participant A as Application reteKuneAgi
    participant At as Première personne de la liste d'attente
    A-->>Bo: Avertit de la limite d'inactivité proche
    Fa->>A: Demande l'éviction de Bob
    A->>G: Lit la date de la dernière contribution de Bob
    A-->>Fa: Demande légale, échéance dépassée
    G-->>Bo: Évincé du groupe de travail, et informé
    G-->>At: Admise dans le groupe, et informée (scénario 44)
    A->>A: Appréciation réciproque (scénario 45)
```

## Discussion

Dans KuneAgi, et dans la version de reteKuneAgi avec une horloge centrale,  une minuterie évince les participants inactifs. Sans serveur, personne ne déclenche rien tout seul : une échéance est un fait que tous peuvent lire dans l'historique, et c'est une participante du groupe qui la fait constater ; le système ne fait que vérifier que la demande est fondée. L'éviction pour inactivité n'est pas pour autant un vote d'exclusion (scénario 44) : elle ne juge pas un comportement, elle constate une absence de contribution, vérifiable par chaque application. L'inactivité du groupe entier, elle, est traitée à part (scénario 46b).

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : \[\[rKA Analyse\]\].