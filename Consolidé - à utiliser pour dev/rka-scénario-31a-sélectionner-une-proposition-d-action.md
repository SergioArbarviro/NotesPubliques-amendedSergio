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
resume: 'Scénario de sélection d''une Proposition d''Action par un processus de sélection permanent : cinq conditions, dont deux seuils inclusifs 1/5 de M, M étant les membres susceptibles de voter hors suspendus ; quorum calculé sur les jugements réels seulement, hors mentions synthétiques de la règle R ; seuil de mention calculé sur le profil adapté par R ; classement de toutes les propositions avec R avant vérification des conditions sur celle en tête ; vues et dossier identifiés par empreinte ; proposition sans jugement réel non sélectionnable, N = 0 et égalité parfaite sans sélection, vote ouvert, dossier immuable et nouvelle vue ensuite ; version de la Proposition figée après publication et validation ; jugements reçus après une clôture conservés hors du dossier clos et pris en compte lors d''une clôture ultérieure sur une nouvelle vue certifiée, lorsque les cinq conditions sont à nouveau réunies ; sélection effective seulement après certificat strict `3X > 2C` des copies, sous l''hypothèse de sécurité `3B < C`.'
schema_version: 1
uid: 01M9ZZ9K2PYW7H3T8X5D4QRBMC
date_creation: 2026-12-11
langue: fr
date_modification: 2026-12-31
metadata_verifiees: false
---

# **Sélectionner une Proposition d'Action**

## Résumé

Après sa publication par son groupe de travail (scénario 21) et sa validation par le contrôle de conformité (scénario 47), la version de la Proposition d'Action est figée et ne peut plus changer. Les jugements portent donc tous sur cette même version, sans migration entre versions. Un dossier candidat pour la Proposition d'Action « Louer un garage à vélos mobile à la municipalité » peut être constitué lorsque le Problème atteint son seuil de Jetons de Priorité, qu'elle est seule en tête du classement majoritaire selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et la règle R, qu'elle atteint le quorum de jugements réels et la mention majoritaire requise, calculée sur le profil adapté par R, et qu'elle n'a pas été désélectionnée par manque d'Équipe de mise en œuvre. Les deux seuils proportionnels sont des fractions inclusives `1/5` de `M` par défaut. `M` compte uniquement les membres susceptibles de voter, hors candidats, démissionnaires et membres suspendus. La satisfaction de ces conditions produit un dossier candidat, mais la sélection ne devient effective qu’après un certificat des copies éligibles vérifiant `3X > 2C`, sous l’hypothèse de sécurité `3B < C` définie dans [[rKA Coordination des vues et certificats de quorum]]. Ce quorum technique est distinct des seuils démocratiques de `M`.

Le processus de sélection reste permanent tant qu'une condition manque. La procédure classe d'abord toutes les Propositions d'Action concurrentes avec R selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et [[rKA Dossiers de calcul et seuils entiers]], puis vérifie sur celle qui arrive en tête le quorum de jugements réels, la mention majoritaire calculée sur le profil adapté, le seuil de Jetons de Priorité et l'absence de désélection. R est un choix démocratique explicite et assumé de rKA : les mentions synthétiques servent au classement, jamais au quorum, et une préférence claire ne dispense pas la proposition gagnante d'atteindre le quorum réel.

Une Proposition d'Action sans aucun jugement réel alors que `N > 0` reçoit `N` mentions synthétiques « À rejeter » dans son profil adapté. Elle participe au classement, mais ne satisfait pas le quorum de jugements réels et ne peut pas être sélectionnée. Si `N = 0`, tous les profils sont vides, aucune mention majoritaire ni gagnant n'est calculé, aucune Proposition d'Action n'est sélectionnée et le vote reste ouvert. Le dossier constatant cette absence demeure immuable et un jugement ultérieur alimente une nouvelle vue.

En cas d'égalité parfaite, aucune Proposition d'Action n'est sélectionnée et le vote reste ouvert jusqu'à ce qu'un jugement réel les départage. Le dossier constatant l'égalité demeure immuable et un jugement ultérieur alimente une nouvelle vue. Lorsque les cinq conditions sont réunies avec `N > 0` et sans égalité parfaite, les vues sont figées dans un dossier candidat provisoire. Tant que le quorum technique des copies n’est pas atteint, le vote reste ouvert et aucun effet effectif n’est produit. Après certification, la sélection référence les empreintes du dossier et du certificat, les Jetons de Priorité sont restitués une seule fois et les anciens participants du groupe sont informés de l'option de rejoindre l'Équipe de mise en œuvre. Le Problème reste ouvert : une vue et une époque ultérieures peuvent sélectionner une autre Proposition d'Action avec un nouveau certificat, sans modifier le dossier clos.

