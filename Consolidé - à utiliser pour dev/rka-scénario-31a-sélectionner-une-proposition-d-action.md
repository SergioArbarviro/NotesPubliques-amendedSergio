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
resume: 'Scénario de sélection d''une Proposition d''Action par un processus de sélection permanent pour chaque couple (Problème, Proposition d''Action) : statut de sélection et jugements propres au couple, sans réutilisation entre Problèmes ; cinq conditions, dont deux seuils inclusifs 1/5 de M, M étant les membres susceptibles de voter hors suspendus ; quorum calculé sur les jugements réels du couple seulement, hors mentions synthétiques de la règle R ; seuil de mention calculé sur le profil adapté par R ; classement des propositions concurrentes pour le même Problème avec R avant vérification des conditions sur celle en tête ; vues et dossier identifiés par empreinte ; proposition sans jugement réel non sélectionnable, N = 0 et égalité parfaite sans sélection, vote ouvert, dossier immuable et nouvelle vue ensuite ; version de la Proposition figée après publication et validation ; jugements reçus après une clôture conservés hors du dossier clos et pris en compte lors d''une clôture ultérieure du même couple sur une nouvelle vue certifiée, lorsque les cinq conditions sont à nouveau réunies ; sélection effective du couple seulement après certificat strict `3X > 2C` des copies, sous l''hypothèse de sécurité `3B < C`.'
schema_version: 1
uid: 01M9ZZ9K2PYW7H3T8X5D4QRBMC
date_creation: 2026-12-11
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Sélectionner une Proposition d'Action**

## Résumé

