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
titre: 'rKA Scénario 31b : Mettre en œuvre une Proposition d''Action sélectionnée'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario de mise en œuvre d''une Proposition d''Action sélectionnée : Émile, Fatou et Gerhard, qui faisaient partie du groupe de travail qui a publié la Proposition d''Action, acceptent de participer à son Équipe de mise en œuvre, dont les membres sont inscrits dans une liste ; l''Équipe travaille dans un cadre autre que reteKuneAgi, par exemple un espace de travail partagé comme NextCloud, et utilise un autre canal pour diffuser l''information ; si aucun ancien participant n''accepte au terme de la durée fixée par la Charte, la Proposition d''Action est enregistrée comme désélectionnée par manque d''Équipe de mise en œuvre et tous les membres en sont informés ; la désélection ne déclenche aucun mouvement des Jetons de Priorité, restitués à leurs propriétaires lors de la sélection (scénario 31a). La sélection et la désélection référencent le dossier 31a sans recalculer ses seuils démocratiques ; la constitution de l''Équipe et la désélection ne deviennent effectives qu''après certificats stricts `3X > 2C`, sous l''hypothèse `3B < C`.'
schema_version: 1
uid: 01M9ZZ9G5PYW7H4T8Y5E4RSCND
date_creation: 2026-12-23
langue: fr
date_modification: 2026-12-30
metadata_verifiees: false
---

# **Mettre en œuvre une Proposition d'Action sélectionnée**

## Résumé

Émile, Fatou et Gerhard, qui faisaient partie du groupe de travail lorsque la Proposition d'Action « Louer un garage à vélos mobile à la municipalité » a été publiée, acceptent de participer à son Équipe de mise en œuvre par des actes signés. Leur inscription dans la liste effective de l'Équipe exige un certificat de quorum sur la vue qui réunit la sélection certifiée et ces acceptations. Celle-ci travaille ensuite dans un cadre autre que reteKuneAgi, par exemple un espace de travail partagé comme NextCloud : l'unique objet de reteKuneAgi est d'élaborer et de sélectionner les actions engageant les ressources d'un collectif, pas de les réaliser une fois sélectionnées. Si aucun ancien participant au groupe n'accepte de faire partie de l'Équipe de mise en œuvre au terme de la durée fixée par la charte, une vue de désélection est certifiée selon le même quorum strict `3X > 2C`, sous l’hypothèse `3B < C`. La Proposition d'Action est alors enregistrée comme désélectionnée par manque d'Équipe de mise en œuvre, et tous les membres de la communauté en sont informés. La désélection ne déclenche aucun mouvement des Jetons de Priorité : restitués à leurs propriétaires lors de la sélection (scénario 31a), ils restent à leur disposition.

## Acteurs en jeu

- **Émile, Fatou et Gerhard** : membres qui étaient participants du groupe de travail autour de la Proposition d'Action « Louer un garage à vélos mobile à la municipalité » lorsque celle-ci a été publiée.
- **Driss** : membre de la communauté.
- **Application reteKuneAgi** : enregistre les acceptations signées, constitue les vues candidates, vérifie les certificats, inscrit les membres de l'Équipe de mise en œuvre, vérifie les conditions de désélection, enregistre et informe en distinguant le provisoire du confirmé.
- **Copies éligibles** : recalculent les vues de constitution et de désélection et signent au plus une attestation par domaine et époque selon [[rKA Coordination des vues et certificats de quorum]].
- **Dépôt de communauté** : porte la Proposition d'Action sélectionnée et son certificat, les acceptations, la liste des membres de l'Équipe de mise en œuvre, le registre des copies et les certificats de constitution ou de désélection.

## Prérequis

- La Proposition d'Action a été sélectionnée effectivement (scénario 31a) avec les empreintes de son dossier de calcul et de son certificat ; les membres qui étaient participants du groupe de travail à la publication ont reçu l'information confirmée de l'option de participer à son Équipe de mise en œuvre. Ce scénario référence ce dossier et ce certificat sans recalculer les quorums démocratiques.
- La date ou la référence temporelle de départ du délai est celle portée par la sélection certifiée, et non la première observation locale d’un dossier provisoire.
- Le registre courant des copies et les époques de coordination sont disponibles pour certifier la constitution de l’Équipe ou la désélection selon [[rKA Coordination des vues et certificats de quorum]].
- La charte fixe la durée laissée aux anciens participants du groupe de travail pour rejoindre l'Équipe de mise en œuvre (7 jours par défaut, Glossaire métier).

## Étapes du scénario

