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
titre: 'rKA Scénario 31a : Sélectionner une Proposition d''Action'
type: document
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi
resume: 'Scénario de sélection d''une Proposition d''Action par un vote permanent : cinq conditions, dont deux seuils inclusifs 1/5 de M, M étant les membres susceptibles de voter hors suspendus ; quorum calculé sur les jugements réels seulement, hors mentions synthétiques de la règle R ; vues et dossier de sélection identifiés par empreinte.'
schema_version: 1
uid: 01M9ZZ9K2PYW7H3T8X5D4QRBMC
date_creation: 2026-12-11
langue: fr
date_modification: 2026-12-29
metadata_verifiees: false
---

# **Sélectionner une Proposition d'Action**

## Résumé

La Proposition d'Action « Louer un garage à vélos mobile à la municipalité » est sélectionnée lorsque le Problème atteint son seuil de Jetons de Priorité, qu'elle arrive en tête au Jugement Majoritaire selon la règle R, qu'elle atteint le quorum de jugements réels et la note médiane requise, et qu'elle n'a pas été désélectionnée par manque d'Équipe de mise en œuvre. Les deux seuils proportionnels sont des fractions inclusives `1/5` de `M` par défaut. `M` compte uniquement les membres susceptibles de voter, hors candidats, démissionnaires et membres suspendus.

Le vote est permanent tant qu'une condition manque. La règle R utilise les jugements réels pour comparer les Propositions d'Action et ajoute des mentions synthétiques pour le classement. Ces mentions sont exclues du quorum. Lorsque les cinq conditions sont réunies, les vues sont figées et la sélection référence l'empreinte de son dossier de calcul. Les Jetons de Priorité sont restitués et les anciens participants du groupe sont informés de l'option de rejoindre l'Équipe de mise en œuvre. Le Problème reste ouvert : une vue ultérieure peut sélectionner une autre Proposition d'Action sans modifier le dossier clos.

## Règles de calcul

Les seuils de Jetons de Priorité et de quorum de jugements sont des fractions inclusives, avec `1/5` comme valeur par défaut. Pour chaque vue de calcul, `M` est le nombre de **membres susceptibles de voter** : il exclut les candidats, les démissionnaires et les membres suspendus. Seuls les actes courants de ces membres entrent dans les mesures. Les listes et les vues sont identifiées par empreinte selon [[rKA Dossiers de calcul et seuils entiers]].

- Pour le seuil de Jetons de Priorité, `X` est le nombre de jetons actuellement alloués au Problème par les membres compris dans `M`.
- Pour le quorum, `X` est le nombre de **jugements réels** actuellement portés sur la Proposition d'Action par les membres compris dans `M`. Les abstentions et mentions « à rejeter » ajoutées par la règle R sont exclues de ce quorum.

La règle R continue à produire les mentions synthétiques nécessaires au classement au Jugement Majoritaire. Ces mentions ne deviennent jamais des jugements réels et ne comptent pas dans le quorum. Le dossier de sélection référence la charte, la liste des membres susceptibles de voter, les vues des jetons et des jugements réels, les deux fractions et les résultats recalculés. Un acte tardif alimente une vue ultérieure, sans modifier un dossier déjà clos.

## Acteurs en jeu

- **Driss** : membre de la communauté.
- **Membres susceptibles de voter** : allouent leurs Jetons de Priorité au Problème et jugent les Propositions d'Action correspondant au Problème.
- **Application reteKuneAgi** : constate les conditions de sélection, informe, enregistre.
- **Dépôt de communauté** : porte le Problème, la Proposition d'Action, les Jetons de Priorité et les jugements.

## Prérequis

- La Proposition d'Action a été publiée par son groupe de travail (scénario 21) et validée par le contrôle de conformité (scénario 47).
- Les membres susceptibles de voter ont priorisé le Problème par leurs Jetons de Priorité (scénario 30a) et jugé les Propositions d'Action concurrentes au Jugement Majoritaire (scénario 30b).
- La charte fixe le seuil de Jetons de Priorité sur le Problème et le quorum de jugements réels sous forme de fractions inclusives (`1/5` par défaut), ainsi que la note médiane requise (valeurs par défaut du Glossaire métier).

## Étapes du scénario

