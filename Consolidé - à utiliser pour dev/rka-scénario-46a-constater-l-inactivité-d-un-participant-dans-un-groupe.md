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
titre: rKA Scénario 46a Constater l'inactivité d'un participant dans un groupe  
type: document  
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi  
resume: 'Bob n''a plus contribué au groupe de travail (édition en mode wiki, vote ou amendement en mode « modification par amendement ») depuis la durée maximale d''inactivité fixée par la charte. L''échéance est dépassée : Bob est évincé du groupe et perd son statut d''autorité du dépôt de ce groupe, le scénario 15 s''applique pour l''admission d''un éventuel nouveau participant à partir de la liste d''attente, et la sortie déclenche l''appréciation réciproque du comportement coopératif. L’éviction versionne la liste des participants sans modifier les scrutins ouverts.'  
schema_version: 1  
uid: 01M9ZHB7K4P9R2T5W8X3Y6A1CD  
date_creation: 2026-12-09  
langue: fr  
date_modification: 2026-12-29  
metadata_verifiees: false

---

# **Constater l'inactivité d'un participant dans un groupe**

## Résumé

Bob n'a plus fait de contribution (édition en mode wiki, vote ou amendement en mode « modification par amendement ») au groupe de travail constitué autour du Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité » depuis la durée maximale d'inactivité d'un participant dans un groupe, fixée par la charte. \[Le système le constate en comparant les dates / *Fatou, participante du groupe, le constate et demande l'éviction de Bob*\]. Bob est évincé du groupe de travail : il en est informé et perd son statut d'autorité du dépôt de ce groupe ; le scénario 15 s'applique pour l'admission d'un éventuel nouveau participant à partir de la liste d'attente ; cette sortie déclenche l'appréciation réciproque du comportement coopératif (scénario 45).

L'éviction produit une nouvelle version canonique de la liste des participants et une nouvelle empreinte selon [[rKA Dossiers de calcul et seuils entiers]]. Les scrutins ouverts conservent la référence de leur liste figée, et les scrutins suivants utilisent la nouvelle version. Le scénario 15 applique la même règle lors du remplacement de Bob.

## Acteurs en jeu

- **Bob** : participant d'un groupe de travail actif, inactif depuis la durée fixée.
- **Fatou** : participante du groupe ; dans l'option sans horloge centrale, c'est elle qui constate le dépassement et demande l'éviction. C'est parce qu'elle appartient au groupe qu'elle peut le faire : les personnes sur la liste d'attente n'ont aucun droit sur le groupe.
- **Première personne de la liste d'attente** : membre qui, si la liste existe, prend la place libérée selon le scénario 15.
- **Application reteKuneAgi** : compare les dates de l'historique, avertit Bob avant l'échéance, l'informe de l'éviction, informe la personne admise.
- **Dépôt du groupe** : porte l'historique des contributions signées (éditions en mode wiki, votes et amendements en mode « modification par amendement ») à partir duquel le calcul se fait.
- **Vérificateur** : contrôle la légalité de l'éviction en lisant les dates de l'historique : aucune contribution signée de Bob (édition en mode wiki, vote ou amendement en mode « modification par amendement ») depuis la durée fixée.
- **Autorité du groupe** : fusionne l'éviction dans le dépôt du groupe une fois la légalité contrôlée.

## Prérequis

- La charte de la communauté fixe la durée maximale d'inactivité d'un participant dans un groupe (30 jours par défaut, valeur héritée de KuneAgi), le délai d'avertissement avant l'échéance (15 jours par défaut), et la date est disponible \[par une horloge commune / *sans horloge centrale, seuls les fichiers signés datés de l'historique font foi*\].
- Est une contribution au groupe, au sens de l'activité : une édition en mode wiki, un vote ou un amendement en mode « modification par amendement ».

## Étapes du scénario

1. Avertissement : avant l'échéance, pendant le délai fixé par la charte (15 jours par défaut), l'application de Bob l'avertit qu'il approche de la limite d'inactivité : il a le temps de l'éviter en contribuant.
2. \[Le système compare la date actuelle fournie par l'horloge commune avec la date de la dernière contribution de Bob (édition en mode wiki, vote ou amendement en mode « modification par amendement ») au groupe de travail et constate qu'elle est supérieure à la durée fixée d'inactivité maximale d'un participant dans un groupe / *Fatou constate que Bob n'a pas fait de contribution (édition en mode wiki, vote ou amendement en mode « modification par amendement ») au groupe depuis la durée fixée d'inactivité maximale d'un participant dans un groupe. Elle demande l'éviction de Bob. Le système vérifie que la date de dernière contribution de Bob au groupe de travail remonte à une durée supérieure à cette durée, et donc que la demande est légale. Si c'est le cas,*\] Bob est évincé du groupe de travail.
3. La transition n'est légale que si les dates de l'historique la justifient : le Vérificateur lit l'historique et contrôle que la dernière contribution signée de Bob remonte à plus que la durée fixée, un calcul que chaque application peut refaire. Sinon, la demande est rejetée et Bob reste participant du groupe.
4. Une autorité du groupe fusionne l'éviction dans le dépôt du groupe : Bob est évincé du groupe de travail : il en est informé et perd son statut d'autorité du dépôt de ce groupe ; il reste membre de la communauté, et le nombre de groupes de travail auxquels il participe est diminué de 1.
5. Le scénario 15 s'applique pour l'admission d'un éventuel nouveau participant à partir de la liste d'attente.
6. Cette sortie déclenche l'appréciation réciproque du comportement coopératif entre Bob et les participants restants (scénario 45).

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Bo as Bob
    participant Fa as Fatou
    participant A as Application reteKuneAgi
    participant G as Dépôt du groupe
    participant V as Vérificateur
    participant U as Autorité du groupe
    participant At as Première personne de la liste d'attente
    A-->>Bo: Avertit de la limite d'inactivité proche
    Fa->>A: Demande l'éviction de Bob
    A->>G: Lit la date de la dernière contribution de Bob (édition wiki, vote ou amendement)
    G->>V: Demande le contrôle de la transition
    V->>V: Lit les dates, aucune contribution de Bob (édition wiki, vote ou amendement) depuis la durée fixée
    alt Demande légale, échéance dépassée
        V-->>G: Transition légale
        U->>G: Fusionne l'éviction de Bob
        G-->>Bo: Évincé du groupe de travail, informé, perd son statut d'autorité du dépôt du groupe
        G-->>At: Admise dans le groupe, et informée (scénario 15)
        A->>A: Appréciation réciproque (scénario 45)
    else Demande rejetée
        A-->>Fa: Demande rejetée, Bob reste participant du groupe
    end
```

## Discussion

Dans KuneAgi, et dans la version de reteKuneAgi avec une horloge centrale,  une minuterie évince les participants inactifs. Sans serveur, personne ne déclenche rien tout seul : une échéance est un fait que tous peuvent lire dans l'historique, et c'est une participante du groupe qui la fait constater ; le Vérificateur ne fait que vérifier que la demande est fondée, et une autorité du groupe fusionne la transition. L'éviction pour inactivité n'est pas pour autant un vote d'exclusion (scénario 44) : elle ne juge pas un comportement, elle constate une absence de contribution, vérifiable par chaque application. L'édition en mode wiki compte ainsi comme activité, au même titre que le vote ou l'amendement en mode « modification par amendement ». Et elle ne porte que sur la participation au groupe : ni exclusion de Bob de la communauté, ni suspension de ses droits de membre. L'inactivité du groupe entier, elle, est traitée à part (scénario 46b).

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].