Après sa publication par son groupe de travail (scénario 21) et sa validation par le contrôle de conformité (scénario 47), la version de la Proposition d'Action est figée et ne peut plus changer. Les jugements portent donc tous sur cette même version, sans migration entre versions. Le statut de sélection et les jugements sont propres au couple `(Problème, Proposition d'Action)` : une même action peut être sélectionnée pour P, pour Q, pour les deux ou pour aucun, indépendamment. Les jugements recueillis pour P ne servent pas à Q, car une action peut être efficace pour répondre à P et complètement inappropriée pour Q. Un dossier candidat pour le couple formé par le Problème et la Proposition d'Action « Louer un garage à vélos mobile à la municipalité » peut être constitué lorsque le Problème atteint son seuil de Jetons de Priorité, que la Proposition est seule en tête du classement majoritaire pour ce Problème selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et la règle R, qu'elle atteint le quorum de jugements réels pour ce couple et la mention majoritaire requise, calculée sur le profil adapté par R, et qu'elle n'a pas été désélectionnée pour ce couple par manque d'Équipe de mise en œuvre. Les deux seuils proportionnels sont des fractions inclusives `1/5` de `M` par défaut. `M` compte uniquement les membres susceptibles de voter, hors candidats, démissionnaires et membres suspendus. La satisfaction de ces conditions produit un dossier candidat, mais la sélection du couple ne devient effective qu’après un certificat des copies éligibles vérifiant `3X > 2C`, sous l’hypothèse de sécurité `3B < C` définie dans [[rKA Coordination des vues et certificats de quorum]]. Ce quorum technique est distinct des seuils démocratiques de `M`.

Le processus de sélection reste permanent pour chaque couple tant qu'une condition manque. La procédure classe d'abord toutes les Propositions d'Action concurrentes qui répondent au même Problème, en utilisant uniquement les jugements portés pour ce Problème, avec R selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et [[rKA Dossiers de calcul et seuils entiers]], puis vérifie sur celle qui arrive en tête le quorum de jugements réels du couple, la mention majoritaire calculée sur le profil adapté, le seuil de Jetons de Priorité du Problème et l'absence de désélection du couple. Les jugements, les profils et la référence `N` de R sont calculés séparément pour chaque Problème, sans mutualisation entre P et Q. R est un choix démocratique explicite et assumé de rKA : les mentions synthétiques servent au classement, jamais au quorum, et une préférence claire ne dispense pas la proposition gagnante d'atteindre le quorum réel du couple.

Une Proposition d'Action sans aucun jugement réel pour le Problème examiné alors que `N > 0` reçoit `N` mentions synthétiques « À rejeter » dans son profil adapté, `N` étant calculé pour ce Problème. Elle participe au classement de ce Problème, mais ne satisfait pas le quorum de jugements réels du couple et ne peut pas être sélectionnée pour celui-ci. Si `N = 0` pour ce Problème, tous les profils de ses candidates sont vides, aucune mention majoritaire ni gagnant n'est calculé, aucune Proposition d'Action n'est sélectionnée pour ce Problème et le vote reste ouvert. Le dossier constatant cette absence demeure immuable et un jugement ultérieur pour ce Problème alimente une nouvelle vue, sans modifier les autres couples.

En cas d'égalité parfaite pour le Problème examiné, aucune Proposition d'Action n'est sélectionnée pour ce Problème et son vote reste ouvert jusqu'à ce qu'un jugement réel pour ce Problème les départage. Le dossier constatant l'égalité demeure immuable et un jugement ultérieur pour ce Problème alimente une nouvelle vue, sans modifier les autres couples. Lorsque les cinq conditions sont réunies pour le couple avec `N > 0` et sans égalité parfaite, les vues sont figées dans un dossier candidat provisoire. Tant que le quorum technique des copies n’est pas atteint, le vote reste ouvert et aucun effet effectif n’est produit. Après certification, la sélection du couple référence les empreintes du dossier et du certificat, les Jetons de Priorité alloués à ce Problème sont restitués une seule fois et les anciens participants du groupe sont informés de l'option de rejoindre l'Équipe définie pour ce couple. Le Problème reste ouvert : une vue et une époque ultérieures peuvent sélectionner une autre Proposition d'Action pour ce Problème avec un nouveau certificat, sans modifier le dossier clos ni le statut de la précédente Proposition pour un autre Problème.

La clôture visée ici est celle du dépouillement collectif de ce scénario pour le couple examiné, non le vote individuel du scénario 30b. Seuls les jugements portés pour ce couple et inclus dans la vue figée et certifiée sont pris en compte pour cette clôture ; ceux recueillis pour P ne servent jamais à Q. Les jugements et remplacements reçus ensuite pour ce couple sont conservés dans le dépôt, mais exclus du dossier clos : ils ne modifient ni son résultat ni la sélection certifiée du couple. Ils seront pris en compte lors d'une clôture ultérieure du même couple lorsqu'ils seront inclus dans une nouvelle vue figée, les cinq conditions étant à nouveau vérifiées et un nouveau certificat obtenu. Le dossier antérieur demeure rejouable avec les jugements qu'il contenait, et les autres couples sont inchangés.

## Règles de calcul

Les seuils de Jetons de Priorité et de quorum de jugements sont des fractions inclusives, avec `1/5` comme valeur par défaut, calculées pour chaque couple `(Problème, Proposition d'Action)`. Pour chaque vue de calcul, `M` est le nombre de **membres susceptibles de voter** : il exclut les candidats, les démissionnaires et les membres suspendus. Seuls les actes courants de ces membres entrant dans les mesures du Problème ou du couple examiné sont retenus. Les listes et les vues sont identifiées par empreinte selon [[rKA Dossiers de calcul et seuils entiers]]. La vue référence les identifiants du Problème et de la Proposition d'Action ainsi que l'empreinte de la version figée de celle-ci. Les jugements et les profils sont propres au couple et ne sont jamais réutilisés pour un autre Problème. Cette version ne change pas après publication et validation, donc aucune règle de migration des jugements entre versions n'est nécessaire.

- Pour le seuil de Jetons de Priorité, `X` est le nombre de jetons actuellement alloués au Problème examiné par les membres compris dans `M`.
- Pour le quorum, `X` est le nombre de **jugements réels** retenus dans la vue figée pour la clôture examinée, portés sur la Proposition d'Action pour ce Problème par les membres compris dans `M`, donc pour le couple examiné. Un jugement recueilli pour un autre Problème est exclu, même s'il concerne la même Proposition et le même membre. Les jugements reçus après cette clôture sont exclus de ce dossier, même s'ils sont conservés. Les mentions synthétiques « À rejeter » ajoutées par la règle R sont exclues de ce quorum.

La règle R produit les profils adaptés nécessaires au classement au Jugement Majoritaire selon [[rKA Dossiers de calcul et seuils entiers]]. Pour le Problème examiné, elle utilise seulement les jugements portés pour les couples de ce Problème et calcule `N` séparément de tout autre Problème. Les mentions synthétiques ne deviennent jamais des jugements réels et ne comptent pas dans le quorum. Le seuil de mention requis est calculé sur le profil adapté par R. La procédure classe d'abord toutes les Propositions d'Action concurrentes pour ce Problème avec R, puis vérifie sur celle qui arrive en tête le quorum de jugements réels du couple et les autres conditions de sélection ; elle ne filtre pas les propositions avant le classement.

Une proposition sans aucun jugement réel pour le Problème examiné alors que `N > 0` a un profil adapté de `N` mentions synthétiques « À rejeter », avec `N` calculé pour ce Problème. Elle participe au classement adapté de ce Problème, mais son nombre de jugements réels pour le couple reste zéro : elle ne satisfait pas le quorum et ne peut pas être sélectionnée pour ce couple. Si `N = 0` pour ce Problème, tous les profils réels et adaptés de ses candidates sont vides, aucune mention majoritaire ni gagnant n'est calculé, aucune proposition n'est sélectionnée pour ce Problème et le vote reste ouvert. Le dossier de cette branche demeure immuable et un jugement ultérieur pour ce Problème alimente une nouvelle vue, sans modifier les autres couples.

Le dossier de sélection du couple référence la charte, l'identifiant du Problème, la liste des membres susceptibles de voter, l'empreinte de la version figée de la Proposition d'Action, les vues des jetons du Problème et des jugements réels du couple, les profils réels et adaptés, les deux fractions et les résultats recalculés selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]]. Pour la coordination, il est encapsulé dans une vue qui référence aussi le domaine, l’époque et la version du registre des copies selon [[rKA Dossiers de calcul et seuils entiers]]. Un acte tardif pour ce couple alimente une vue et une époque ultérieures, sans modifier un dossier candidat ou certifié, y compris les dossiers qui constatent une égalité parfaite ou l'absence de tout jugement, ni modifier un autre couple. Un jugement ou un remplacement postérieur à une clôture pour ce couple est conservé mais exclu du dossier clos. Il ne sera pris en compte que s'il est inclus dans la vue d'une clôture ultérieure du même couple, lorsque les cinq conditions sont à nouveau vérifiées et qu'un nouveau certificat est obtenu.

## Acteurs en jeu

- **Driss** : membre de la communauté.
- **Membres susceptibles de voter** : allouent leurs Jetons de Priorité au Problème et jugent les Propositions d'Action séparément pour chaque Problème. Ils peuvent déposer de nouveaux jugements ou remplacements pour un couple après une clôture de ce couple en vue d'une clôture ultérieure du même couple.
- **Application reteKuneAgi** : référence la version figée de la Proposition et le couple examiné, constate les conditions de sélection de ce couple, constitue son dossier candidat, distingue les jugements du couple retenus dans chaque vue close de ceux conservés pour une clôture ultérieure, vérifie le certificat du couple, informe en distinguant le provisoire du confirmé et enregistre les effets du couple une seule fois, sans modifier le statut d'un autre couple.
- **Copies éligibles** : examinent la même vue du couple, la recalculent et signent au plus une attestation par domaine et époque selon [[rKA Coordination des vues et certificats de quorum]].
- **Dépôt de communauté** : porte les Problèmes, la version figée de la Proposition d'Action, les Jetons de Priorité par Problème, les jugements et remplacements rattachés à leur couple, y compris ceux reçus après une clôture, les statuts de sélection par couple, le registre des copies, les attestations et les certificats.

## Prérequis

- La Proposition d'Action a été publiée par son groupe de travail (scénario 21) et validée par le contrôle de conformité (scénario 47). Sa version est alors figée et ne peut plus changer : les jugements de chaque couple portent tous sur cette version, sans cas de migration entre versions.
- Les membres susceptibles de voter ont priorisé le Problème par leurs Jetons de Priorité (scénario 30a) et jugé les Propositions d'Action concurrentes pour ce Problème au Jugement Majoritaire (scénario 30b), sans réutiliser les jugements portés pour un autre Problème.
- La charte fixe le seuil de Jetons de Priorité sur le Problème et le quorum de jugements réels du couple sous forme de fractions inclusives (`1/5` par défaut), ainsi que la mention majoritaire requise pour ce couple, calculée sur le profil adapté par R (valeurs par défaut du Glossaire métier).
- Le domaine de coordination et le registre courant des copies sont disponibles, avec leurs versions et empreintes. Les copies éligibles appliquent l’hypothèse `3B < C` et le quorum strict `3X > 2C` selon [[rKA Coordination des vues et certificats de quorum]]. Les certificats de couples différents ne sont pas interchangeables.

## Étapes du scénario

1. Le vote individuel pour le couple `(Problème, Proposition d'Action)` relève du scénario 30b. Le dépouillement collectif de ce scénario 31a pour ce couple reste permanent tant qu'une condition manque : la satisfaction des cinq conditions suivantes permet de constituer un dossier candidat du couple, et seul le certificat de quorum des copies pour ce couple clôt ensuite ce dépouillement pour cette sélection :
   - le Problème a reçu un nombre de Jetons de Priorité `X_jetons` qui satisfait le seuil inclusif `1/5` de `M`, selon la vue définie ci-dessus ;
   - la Proposition d'Action est seule en tête du classement majoritaire parmi toutes les Propositions d'Action concurrentes qui répondent à ce Problème, calculé avec les seuls jugements portés pour ce Problème selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et après application de la règle R ;
   - elle a reçu pour ce couple un nombre de jugements réels `X_jugements` qui satisfait le quorum inclusif `1/5` de `M`, sans compter les mentions synthétiques ajoutées par R ni les jugements portés pour un autre Problème ;
   - sa mention majoritaire pour ce couple, calculée sur le profil adapté par R à partir des jugements de ce Problème, atteint le seuil requis par la charte ;
   - elle n'a pas été désélectionnée pour ce couple par manque d'Équipe de mise en œuvre (scénario 31b).

   La règle R construit les profils adaptés à partir des seuls jugements de ce Problème selon [[rKA Dossiers de calcul et seuils entiers]]. La procédure classe d'abord toutes les Propositions d'Action concurrentes pour ce Problème avec R, puis vérifie sur celle qui arrive en tête le quorum de jugements réels du couple, la mention majoritaire calculée sur le profil adapté, le seuil de Jetons de Priorité du Problème et l'absence de désélection du couple. Les mentions synthétiques servent au classement et au calcul de cette mention majoritaire, jamais au quorum. Ce choix démocratique est explicite et assumé : une préférence claire ne dispense pas la proposition gagnante d'atteindre le quorum réel du couple. Tant qu'une condition démocratique du couple manque ou que le certificat technique du couple est absent, le vote pour ce Problème reste ouvert : les membres susceptibles de voter continuent de porter ou de modifier leurs jugements pour chaque couple (scénario 30b) et d'allouer ou de retirer leurs Jetons de Priorité sur le Problème (scénario 30a). Ces actes alimentent une nouvelle vue et une nouvelle époque du couple concerné sans modifier le dossier candidat en cours d’examen. Après une clôture certifiée du couple, les nouveaux jugements et remplacements pour ce couple sont conservés pour une clôture ultérieure selon l'étape 9, sans modifier la sélection close ni les autres couples.
2. Si une Proposition d'Action n'a aucun jugement réel pour le Problème examiné alors que `N > 0`, son profil adapté contient `N` mentions synthétiques « À rejeter », calculées pour ce Problème. Elle participe au classement adapté de ce Problème, mais son nombre de jugements réels pour le couple reste zéro : elle ne satisfait pas le quorum et ne peut pas être sélectionnée pour ce couple. Elle reste classée avec les autres propositions de ce Problème, sans passer avant elles ; si la proposition en tête échoue à une condition, le vote pour ce Problème reste ouvert sans sélectionner la proposition suivante.
3. Si `N = 0` pour le Problème examiné, toutes les Propositions d'Action concurrentes qui lui répondent sont sans jugement réel pour ce Problème et tous leurs profils réels et adaptés sont vides. Aucune mention majoritaire, aucun classement et aucun gagnant ne sont calculés pour ce Problème. Aucune Proposition d'Action n'est sélectionnée pour ce Problème et son vote reste ouvert. Le dossier constatant cette absence demeure immuable. Un jugement ultérieur pour ce Problème alimente une nouvelle vue, sans modifier ce dossier ni les autres couples.
4. Si `N > 0` pour le Problème examiné et si son classement aboutit à une égalité parfaite, aucune Proposition d'Action n'est sélectionnée pour ce Problème et son vote reste ouvert jusqu'à ce qu'un jugement réel pour ce Problème les départage. Le dossier constatant l'égalité demeure immuable. Un jugement ultérieur pour ce Problème alimente une nouvelle vue, sans modifier ce dossier ni les autres couples.
5. Dès que la satisfaction de ces cinq conditions du couple est constatée avec `N > 0` et sans égalité parfaite \[lors de l'exécution de la tâche de fond / *par Driss, membre*\], l'application fige une vue candidate du couple comprenant les identifiants du Problème et de la Proposition, la version figée de celle-ci, les membres susceptibles de voter, les jetons du Problème et les seuls jugements réels portés pour ce couple et retenus pour cette clôture, puis calcule un dossier provisoire du couple selon [[rKA Dossiers de calcul et seuils entiers]]. À ce stade, le vote n’est pas clos et aucun effet effectif n’est produit pour ce couple. Les résultats du Jugement Majoritaire pour ce Problème sont calculés selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et la règle R, puis affichés comme provisoires selon le scénario 20. Tout membre peut refaire les calculs du couple sur son propre téléphone ou ordinateur.
6. Les copies éligibles examinent la même vue du couple et signent au plus une attestation par domaine et époque. Si `X` copies distinctes valides atteignent le quorum strict `3X > 2C` pour le registre source de `C` copies, le certificat du couple est assemblé et vérifié selon [[rKA Coordination des vues et certificats de quorum]]. Seul ce certificat clôt le dépouillement collectif du scrutin pour ce couple et fige la vue de ses jugements retenus dans ce dossier. Il ne peut pas être réutilisé pour un autre couple et n'exclut pas la conservation de jugements ou remplacements ultérieurs du couple pour une clôture ultérieure. Si le quorum n’est pas atteint, le dossier du couple demeure provisoire, le vote pour ce Problème reste ouvert et aucune restitution ni information confirmée n’a lieu pour ce couple.
7. Après vérification du certificat du couple, le système enregistre le couple `(Problème, Proposition d'Action)` comme sélectionné avec les empreintes du dossier et du certificat, sans modifier le statut de la même Proposition pour un autre Problème ; il informe tous les membres de la communauté de ce résultat confirmé pour ce couple ; il informe les membres qui étaient participants du groupe de travail lors de la publication qu'ils ont l'option de participer à l'Équipe définie pour ce couple (scénario 31b) ; il restitue à son propriétaire chacun des Jetons de Priorité qui avaient été alloués à ce Problème, sans toucher aux allocations faites à d'autres Problèmes. Ces effets référencent le certificat du couple et sont idempotents : leur rejeu ne produit aucun doublon.
8. Le Problème reste ouvert à de nouveaux Jetons de Priorité et les Propositions d'Action qui lui sont rattachées conservent tous leurs jugements pour ce Problème, y compris ceux reçus après une clôture d'un couple. Les cinq conditions de sélection restent valides pour chaque couple. Une clôture ultérieure examine une nouvelle vue pour ce Problème, avec une époque strictement supérieure et un nouveau certificat pour le couple candidat. Si elle aboutit à la sélection d'une Proposition d'Action différente pour ce Problème, le transfert du statut suit cette même procédure pour les couples de ce Problème seulement. L’état courant de la sélection pour ce Problème est celui du certificat valide d’époque la plus élevée et le système réalise alors les mêmes opérations idempotentes pour le couple concerné, sans modifier le statut d'une Proposition pour un autre Problème.
9. Les jugements et remplacements reçus après une clôture pour ce couple sont conservés dans le dépôt avec leurs identifiants stables et leurs références de remplacement. Ils ne sont pas pris en compte dans le dossier clos du couple et ne modifient ni son résultat ni sa sélection certifiée. Ils seront pris en compte lors d'une clôture ultérieure du même couple uniquement s'ils sont inclus dans la nouvelle vue figée lorsque les cinq conditions sont à nouveau vérifiées. Ainsi, un remplacement de « Passable » par « Bien » pour P reçu après la clôture ne change pas le dossier clos de P ni aucun calcul pour Q, mais pourra être retenu dans la vue d'une clôture ultérieure de P. Le dossier antérieur demeure rejouable avec les jugements qu'il contenait, sans réécriture.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant S as Application reteKuneAgi
    participant C as Dépôt de communauté
    participant M as Membres susceptibles de voter
    participant K as Copies éligibles
    participant EFG as Émile, Fatou et Gerhard
    S->>C: Lit le couple Problème, Proposition d'Action et sa version figée
    S->>C: Calcule N pour ce Problème et les profils adaptés par R
    alt N = 0 pour ce Problème
        C->>C: Dossier immuable du Problème, sans mention majoritaire ni gagnant
        C-->>M: Aucune sélection pour ce Problème, vote ouvert, nouvelle vue après jugement pour ce Problème
    else N > 0 pour ce Problème
        opt Proposition sans jugement réel pour ce couple
            C-->>M: N rejets synthétiques pour ce Problème, quorum réel non atteint pour ce couple
        end
        S->>C: Classe toutes les propositions de ce Problème avec R
        alt Égalité parfaite pour ce Problème
            C->>C: Dossier immuable du Problème, sans sélection
            C-->>M: Vote de ce Problème ouvert jusqu'à un jugement réel pour ce Problème départageant
        else Proposition seule en tête pour ce Problème
            S->>C: Vérifie quorum réel du couple, mention du profil adapté et autres conditions du couple
            alt Cinq conditions du couple réunies
                S->>C: Fige une vue candidate du couple et calcule son dossier provisoire
                C-->>M: Résultat provisoire du couple, vote toujours ouvert
                S->>K: Diffuse la vue et le dossier du couple
                K->>K: Recalcule le couple et signe au plus une vue par époque
                K-->>S: Attestations pour la même vue du couple
                alt Quorum strict du couple atteint
                    S->>C: Vérifie le certificat du couple 3X > 2C et enregistre sa sélection
                    C->>C: Statuts des autres couples inchangés
                    C-->>M: Dépouillement clos pour ce couple et résultat confirmé
                    C->>EFG: Informe de l'option de rejoindre l'Équipe du couple (scénario 31b)
                    C->>M: Restitue seulement les Jetons alloués à ce Problème
                    C-->>M: Jugements ultérieurs du couple conservés, exclus de ce dossier
                    C->>C: Réexamen du couple lors d'une clôture ultérieure sur nouvelle vue certifiée
                else Quorum du couple absent
                    C-->>M: Aucun effet effectif pour ce couple, vote de ce Problème ouvert, nouvelle époque
                end
            else Condition du couple manquante
                C-->>M: Vote de ce Problème ouvert, nouvelle vue après nouvel acte pour ce couple
            end
        end
    end
```

La version de la Proposition d'Action est figée après sa publication et sa validation. Il n'existe donc pas de changement de version nécessitant une migration des jugements. Le présent scénario porte le dépouillement collectif des jugements pour le Problème examiné et enregistre le statut du couple gagnant, tandis que le scénario 30b porte le vote individuel pour chaque couple.

Le statut de sélection est propre au couple `(Problème, Proposition d'Action)` : une même action peut être sélectionnée pour P, pour Q, pour les deux ou pour aucun, indépendamment. Les jugements recueillis pour P ne servent pas à Q, car une action peut être efficace pour P et complètement inappropriée pour Q. Les jugements, les profils et la référence `N` de R sont calculés séparément pour chaque Problème. Les certificats et les effets d'un couple ne modifient pas le statut d'un autre couple.

Ce diagramme montre que la sélection d'un couple est la conséquence vérifiable de cinq conditions démocratiques puis d’un certificat technique, et non la décision d'une personne. Le calcul suit [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et les profils R de [[rKA Dossiers de calcul et seuils entiers]]. La procédure classe d'abord toutes les Propositions d'Action concurrentes pour le même Problème avec R, puis vérifie le quorum réel du couple et les autres conditions sur celle qui arrive en tête. Le seuil de mention est calculé sur le profil adapté du couple. R est un choix démocratique explicite et assumé : les mentions synthétiques ne deviennent ni des jugements réels ni des voix pour le quorum.

Si `N = 0` pour le Problème examiné, aucun gagnant n'est calculé, personne n'est sélectionné pour ce Problème et son vote reste ouvert. Une proposition sans jugement réel pour ce couple alors que `N > 0` participe au classement de ce Problème avec `N` mentions synthétiques « À rejeter », mais ne peut pas être sélectionnée pour ce couple sans satisfaire son quorum réel. En cas d'égalité parfaite pour ce Problème, le dossier immuable ne sélectionne personne pour ce Problème et son vote reste ouvert jusqu'à un jugement réel pour ce Problème qui départage les Propositions d'Action. Dans l'exemple A/B pour un même Problème, A est clairement préférée et arrive en tête du classement adapté, mais ses 19 jugements réels pour ce couple ne suffisent pas pour un quorum de 20 : aucune proposition n'est sélectionnée pour ce Problème et le scrutin continue.

Avec `N > 0`, sans égalité et avec les cinq conditions réunies, le dossier candidat du couple fige les identifiants du Problème et de la Proposition, les membres susceptibles de voter, les jetons du Problème et les jugements réels du couple par empreinte. Il permet de rejouer les seuils entiers et de distinguer les jugements réels des mentions synthétiques, mais ne suffit pas à produire des effets. Le certificat strict `3X > 2C` du couple est vérifié sous l’hypothèse `3B < C` selon [[rKA Coordination des vues et certificats de quorum]]. Après certification, la restitution des seuls Jetons de Priorité alloués à ce Problème ferme la boucle ouverte au scénario 30a et ses rejeux sont sans effet, sans toucher aux autres Problèmes. Le Problème reste ouvert aux actes ultérieurs, qui alimentent une nouvelle vue et une nouvelle époque sans modifier le dossier clos. La mise en œuvre est hors du périmètre de reteKuneAgi ; la constitution de l'Équipe du couple et sa désélection faute d'Équipe font l'objet du scénario 31b, sans contrôle des intersections entre Équipes de couples différents.

Après une clôture certifiée d'un couple, les jugements et remplacements reçus ultérieurement pour ce couple sont conservés mais ne sont pas comptés dans son dossier clos. Ils seront examinés lors d'une clôture ultérieure du même couple, uniquement dans une nouvelle vue figée lorsque les cinq conditions sont à nouveau vérifiées et avec un nouveau certificat. Cette conservation ne réécrit ni le précédent dépouillement ni la sélection déjà certifiée du couple et ne modifie pas les autres couples.

Cas d'utilisation : « Soutenir et sélectionner ». Retour à l'analyse : [[rKA Analyse]].