La clôture visée ici est celle du dépouillement collectif de ce scénario, non le vote individuel du scénario 30b. Seuls les jugements inclus dans la vue figée et certifiée sont pris en compte pour cette clôture. Les jugements et remplacements reçus ensuite sont conservés dans le dépôt, mais exclus du dossier clos : ils ne modifient ni son résultat ni la sélection certifiée. Ils seront pris en compte lors d'une clôture ultérieure lorsqu'ils seront inclus dans une nouvelle vue figée, les cinq conditions étant à nouveau vérifiées et un nouveau certificat obtenu. Le dossier antérieur demeure rejouable avec les jugements qu'il contenait.

## Règles de calcul

Les seuils de Jetons de Priorité et de quorum de jugements sont des fractions inclusives, avec `1/5` comme valeur par défaut. Pour chaque vue de calcul, `M` est le nombre de **membres susceptibles de voter** : il exclut les candidats, les démissionnaires et les membres suspendus. Seuls les actes courants de ces membres entrent dans les mesures. Les listes et les vues sont identifiées par empreinte selon [[rKA Dossiers de calcul et seuils entiers]]. La vue référence aussi l'empreinte de la version figée de la Proposition d'Action. Cette version ne change pas après publication et validation, donc aucune règle de migration des jugements entre versions n'est nécessaire.

- Pour le seuil de Jetons de Priorité, `X` est le nombre de jetons actuellement alloués au Problème par les membres compris dans `M`.
- Pour le quorum, `X` est le nombre de **jugements réels** retenus dans la vue figée pour la clôture examinée, portés sur la Proposition d'Action par les membres compris dans `M`. Les jugements reçus après cette clôture sont exclus de ce dossier, même s'ils sont conservés. Les mentions synthétiques « À rejeter » ajoutées par la règle R sont exclues de ce quorum.

La règle R produit les profils adaptés nécessaires au classement au Jugement Majoritaire selon [[rKA Dossiers de calcul et seuils entiers]]. Les mentions synthétiques ne deviennent jamais des jugements réels et ne comptent pas dans le quorum. Le seuil de mention requis est calculé sur le profil adapté par R. La procédure classe d'abord toutes les Propositions d'Action concurrentes avec R, puis vérifie sur celle qui arrive en tête le quorum de jugements réels et les autres conditions de sélection ; elle ne filtre pas les propositions avant le classement.

Une proposition sans aucun jugement réel alors que `N > 0` a un profil adapté de `N` mentions synthétiques « À rejeter ». Elle participe au classement adapté, mais son nombre de jugements réels reste zéro : elle ne satisfait pas le quorum et ne peut pas être sélectionnée. Si `N = 0`, tous les profils réels et adaptés sont vides, aucune mention majoritaire ni gagnant n'est calculé, aucune proposition n'est sélectionnée et le vote reste ouvert. Le dossier de cette branche demeure immuable et un jugement ultérieur alimente une nouvelle vue.

Le dossier de sélection référence la charte, la liste des membres susceptibles de voter, l'empreinte de la version figée de la Proposition d'Action, les vues des jetons et des jugements réels, les profils réels et adaptés, les deux fractions et les résultats recalculés selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]]. Pour la coordination, il est encapsulé dans une vue qui référence aussi le domaine, l’époque et la version du registre des copies selon [[rKA Dossiers de calcul et seuils entiers]]. Un acte tardif alimente une vue et une époque ultérieures, sans modifier un dossier candidat ou certifié, y compris les dossiers qui constatent une égalité parfaite ou l'absence de tout jugement. Un jugement ou un remplacement postérieur à une clôture est conservé mais exclu du dossier clos. Il ne sera pris en compte que s'il est inclus dans la vue d'une clôture ultérieure, lorsque les cinq conditions sont à nouveau vérifiées et qu'un nouveau certificat est obtenu.

## Acteurs en jeu

