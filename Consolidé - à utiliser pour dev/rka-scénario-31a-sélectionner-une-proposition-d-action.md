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
resume: 'Scénario de sélection d''une Proposition d''Action par un vote permanent : cinq conditions, dont deux seuils inclusifs 1/5 de M, M étant les membres susceptibles de voter hors suspendus ; quorum calculé sur les jugements réels seulement, hors mentions synthétiques de la règle R ; seuil de mention calculé sur le profil adapté par R ; classement de toutes les propositions avec R avant vérification des conditions sur celle en tête ; vues et dossier identifiés par empreinte ; proposition sans jugement réel non sélectionnable, N = 0 et égalité parfaite sans sélection, vote ouvert, dossier immuable et nouvelle vue ensuite.'
schema_version: 1
uid: 01M9ZZ9K2PYW7H3T8X5D4QRBMC
date_creation: 2026-12-11
langue: fr
date_modification: 2026-12-30
metadata_verifiees: false
---

# **Sélectionner une Proposition d'Action**

## Résumé

La Proposition d'Action « Louer un garage à vélos mobile à la municipalité » est sélectionnée lorsque le Problème atteint son seuil de Jetons de Priorité, qu'elle est seule en tête du classement majoritaire selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et la règle R, qu'elle atteint le quorum de jugements réels et la mention majoritaire requise, calculée sur le profil adapté par R, et qu'elle n'a pas été désélectionnée par manque d'Équipe de mise en œuvre. Les deux seuils proportionnels sont des fractions inclusives `1/5` de `M` par défaut. `M` compte uniquement les membres susceptibles de voter, hors candidats, démissionnaires et membres suspendus.

Le vote est permanent tant qu'une condition manque. La procédure classe d'abord toutes les Propositions d'Action concurrentes avec R selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et [[rKA Dossiers de calcul et seuils entiers]], puis vérifie sur celle qui arrive en tête le quorum de jugements réels, la mention majoritaire calculée sur le profil adapté, le seuil de Jetons de Priorité et l'absence de désélection. R est un choix démocratique explicite et assumé de rKA : les mentions synthétiques servent au classement, jamais au quorum, et une préférence claire ne dispense pas la proposition gagnante d'atteindre le quorum réel.

Une Proposition d'Action sans aucun jugement réel alors que `N > 0` reçoit `N` mentions synthétiques « À rejeter » dans son profil adapté. Elle participe au classement, mais ne satisfait pas le quorum de jugements réels et ne peut pas être sélectionnée. Si `N = 0`, tous les profils sont vides, aucune mention majoritaire ni gagnant n'est calculé, aucune Proposition d'Action n'est sélectionnée et le vote reste ouvert. Le dossier constatant cette absence demeure immuable et un jugement ultérieur alimente une nouvelle vue.

En cas d'égalité parfaite, aucune Proposition d'Action n'est sélectionnée et le vote reste ouvert jusqu'à ce qu'un jugement réel les départage. Le dossier constatant l'égalité demeure immuable et un jugement ultérieur alimente une nouvelle vue. Lorsque les cinq conditions sont réunies avec `N > 0` et sans égalité parfaite, les vues sont figées et la sélection référence l'empreinte de son dossier de calcul. Les Jetons de Priorité sont restitués et les anciens participants du groupe sont informés de l'option de rejoindre l'Équipe de mise en œuvre. Le Problème reste ouvert : une vue ultérieure peut sélectionner une autre Proposition d'Action sans modifier le dossier clos.

## Règles de calcul

Les seuils de Jetons de Priorité et de quorum de jugements sont des fractions inclusives, avec `1/5` comme valeur par défaut. Pour chaque vue de calcul, `M` est le nombre de **membres susceptibles de voter** : il exclut les candidats, les démissionnaires et les membres suspendus. Seuls les actes courants de ces membres entrent dans les mesures. Les listes et les vues sont identifiées par empreinte selon [[rKA Dossiers de calcul et seuils entiers]].

- Pour le seuil de Jetons de Priorité, `X` est le nombre de jetons actuellement alloués au Problème par les membres compris dans `M`.
- Pour le quorum, `X` est le nombre de **jugements réels** actuellement portés sur la Proposition d'Action par les membres compris dans `M`. Les mentions synthétiques « À rejeter » ajoutées par la règle R sont exclues de ce quorum.

La règle R produit les profils adaptés nécessaires au classement au Jugement Majoritaire selon [[rKA Dossiers de calcul et seuils entiers]]. Les mentions synthétiques ne deviennent jamais des jugements réels et ne comptent pas dans le quorum. Le seuil de mention requis est calculé sur le profil adapté par R. La procédure classe d'abord toutes les Propositions d'Action concurrentes avec R, puis vérifie sur celle qui arrive en tête le quorum de jugements réels et les autres conditions de sélection ; elle ne filtre pas les propositions avant le classement.

