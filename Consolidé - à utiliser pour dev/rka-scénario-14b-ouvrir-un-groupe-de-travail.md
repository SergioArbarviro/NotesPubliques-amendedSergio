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
titre: 'rKA Scénario 14b : Ouvrir un groupe de travail'  
type: document  
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi  
resume: 'Scénario d''ouverture d''un groupe de travail à partir de la première version d''un Problème ou d''une Proposition d''Action publiée (scénario 14a) : création du dépôt du groupe, qui porte cette première version, choix par l''autrice des caractéristiques du groupe (mode de contrôle de sa composition (aucun, a priori, a posteriori ou les deux), mode d''écriture collaborative de la première itération, durées du premier cycle : durée de la période de modification et durée du vote, choisies conjointement entre plusieurs options combinant ces deux valeurs, dont la liste par défaut est donnée dans le Glossaire métier), recensement dans le dépôt de communauté après contrôle du vérificateur et fusion par une autorité, puis activation du groupe quand il atteint son quorum (trois participants par défaut) ; la publication du contenu amendé est l''objet du scénario 21. Chaque activation produit un dossier haché et le quorum reste un minimum absolu de participants.'  
schema_version: 1  
uid: 01M9ZKHQ3XT8RPB2C7WJN4GDE5  
date_creation: 2026-12-05  
langue: fr  
date_modification: 2026-12-29  
metadata_verifiees: false

---

# **Ouvrir un groupe de travail**

## Résumé

La première version du contenu d'Alice, un Problème ou une Proposition d'Action, a été validée par la Modération distribuée et publiée dans le dépôt de communauté (scénarios 14a et 41). Depuis ce contenu, l'application ouvre le groupe de travail : un dépôt est créé, qui porte la première version du contenu d'Alice. Alice choisit les caractéristiques du groupe : le mode de contrôle de sa composition (aucun, a priori, a posteriori ou les deux), le mode d'écriture collaborative de la première itération (mode wiki par défaut) et les durées du premier cycle de modifications : la durée de la période de modification et la durée du vote sur les amendements, choisies conjointement entre plusieurs options combinant ces deux valeurs (liste par défaut donnée dans le Glossaire métier). Le groupe est recensé dans le dépôt de communauté et attend ses participants. Lorsqu'il atteint son quorum, fixé par le dépôt de la communauté (trois participants par défaut), il devient actif et peut amender le contenu initial proposé par Alice. La publication du contenu amendé est l'objet du scénario 21.

Le quorum d'activation est un **minimum absolu** de participants, `minimum_absolu`, et non une fraction. Chaque fois qu'il est atteint, y compris après un retour sous le seuil, l'application produit un nouveau dossier d'activation qui référence par empreinte la charte et la liste canonique des participants, selon [[rKA Dossiers de calcul et seuils entiers]]. Le scénario 46b référence le dossier le plus récent pour établir la date d'atteinte du quorum sans la recalculer.

## Acteurs en jeu

- **Alice** : la membre qui ouvre le groupe de travail.
- **Application reteKuneAgi** : crée le dépôt du groupe, rédige sa notice, propose le recensement.
- **Dépôt du groupe** : créé par le scénario, porte la première version du contenu et la notice du groupe.
- **Dépôt de communauté** : porte la charte et recense le nouveau groupe dans la liste des groupes créés, actifs et clos.
- **Vérificateur** : contrôle le recensement au moyen de scripts hors dépôts.
- **Autorité** : fusionne le recensement dans le dépôt de communauté.

## Prérequis

- Alice est membre de la Coopérative des Tilleuls (scénarios 2, puis 3a ou 3b).
- La première version du contenu d'Alice, Problème ou Proposition d'Action, a été validée par la Modération distribuée et publiée dans le dépôt de communauté (scénarios 14a et 41).
- Alice participe à moins de cinq groupes de travail : la charte limite chaque membre à cinq groupes, les listes d'attente ne sont pas plafonnées.
- La charte du dépôt de communauté fixe le nombre maximal de participants d'un groupe (douze par défaut) et son quorum, le nombre minimal de participants pour qu'un groupe soit actif (trois par défaut).

## Étapes du scénario