- **Driss** : membre de la communauté.
- **Membres susceptibles de voter** : allouent leurs Jetons de Priorité au Problème et jugent les Propositions d'Action correspondant au Problème. Ils peuvent déposer de nouveaux jugements ou remplacements après une clôture pour une clôture ultérieure.
- **Application reteKuneAgi** : référence la version figée de la Proposition, constate les conditions de sélection, constitue le dossier candidat, distingue les jugements retenus dans chaque vue close de ceux conservés pour une clôture ultérieure, vérifie le certificat, informe en distinguant le provisoire du confirmé et enregistre les effets une seule fois.
- **Copies éligibles** : examinent la même vue, la recalculent et signent au plus une attestation par domaine et époque selon [[rKA Coordination des vues et certificats de quorum]].
- **Dépôt de communauté** : porte le Problème, la version figée de la Proposition d'Action, les Jetons de Priorité, tous les jugements et remplacements, y compris ceux reçus après une clôture, le registre des copies, les attestations et les certificats.

## Prérequis

- La Proposition d'Action a été publiée par son groupe de travail (scénario 21) et validée par le contrôle de conformité (scénario 47). Sa version est alors figée et ne peut plus changer : les jugements portent tous sur cette version, sans cas de migration entre versions.
- Les membres susceptibles de voter ont priorisé le Problème par leurs Jetons de Priorité (scénario 30a) et jugé les Propositions d'Action concurrentes au Jugement Majoritaire (scénario 30b).
- La charte fixe le seuil de Jetons de Priorité sur le Problème et le quorum de jugements réels sous forme de fractions inclusives (`1/5` par défaut), ainsi que la mention majoritaire requise, calculée sur le profil adapté par R (valeurs par défaut du Glossaire métier).
- Le domaine de coordination et le registre courant des copies sont disponibles, avec leurs versions et empreintes. Les copies éligibles appliquent l’hypothèse `3B < C` et le quorum strict `3X > 2C` selon [[rKA Coordination des vues et certificats de quorum]].

## Étapes du scénario

1. Le vote individuel sur la Proposition d'Action relève du scénario 30b. Le dépouillement collectif de ce scénario 31a reste permanent tant qu'une condition manque : la satisfaction des cinq conditions suivantes permet de constituer un dossier candidat, et seul le certificat de quorum des copies clôt ensuite ce dépouillement pour cette sélection :
   - le Problème a reçu un nombre de Jetons de Priorité `X_jetons` qui satisfait le seuil inclusif `1/5` de `M`, selon la vue définie ci-dessus ;
   - la Proposition d'Action est seule en tête du classement majoritaire parmi toutes les Propositions d'Action concurrentes qui répondent à ce Problème, selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et après application de la règle R ;
   - elle a reçu un nombre de jugements réels `X_jugements` qui satisfait le quorum inclusif `1/5` de `M`, sans compter les mentions synthétiques ajoutées par R ;
   - sa mention majoritaire, calculée sur le profil adapté par R, atteint le seuil requis par la charte ;
   - elle n'a pas été désélectionnée par manque d'Équipe de mise en œuvre (scénario 31b).

   La règle R construit les profils adaptés selon [[rKA Dossiers de calcul et seuils entiers]]. La procédure classe d'abord toutes les Propositions d'Action concurrentes avec R, puis vérifie sur celle qui arrive en tête le quorum de jugements réels, la mention majoritaire calculée sur le profil adapté, le seuil de Jetons de Priorité et l'absence de désélection. Les mentions synthétiques servent au classement et au calcul de cette mention majoritaire, jamais au quorum. Ce choix démocratique est explicite et assumé : une préférence claire ne dispense pas la proposition gagnante d'atteindre le quorum réel. Tant qu'une condition démocratique manque ou que le certificat technique est absent, le vote reste ouvert : les membres susceptibles de voter continuent de porter ou de modifier leurs jugements (scénario 30b) et d'allouer ou de retirer leurs Jetons de Priorité (scénario 30a). Ces actes alimentent une nouvelle vue et une nouvelle époque sans modifier le dossier candidat en cours d’examen. Après une clôture certifiée, les nouveaux jugements et remplacements sont conservés pour une clôture ultérieure selon l'étape 9, sans modifier la sélection close.