Une proposition sans aucun jugement réel alors que `N > 0` a un profil adapté de `N` mentions synthétiques « À rejeter ». Elle participe au classement adapté, mais son nombre de jugements réels reste zéro : elle ne satisfait pas le quorum et ne peut pas être sélectionnée. Si `N = 0`, tous les profils réels et adaptés sont vides, aucune mention majoritaire ni gagnant n'est calculé, aucune proposition n'est sélectionnée et le vote reste ouvert. Le dossier de cette branche demeure immuable et un jugement ultérieur alimente une nouvelle vue.

Le dossier de sélection référence la charte, la liste des membres susceptibles de voter, les vues des jetons et des jugements réels, les profils réels et adaptés, les deux fractions et les résultats recalculés selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]]. Un acte tardif alimente une vue ultérieure, sans modifier un dossier déjà clos, y compris les dossiers qui constatent une égalité parfaite ou l'absence de tout jugement.

## Acteurs en jeu

- **Driss** : membre de la communauté.
- **Membres susceptibles de voter** : allouent leurs Jetons de Priorité au Problème et jugent les Propositions d'Action correspondant au Problème.
- **Application reteKuneAgi** : constate les conditions de sélection, informe, enregistre.
- **Dépôt de communauté** : porte le Problème, la Proposition d'Action, les Jetons de Priorité et les jugements.

## Prérequis

- La Proposition d'Action a été publiée par son groupe de travail (scénario 21) et validée par le contrôle de conformité (scénario 47).
- Les membres susceptibles de voter ont priorisé le Problème par leurs Jetons de Priorité (scénario 30a) et jugé les Propositions d'Action concurrentes au Jugement Majoritaire (scénario 30b).
- La charte fixe le seuil de Jetons de Priorité sur le Problème et le quorum de jugements réels sous forme de fractions inclusives (`1/5` par défaut), ainsi que la mention majoritaire requise, calculée sur le profil adapté par R (valeurs par défaut du Glossaire métier).

## Étapes du scénario

1. Le vote sur la Proposition d'Action (scénario 30b) est permanent : c'est la satisfaction des cinq conditions suivantes qui le clôt :
   - le Problème a reçu un nombre de Jetons de Priorité `X_jetons` qui satisfait le seuil inclusif `1/5` de `M`, selon la vue définie ci-dessus ;
   - la Proposition d'Action est seule en tête du classement majoritaire parmi toutes les Propositions d'Action concurrentes qui répondent à ce Problème, selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et après application de la règle R ;
   - elle a reçu un nombre de jugements réels `X_jugements` qui satisfait le quorum inclusif `1/5` de `M`, sans compter les mentions synthétiques ajoutées par R ;
   - sa mention majoritaire, calculée sur le profil adapté par R, atteint le seuil requis par la charte ;
   - elle n'a pas été désélectionnée par manque d'Équipe de mise en œuvre (scénario 31b).

   La règle R construit les profils adaptés selon [[rKA Dossiers de calcul et seuils entiers]]. La procédure classe d'abord toutes les Propositions d'Action concurrentes avec R, puis vérifie sur celle qui arrive en tête le quorum de jugements réels, la mention majoritaire calculée sur le profil adapté, le seuil de Jetons de Priorité et l'absence de désélection. Les mentions synthétiques servent au classement et au calcul de cette mention majoritaire, jamais au quorum. Ce choix démocratique est explicite et assumé : une préférence claire ne dispense pas la proposition gagnante d'atteindre le quorum réel. Tant qu'une condition manque, le vote reste ouvert : les membres susceptibles de voter continuent de porter ou de modifier leurs jugements (scénario 30b) et d'allouer ou de retirer leurs Jetons de Priorité (scénario 30a).