1. Depuis son contenu publié dans le dépôt de communauté, Alice demande l'ouverture du groupe de travail : l'application crée le dépôt du groupe et y porte la première version du contenu, qui quitte le dépôt de communauté. Le document, déjà découpé en sections par le modèle du scénario 14a, est la première version sur laquelle le groupe travaillera.
2. Alice choisit les caractéristiques du groupe de travail :
   - le mode de contrôle de sa composition : aucun, a priori (toute candidature est examinée avant admission, à la majorité qualifiée des voix exprimées, scénario 44), a posteriori (un participant indésirable peut être exclu après coup), ou les deux ;
   - le mode d'écriture collaborative de la première itération : le mode wiki par défaut, où chaque modification enregistrée produit une nouvelle version, sans validation (scénario 16), ou le mode avec amendements, où chacun modifie de son côté et les modifications sont mises en concurrence par le vote à l'issue du cycle (scénarios 18 à 20) ;
   - les durées du premier cycle de modifications : la durée de la période de modification et la durée du vote sur les amendements qui la suit (scénario 19), choisies conjointement, entre plusieurs options combinant ces deux valeurs ; la liste par défaut de ces options est donnée dans le Glossaire métier.
3. L'application rédige la notice du dépôt du groupe : le titre et le résumé du contenu, la liste de ses sections, les durées et le mode de l'itération en cours, et les caractéristiques de composition choisies par Alice. Elle inscrit Alice comme première participante et signe la notice.
4. Le dépôt est publié sur les forges de la communauté.
5. L'application propose au dépôt de communauté l'entrée de recensement du groupe, dans la liste des groupes créés, actifs et clos ; le Vérificateur la contrôle, puis une autorité la fusionne.
6. Le groupe est créé : il recrute et attend ses participants (scénario 15).
7. Quand le nombre minimal de participants fixé par le dépôt de la communauté est atteint (trois par défaut), le groupe devient actif : il peut amender le contenu initial proposé par Alice (scénarios 16, 18 à 20). L'application produit le dossier d'activation décrit ci-dessus. La publication du contenu amendé est l'objet du scénario 21.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Al as Alice
    participant A as Application reteKuneAgi
    participant G as Dépôt du groupe
    participant C as Dépôt de communauté
    participant V as Vérificateur
    participant U as Autorité
    Al->>A: Ouvre le groupe depuis son contenu publié
    A->>G: Crée le dépôt, y porte la première version du contenu
    Al->>A: Choisit composition (aucun, a priori, a posteriori, les deux), mode d'écriture, durées du cycle choisies conjointement (période de modification, vote)
    A->>G: Rédige la notice, inscrit Alice, la signe
    A->>C: Propose l'entrée de recensement du groupe
    V-->>U: Contrôle le recensement (scripts hors dépôts)
    U->>C: Fusionne le recensement
    C-->>Al: Le groupe est visible de tous, il recrute
    A->>G: Produit le dossier d'activation haché si le quorum est atteint
    G-->>Al: Quorum atteint (trois par défaut), le groupe devient actif
```

Ce diagramme illustre la rupture avec KuneReti : là-bas, le groupe de travail ne s'ouvrait que sur une idée mûre, signalée par l'agent curateur après l'agrégation des idées (scénario 11), et la proposition naissait vide dans le dépôt du groupe, son résumé reprenant l'idée ; ici, le texte existe avant le groupe : c'est la première version d'Alice, telle qu'elle l'a écrite au scénario 14a, aussi parcellaire soit-elle, validée par la seule Modération distribuée, qui devient le document de travail, et le groupe s'ouvre sur elle sans seuil de maturité ni curateur. Les caractéristiques du groupe, que KuneReti fixait d'office, sont ici choisies par son ouvreuse : le mode de contrôle de sa composition (aucun, a priori, a posteriori ou les deux, dont les effets se jouent au scénario 15), le mode d'écriture de la première itération (mode wiki par défaut, scénario 16) et les durées du premier cycle, durée de la période de modification et durée du vote, choisies conjointement entre les options combinées dont la liste par défaut est donnée par le Glossaire métier. La règle « un groupe, un contenu, un dépôt » tient : le découpage en sections, posé dès le modèle du scénario 14a, est ce qui rendra les amendements praticables (scénarios 18 à 20) ; et la petite taille des groupes, douze participants au plus et cinq groupes par membre, garde la co-écriture à l'échelle de la confiance, plusieurs petits groupes en concurrence valant mieux qu'un grand. L'activation au quorum, trois participants par défaut, fixé par le dépôt de la communauté, est la porte étroite de la vie collective : en dessous, le groupe existe mais ne peut rien amender ; au-delà de ce scénario, la publication du contenu amendé, et ce qu'elle rend possible, est l'objet du scénario 21.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].