1. Émile, Fatou et Gerhard, qui faisaient partie du groupe de travail lorsque la Proposition d'Action a été publiée, acceptent de participer à cette Équipe de mise en œuvre par des actes signés et stables. Ces acceptations sont d’abord enregistrées comme actes provisoires et ne suffisent pas à inscrire leurs pseudonymes dans la liste effective de l’Équipe.
2. L'application constitue une vue qui référence la sélection certifiée, le registre source, l’époque et les acceptations reçues. Les copies éligibles la recalculent et l’attestent selon [[rKA Coordination des vues et certificats de quorum]]. Si `3X > 2C` est satisfait avec `C` copies actives du registre source, le certificat de constitution est vérifié puis leurs pseudonymes sont inscrits dans la liste effective de l'Équipe de mise en œuvre. Sans ce certificat, la liste demeure provisoire et aucun effet externe n’est déclenché. Le rejeu du certificat ne duplique aucune inscription.
3. Après certification de la constitution, l'Équipe de mise en œuvre travaille dans un cadre autre que reteKuneAgi, par exemple un espace de travail partagé comme NextCloud : l'unique objet de reteKuneAgi est d'élaborer et de sélectionner les actions engageant les ressources d'un collectif, pas de les réaliser une fois sélectionnées. L'Équipe utilise également un autre canal pour diffuser l'information sur la réalisation ultérieure de la Proposition d'Action.
4. Le délai de désélection court à partir de la référence temporelle de la sélection certifiée. \[Le système compare la date actuelle fournie par l'horloge commune avec cette référence et, la différence étant supérieure à la durée fixée dans la charte, constate qu'aucun ancien participant au groupe n'a accepté de faire partie de l'Équipe de mise en œuvre / *Si aucun ancien participant au groupe n'accepte de faire partie de l'Équipe de mise en œuvre au terme de la durée fixée par la Charte (7 jours par défaut, Glossaire métier), Driss demande à désélectionner la Proposition d'Action. Le système vérifie que les conditions de désélection sont bien satisfaites. Si c'est le cas,*\] l’application constitue une vue candidate qui référence le dossier et le certificat de sélection, les acceptations reçues et la référence temporelle. Après attestation par les copies et vérification d’un nouveau certificat `3X > 2C`, le système : (1) enregistre la Proposition d'Action comme désélectionnée par manque d'Équipe de mise en œuvre, en référençant le dossier et le certificat de sélection du scénario 31a sans recalculer ses seuils démocratiques ; (2) informe tous les membres de la communauté de ce résultat confirmé. Sans certificat, la désélection reste provisoire et sans effet. Elle ne déclenche aucun mouvement des Jetons de Priorité : restitués à leurs propriétaires lors de la sélection (scénario 31a), ils restent à leur disposition. Une acceptation tardive alimente une époque ultérieure et ne modifie pas la vue certifiée.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant EFG as Émile, Fatou et Gerhard
    participant S as Application reteKuneAgi
    participant C as Dépôt de communauté
    participant Dr as Driss
    participant M as Membres de la communauté
    participant K as Copies éligibles
    EFG->>S: Signent leurs acceptations
    S->>C: Enregistre les acceptations provisoires
    S->>K: Soumet la vue de constitution de l'Équipe
    K-->>S: Attestations pour la même vue
    alt Quorum de constitution atteint
        S->>C: Vérifie le certificat 3X > 2C et inscrit la liste effective
    else Quorum de constitution absent
        C-->>EFG: Liste provisoire, aucun effet externe
    end
    alt Aucun ancien participant n'a rejoint l'Équipe au terme de la durée fixée par la charte
        Dr->>S: Demande la désélection de la Proposition d'Action
        S->>K: Soumet la vue de désélection référencant la sélection certifiée
        K-->>S: Attestations pour la même vue
        alt Quorum de désélection atteint
            S->>C: Vérifie le certificat et enregistre la désélection confirmée
            C-->>M: Proposition désélectionnée, Jetons de Priorité inchangés
        else Quorum de désélection absent
            C-->>M: Désélection provisoire, aucun effet effectif
        end
    end
```

L'Équipe de mise en œuvre marque la frontière du logiciel : reteKuneAgi s'arrête à la sélection de l'action, sa réalisation se fait ailleurs, dans un cadre et sur un canal choisis par l'Équipe. Les acceptations signées restent provisoires jusqu’au certificat de constitution, et le délai court depuis la sélection certifiée, non depuis une observation locale. Et l'échec est prévu : sans Équipe de mise en œuvre au terme de la durée fixée par la charte, une vue de désélection est soumise au même quorum strict `3X > 2C`, sous l’hypothèse `3B < C`. Après certification, la Proposition d'Action est désélectionnée par manque d'Équipe de mise en œuvre ; une nouvelle sélection d’une autre Proposition d’Action, si les cinq conditions du scénario 31a se réunissent à nouveau, exige alors une époque supérieure et un nouveau certificat. La désélection ne déclenche aucun mouvement des Jetons de Priorité : restitués à leurs propriétaires lors de la sélection (scénario 31a), ils restent à leur disposition, et la Proposition d'Action désélectionnée ne peut plus satisfaire la cinquième condition du scénario 31a, qui exige qu'elle n'ait pas été désélectionnée par manque d'Équipe de mise en œuvre.

Cas d'utilisation : « Soutenir et sélectionner ». Retour à l'analyse : [[rKA Analyse]].