1. Le vote sur la Proposition d'Action (scénario 30b) est permanent : c'est la satisfaction des cinq conditions suivantes qui le clôt :
   - le Problème a reçu un nombre de Jetons de Priorité `X_jetons` qui satisfait le seuil inclusif `1/5` de `M`, selon la vue définie ci-dessus ;
   - la Proposition d'Action arrive en tête au Jugement Majoritaire parmi toutes les Propositions d'Action concurrentes qui répondent à ce Problème, en appliquant la règle R ;
   - elle a reçu un nombre de jugements réels `X_jugements` qui satisfait le quorum inclusif `1/5` de `M`, sans compter les mentions synthétiques ajoutées par R ;
   - sa note médiane atteint le seuil requis par la charte ;
   - elle n'a pas été désélectionnée par manque d'Équipe de mise en œuvre (scénario 31b).

   Règle R : le nombre de jugements réels pris en compte est le plus grand des nombres de jugements réels reçus par les Propositions d'Action en concurrence. Chaque Proposition d'Action dont le nombre est inférieur reçoit un nombre d'abstentions, valant mentions « à rejeter », égal à la différence. Ces ajouts servent uniquement au calcul du Jugement Majoritaire. Tant qu'une condition manque, le vote reste ouvert : les membres susceptibles de voter continuent de porter ou de modifier leurs jugements (scénario 30b) et d'allouer ou de retirer leurs Jetons de Priorité (scénario 30a).
2. Dès que la satisfaction de ces cinq conditions est constatée \[lors de l'exécution de la tâche de fond / *par Driss, membre*\], le vote est clos. L'application fige les vues des membres susceptibles de voter, des jetons et des jugements réels, puis calcule le dossier selon [[rKA Dossiers de calcul et seuils entiers]]. Les jugements reçus sont figés et plus aucun ne peut être porté ni modifié pour cette sélection (scénario 30b). Les résultats du Jugement Majoritaire sont calculés selon la règle R et affichés comme dans le scénario 20, et tout membre peut refaire les calculs sur son propre téléphone ou ordinateur.
3. Le système réalise alors les opérations suivantes : il enregistre la Proposition d'Action comme sélectionnée avec l'empreinte du dossier de sélection ; il informe tous les membres de la communauté de ce résultat ; il informe les membres qui étaient participants du groupe de travail lorsque celui-ci a publié cette Proposition d'Action qu'ils ont l'option de participer à son Équipe de mise en œuvre (scénario 31b) ; il restitue à son propriétaire chacun des Jetons de Priorité qui avaient été alloués au Problème.
4. Le Problème reste ouvert à de nouveaux Jetons de Priorité, les Propositions d'Action qui lui sont rattachées conservent les jugements portés sur elles, et les cinq conditions de sélection restent valides. Si elles sont réunies à nouveau et aboutissent à la sélection d'une Proposition d'Action différente de celle précédemment sélectionnée, le statut de Proposition d'Action sélectionnée est transféré de la précédente Proposition d'Action à la nouvelle, et le système réalise alors les mêmes opérations que lors de la sélection de la précédente.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant S as Application reteKuneAgi
    participant C as Dépôt de communauté
    participant M as Membres susceptibles de voter
    participant EFG as Émile, Fatou et Gerhard
    S->>C: Constate les cinq conditions sur une vue figée et référence les empreintes
    C-->>M: Vote clos, jugements réels figés, quorum hors mentions synthétiques de R
    C->>C: Enregistre le dossier de sélection et ses résultats rejouables
    C->>EFG: Informent de l'option de rejoindre l'Équipe de mise en œuvre (scénario 31b)
    C->>M: Restituent les Jetons de Priorité du Problème à leurs propriétaires
```

Ce diagramme montre que la sélection est la conséquence vérifiable de cinq conditions, et non la décision d'une personne. Le dossier fige les membres susceptibles de voter, les jetons et les jugements réels par empreinte. Il permet de rejouer les seuils entiers et de distinguer les jugements réels des mentions synthétiques produites par R pour le classement. La restitution des Jetons de Priorité ferme la boucle ouverte au scénario 30a. Le Problème reste ouvert aux actes ultérieurs, qui alimentent une nouvelle vue sans modifier le dossier clos. La mise en œuvre et la désélection faute d'Équipe font l'objet du scénario 31b.

Cas d'utilisation : « Soutenir et sélectionner ». Retour à l'analyse : [[rKA Analyse]].