2. Si une Proposition d'Action n'a aucun jugement réel alors que `N > 0`, son profil adapté contient `N` mentions synthétiques « À rejeter ». Elle participe au classement adapté, mais son nombre de jugements réels reste zéro : elle ne satisfait pas le quorum et ne peut pas être sélectionnée. Elle reste classée avec les autres propositions, sans passer avant elles ; si la proposition en tête échoue à une condition, le vote reste ouvert sans sélectionner la proposition suivante.
3. Si `N = 0`, toutes les Propositions d'Action concurrentes sont sans jugement réel et tous les profils réels et adaptés sont vides. Aucune mention majoritaire, aucun classement et aucun gagnant ne sont calculés. Aucune Proposition d'Action n'est sélectionnée et le vote reste ouvert. Le dossier constatant cette absence demeure immuable. Un jugement ultérieur alimente une nouvelle vue, sans modifier ce dossier.
4. Si `N > 0` et si le classement aboutit à une égalité parfaite, aucune Proposition d'Action n'est sélectionnée et le vote reste ouvert jusqu'à ce qu'un jugement réel les départage. Le dossier constatant l'égalité demeure immuable. Un jugement ultérieur alimente une nouvelle vue, sans modifier ce dossier.
5. Dès que la satisfaction de ces cinq conditions est constatée avec `N > 0` et sans égalité parfaite \[lors de l'exécution de la tâche de fond / *par Driss, membre*\], l'application fige une vue candidate de la version figée de la Proposition, des membres susceptibles de voter, des jetons et des seuls jugements réels retenus pour cette clôture, puis calcule un dossier provisoire selon [[rKA Dossiers de calcul et seuils entiers]]. À ce stade, le vote n’est pas clos et aucun effet effectif n’est produit. Les résultats du Jugement Majoritaire sont calculés selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et la règle R, puis affichés comme provisoires selon le scénario 20. Tout membre peut refaire les calculs sur son propre téléphone ou ordinateur.
6. Les copies éligibles examinent la même vue et signent au plus une attestation par domaine et époque. Si `X` copies distinctes valides atteignent le quorum strict `3X > 2C` pour le registre source de `C` copies, le certificat est assemblé et vérifié selon [[rKA Coordination des vues et certificats de quorum]]. Seul ce certificat clôt le dépouillement collectif du scrutin pour cette sélection et fige la vue des jugements retenus dans ce dossier. Il n'exclut pas la conservation de jugements ou remplacements ultérieurs pour une clôture ultérieure. Si le quorum n’est pas atteint, le dossier demeure provisoire, le vote reste ouvert et aucune restitution ni information confirmée n’a lieu.
7. Après vérification du certificat, le système enregistre la Proposition d'Action comme sélectionnée avec les empreintes du dossier et du certificat ; il informe tous les membres de la communauté de ce résultat confirmé ; il informe les membres qui étaient participants du groupe de travail lors de la publication qu'ils ont l'option de participer à son Équipe de mise en œuvre (scénario 31b) ; il restitue à son propriétaire chacun des Jetons de Priorité qui avaient été alloués au Problème. Ces effets référencent le certificat et sont idempotents : leur rejeu ne produit aucun doublon.
8. Le Problème reste ouvert à de nouveaux Jetons de Priorité et les Propositions d'Action qui lui sont rattachées conservent tous leurs jugements, y compris ceux reçus après une clôture. Les cinq conditions de sélection restent valides. Une clôture ultérieure examine une nouvelle vue, avec une époque strictement supérieure et un nouveau certificat. Si elle aboutit à la sélection d'une Proposition d'Action différente de celle précédemment sélectionnée, le transfert du statut suit cette même procédure. L’état courant est celui du certificat valide d’époque la plus élevée et le système réalise alors les mêmes opérations idempotentes que lors de la sélection précédente.
9. Les jugements et remplacements reçus après une clôture sont conservés dans le dépôt avec leurs identifiants stables et leurs références de remplacement. Ils ne sont pas pris en compte dans le dossier clos et ne modifient ni son résultat ni la sélection certifiée. Ils seront pris en compte lors d'une clôture ultérieure uniquement s'ils sont inclus dans la nouvelle vue figée lorsque les cinq conditions sont à nouveau vérifiées. Ainsi, un remplacement de « Passable » par « Bien » reçu après la clôture ne change pas le dossier clos, mais pourra être retenu dans la vue d'une clôture ultérieure. Le dossier antérieur demeure rejouable avec les jugements qu'il contenait, sans réécriture.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant S as Application reteKuneAgi
    participant C as Dépôt de communauté
    participant M as Membres susceptibles de voter
    participant K as Copies éligibles
    participant EFG as Émile, Fatou et Gerhard
    S->>C: Lit la version figée de la Proposition d'Action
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
                S->>C: Fige une vue candidate et calcule le dossier provisoire
                C-->>M: Résultat provisoire, vote toujours ouvert
                S->>K: Diffuse la vue et le dossier
                K->>K: Recalcule et signe au plus une vue par époque
                K-->>S: Attestations pour la même vue
                alt Quorum strict atteint
                    S->>C: Vérifie le certificat 3X > 2C et enregistre la sélection
                    C-->>M: Dépouillement clos et résultat confirmé
                    C->>EFG: Informe de l'option de rejoindre l'Équipe (scénario 31b)
                    C->>M: Restitue les Jetons une seule fois
                    C-->>M: Jugements ultérieurs conservés, exclus de ce dossier
                    C->>C: Réexamen lors d'une clôture ultérieure sur nouvelle vue certifiée
                else Quorum absent
                    C-->>M: Aucun effet effectif, vote ouvert, nouvelle époque
                end
            else Condition manquante
                C-->>M: Vote ouvert, nouvelle vue après nouvel acte
            end
        end
    end
```

La version de la Proposition d'Action est figée après sa publication et sa validation. Il n'existe donc pas de changement de version nécessitant une migration des jugements. Le présent scénario porte le dépouillement collectif des jugements, tandis que le scénario 30b porte le vote individuel.

Ce diagramme montre que la sélection est la conséquence vérifiable de cinq conditions démocratiques puis d’un certificat technique, et non la décision d'une personne. Le calcul suit [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et les profils R de [[rKA Dossiers de calcul et seuils entiers]]. La procédure classe d'abord toutes les Propositions d'Action concurrentes avec R, puis vérifie le quorum réel et les autres conditions sur celle qui arrive en tête. Le seuil de mention est calculé sur le profil adapté. R est un choix démocratique explicite et assumé : les mentions synthétiques ne deviennent ni des jugements réels ni des voix pour le quorum.

Si `N = 0`, aucun gagnant n'est calculé, personne n'est sélectionné et le vote reste ouvert. Une proposition sans jugement réel alors que `N > 0` participe au classement avec `N` mentions synthétiques « À rejeter », mais ne peut pas être sélectionnée sans satisfaire le quorum réel. En cas d'égalité parfaite, le dossier immuable ne sélectionne personne et le vote reste ouvert jusqu'à un jugement réel qui départage les Propositions d'Action. Dans l'exemple A/B, A est clairement préférée et arrive en tête du classement adapté, mais ses 19 jugements réels ne suffisent pas pour un quorum de 20 : aucune proposition n'est sélectionnée et le scrutin continue.

Avec `N > 0`, sans égalité et avec les cinq conditions réunies, le dossier candidat fige les membres susceptibles de voter, les jetons et les jugements réels par empreinte. Il permet de rejouer les seuils entiers et de distinguer les jugements réels des mentions synthétiques, mais ne suffit pas à produire des effets. Le certificat strict `3X > 2C` est vérifié sous l’hypothèse `3B < C` selon [[rKA Coordination des vues et certificats de quorum]]. Après certification, la restitution des Jetons de Priorité ferme la boucle ouverte au scénario 30a et ses rejeux sont sans effet. Le Problème reste ouvert aux actes ultérieurs, qui alimentent une nouvelle vue et une nouvelle époque sans modifier le dossier clos. La mise en œuvre et la désélection faute d'Équipe font l'objet du scénario 31b.

Après une clôture certifiée, les jugements et remplacements reçus ultérieurement sont conservés mais ne sont pas comptés dans le dossier clos. Ils seront examinés lors d'une clôture ultérieure, uniquement dans une nouvelle vue figée lorsque les cinq conditions sont à nouveau vérifiées et avec un nouveau certificat. Cette conservation ne réécrit ni le précédent dépouillement ni la sélection déjà certifiée.

Cas d'utilisation : « Soutenir et sélectionner ». Retour à l'analyse : [[rKA Analyse]].