2. Si une Proposition d'Action n'a aucun jugement réel alors que `N > 0`, son profil adapté contient `N` mentions synthétiques « À rejeter ». Elle participe au classement adapté, mais son nombre de jugements réels reste zéro : elle ne satisfait pas le quorum et ne peut pas être sélectionnée. Elle reste classée avec les autres propositions, sans passer avant elles ; si la proposition en tête échoue à une condition, le vote reste ouvert sans sélectionner la proposition suivante.
3. Si `N = 0`, toutes les Propositions d'Action concurrentes sont sans jugement réel et tous les profils réels et adaptés sont vides. Aucune mention majoritaire, aucun classement et aucun gagnant ne sont calculés. Aucune Proposition d'Action n'est sélectionnée et le vote reste ouvert. Le dossier constatant cette absence demeure immuable. Un jugement ultérieur alimente une nouvelle vue, sans modifier ce dossier.
4. Si `N > 0` et si le classement aboutit à une égalité parfaite, aucune Proposition d'Action n'est sélectionnée et le vote reste ouvert jusqu'à ce qu'un jugement réel les départage. Le dossier constatant l'égalité demeure immuable. Un jugement ultérieur alimente une nouvelle vue, sans modifier ce dossier.
5. Dès que la satisfaction de ces cinq conditions est constatée avec `N > 0` et sans égalité parfaite \[lors de l'exécution de la tâche de fond / *par Driss, membre*\], le vote est clos. L'application fige les vues des membres susceptibles de voter, des jetons et des jugements réels, puis calcule le dossier selon [[rKA Dossiers de calcul et seuils entiers]]. Les jugements reçus sont figés et plus aucun ne peut être porté ni modifié pour cette sélection (scénario 30b). Les résultats du Jugement Majoritaire sont calculés selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et la règle R, puis affichés comme dans le scénario 20, et tout membre peut refaire les calculs sur son propre téléphone ou ordinateur.
6. Le système réalise alors les opérations suivantes : il enregistre la Proposition d'Action comme sélectionnée avec l'empreinte du dossier de sélection ; il informe tous les membres de la communauté de ce résultat ; il informe les membres qui étaient participants du groupe de travail lorsque celui-ci a publié cette Proposition d'Action qu'ils ont l'option de participer à son Équipe de mise en œuvre (scénario 31b) ; il restitue à son propriétaire chacun des Jetons de Priorité qui avaient été alloués au Problème.
7. Le Problème reste ouvert à de nouveaux Jetons de Priorité, les Propositions d'Action qui lui sont rattachées conservent les jugements portés sur elles, et les cinq conditions de sélection restent valides. Si elles sont réunies à nouveau et aboutissent à la sélection d'une Proposition d'Action différente de celle précédemment sélectionnée, le statut de Proposition d'Action sélectionnée est transféré de la précédente Proposition d'Action à la nouvelle, et le système réalise alors les mêmes opérations que lors de la sélection de la précédente.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant S as Application reteKuneAgi
    participant C as Dépôt de communauté
    participant M as Membres susceptibles de voter
    participant EFG as Émile, Fatou et Gerhard
    S->>C: Calcule N et les profils adaptés par R
    alt N = 0
        C->>C: Dossier immuable, sans mention majoritaire ni gagnant
        C-->>M: Aucune sélection, vote ouvert, nouvelle vue après jugement
    else N > 0
        opt Proposition sans jugement réel
            C-->>M: N rejets synthétiques, quorum réel non atteint pour elle
        end
        S->>C: Classe toutes les propositions avec R
        alt Égalité parfaite
            C->>C: Dossier immuable, sans sélection
            C-->>M: Vote ouvert jusqu'à un jugement réel départageant
        else Proposition seule en tête
            S->>C: Vérifie quorum réel, mention du profil adapté et autres conditions
            alt Cinq conditions réunies
                S->>C: Constate les conditions sur une vue figée et référence les empreintes
                C-->>M: Vote clos, jugements réels figés, quorum hors mentions synthétiques
                C->>C: Enregistre le dossier de sélection et ses résultats rejouables
                C->>EFG: Informent de l'option de rejoindre l'Équipe de mise en œuvre (scénario 31b)
                C->>M: Restituent les Jetons de Priorité du Problème à leurs propriétaires
            else Condition manquante
                C-->>M: Vote ouvert, nouvelle vue après nouvel acte
            end
        end
    end
```

Ce diagramme montre que la sélection est la conséquence vérifiable de cinq conditions, et non la décision d'une personne. Le calcul suit [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et les profils R de [[rKA Dossiers de calcul et seuils entiers]]. La procédure classe d'abord toutes les Propositions d'Action concurrentes avec R, puis vérifie le quorum réel et les autres conditions sur celle qui arrive en tête. Le seuil de mention est calculé sur le profil adapté. R est un choix démocratique explicite et assumé : les mentions synthétiques ne deviennent ni des jugements réels ni des voix pour le quorum.

Si `N = 0`, aucun gagnant n'est calculé, personne n'est sélectionné et le vote reste ouvert. Une proposition sans jugement réel alors que `N > 0` participe au classement avec `N` mentions synthétiques « À rejeter », mais ne peut pas être sélectionnée sans satisfaire le quorum réel. En cas d'égalité parfaite, le dossier immuable ne sélectionne personne et le vote reste ouvert jusqu'à un jugement réel qui départage les Propositions d'Action. Dans l'exemple A/B, A est clairement préférée et arrive en tête du classement adapté, mais ses 19 jugements réels ne suffisent pas pour un quorum de 20 : aucune proposition n'est sélectionnée et le scrutin continue.

Avec `N > 0`, sans égalité et avec les cinq conditions réunies, le dossier fige les membres susceptibles de voter, les jetons et les jugements réels par empreinte. Il permet de rejouer les seuils entiers et de distinguer les jugements réels des mentions synthétiques. La restitution des Jetons de Priorité ferme la boucle ouverte au scénario 30a. Le Problème reste ouvert aux actes ultérieurs, qui alimentent une nouvelle vue sans modifier le dossier clos. La mise en œuvre et la désélection faute d'Équipe font l'objet du scénario 31b.

Cas d'utilisation : « Soutenir et sélectionner ». Retour à l'analyse : [[rKA Analyse]].