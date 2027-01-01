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
titre: 'rKA Scénario 30a : Prioriser un Problème'  
type: document  
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi  
resume: 'Scénario de priorisation d''un Problème publié : Chloé, membre, veut allouer l''un de ses sept Jetons de Priorité au Problème des vélos, mais ils sont tous alloués ; elle doit en reprendre un sur un autre Problème pour l''allouer ici. Allouer ou retirer un jeton, c''est signer ; allouer un jeton et le retirer sont deux opérations signées distinctes, qui peuvent aussi être faites séparément : un membre peut retirer un jeton sans le réallouer immédiatement, ou allouer directement un jeton encore disponible. Les déplacements sont conservés, montrant l''évolution des priorités dans le temps ; les pseudonymes des membres ayant alloué leur Jeton de Priorité au Problème, le numéro d''ordre du jeton alloué, et, pour chaque membre, la liste des Problèmes qu''il a priorisés, sont visibles de tous les autres membres. Après une réduction du nombre de jetons par une nouvelle charte, les allocations existantes restent valides jusqu''à leur retrait délibéré ou leur restitution par le scénario 31a ; seules les nouvelles allocations sont plafonnées au nouveau nombre. Les actes stables et leurs remplacements alimentent les vues hachées du scénario 31a. Les allocations et retraits restent provisoires hors ligne et ne deviennent effectifs qu''après certification de leur historique selon `3X > 2C`, sous l''hypothèse `3B < C` ; les doubles allocations sont marquées en conflit sans gagnant automatique. Les actes acceptés ont des reçus signés référençant leur historique canonique, avec contrôle de complétude et correction des omissions prouvées sans rouvrir un conflit certifié.'  
schema_version: 1  
uid: 01M9ZZ7C4MWQ3H8T5R2XD9KNBE  
date_creation: 2026-12-11  
langue: fr  
date_modification: 2027-01-01  
metadata_verifiees: false

---

# **Prioriser un Problème**

## Résumé

Le Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité » a été publié par son groupe de travail et est soumis à la priorisation de la communauté. Chloé veut l'inclure parmi ses priorités, mais ses sept Jetons de Priorité sont tous alloués : elle doit en reprendre un ailleurs pour l'allouer ici. Allouer ou retirer un jeton, c'est signer. Allouer un jeton et le retirer sont deux opérations distinctes, chacune signée et conservée : Chloé peut aussi retirer un jeton sans le réallouer immédiatement, ou allouer directement un jeton encore disponible. Les déplacements sont conservés, ce qui montre l'évolution des priorités dans le temps. Les pseudonymes des membres ayant alloué leur Jeton de Priorité au Problème, ainsi que le numéro d'ordre du Jeton de Priorité du membre alloué à ce Problème, sont visibles de tous les autres membres ; pour chaque membre, la liste des Problèmes auxquels il a alloué ses Jetons de Priorité, avec le numéro du Jeton alloué à chaque Problème, est visible de tous les autres membres.

Le plafond de la charte en vigueur ne s'applique qu'aux nouvelles allocations. Si la charte passe de sept à cinq, les sept allocations déjà effectuées restent valides et visibles : aucun retrait automatique n'a lieu. Elles le restent jusqu'à un retrait délibéré par leur titulaire dans ce scénario ou une restitution certifiée par le scénario 31a. Tant que le total de ses allocations courantes effectives est supérieur ou égal au nouveau plafond, une allocation supplémentaire est refusée ; après trois retraits ou restitutions, le total passant de sept à quatre, une nouvelle allocation peut le porter à cinq.

Les allocations et les retraits portent des identifiants stables. Ils peuvent être signés et échangés hors ligne, mais demeurent provisoires tant que leur historique n’a pas été certifié selon [[rKA Coordination des vues et certificats de quorum]]. Une transition effective exige un certificat strict `3X > 2C` sur la vue de l’historique du jeton, sous l’hypothèse de sécurité `3B < C`. Les vues utilisées par le scénario 31a contiennent les actes courants et les références de remplacement, sérialisés et hachés selon [[rKA Dossiers de calcul et seuils entiers]]. Ce scénario ne définit aucun seuil démocratique local.

Deux allocations concurrentes incompatibles du même jeton sont marquées **en conflit et indisponibles pour le comptage**. Ni leur date locale, ni leur ordre d’arrivée, ni un certificat ne désignent un gagnant. Les formats canoniques de l’historique et de la résolution signée, ainsi que le calcul de l’empreinte de conflit, sont définis dans [[rKA Dossiers de calcul et seuils entiers]]. Tant qu’aucune résolution n’a été certifiée, des résolutions distinctes signées par le même propriétaire pour le même conflit sont toutes invalides. Une résolution certifiée clôt la transition depuis son parent : une copie, un acte ou une résolution reçue ensuite ne la renverse pas. Le certificat du scénario 31a ne résout pas à lui seul ce conflit.

Chaque allocation ou retrait accepté reçoit un reçu signé `rKA-recu-acte-v1` selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. L'historique canonique `rKA-historique-jeton-v1` tient lieu de journal en ajout seul : le reçu référence son `evenement_id` et son `empreinte_evenement`, sans créer de journal concurrent. Le Vérificateur rapproche reçus, historique et vue certifiée. Une omission prouvée d'un acte valide reçu dans les temps donne lieu à une nouvelle version certifiée de l'historique et à des compteurs corrigés sans double effet. Elle ne rouvre toutefois pas un conflit déjà clos par une résolution certifiée ; un acte réellement tardif demeure sans effet selon les règles spécifiques de ce scénario.

## Acteurs en jeu

- **Chloé** : la membre qui priorise le Problème.
- **Application reteKuneAgi** : affiche les Problèmes publiés et leurs Jetons de Priorité, prépare les fichiers signés, distingue les compteurs provisoires des compteurs certifiés et applique le plafond de la charte référencée sans retirer les allocations maintenues.
- **Copies éligibles** : recalculent l’historique des jetons et attestent une vue au plus une fois par domaine et époque selon [[rKA Coordination des vues et certificats de quorum]].
- **Dépôt de communauté** : porte les Problèmes publiés, les versions de la charte, les actes de jetons, les certificats de leur historique et le registre des copies.
- **Vérificateur** : contrôle, au moyen de scripts hors dépôts, les signatures, le chaînage et les empreintes de l'historique, le plafond applicable à chaque nouvelle allocation, le maintien des allocations antérieures, les retraits, les conflits, les résolutions et les certificats avant tout compteur effectif.

## Prérequis

- Chloé est membre de la Coopérative des Tilleuls (scénarios 2, puis 3a ou 3b).
- Le Problème a été publié par son groupe de travail (scénario 21) et validé par le contrôle de conformité (scénario 47).
- La charte de l'exemple donne à chaque membre sept Jetons de Priorité (valeur par défaut du Glossaire métier) ; le plafond applicable à une nouvelle allocation est celui de la version de charte référencée par la vue examinée, sans remise en cause des allocations antérieures maintenues.
- Le registre courant des copies et son historique certifié sont disponibles pour établir l’état effectif des jetons selon [[rKA Coordination des vues et certificats de quorum]].

## Étapes du scénario

1. Chloé ouvre le Problème publié et veut y allouer un Jeton de Priorité.
2. L'application constate que ses sept Jetons de Priorité sont tous alloués et affiche les sept Problèmes qui les portent.
3. Chloé choisit de reprendre le jeton alloué à un Problème qui l'intéresse moins.
4. L'application crée deux fichiers signés par Chloé, un par opération : le retrait du premier jeton et l'allocation du nouveau au Problème des vélos. Chaque fichier porte un identifiant stable et, s'il remplace un acte, la référence de cet acte. Les deux opérations sont indépendantes : Chloé peut s'arrêter au retrait, le jeton retiré redevient alors disponible pour une allocation ultérieure après certification, et, si l'un de ses jetons était disponible, elle aurait pu faire l'allocation seule. À ce stade, les deux actes sont provisoires, même s’ils peuvent être échangés hors ligne.
5. Elle les propose au dépôt de communauté et aux copies éligibles avec l’empreinte de l’événement précédent, le nouvel état et les références de remplacement selon le format canonique de [[rKA Dossiers de calcul et seuils entiers]], dans une vue qui référence l'empreinte de la charte applicable à la nouvelle allocation.
6. Le Vérificateur contrôle que chaque fichier est bien signé par Chloé, que le jeton concerné lui appartient et se trouve dans l'état que l'opération suppose dans la vue examinée, alloué au Problème d'où on le retire ou disponible avant l'allocation ; il contrôle aussi qu'elle n'a qu'un jeton sur ce Problème. Pour une nouvelle allocation, il applique le plafond de la charte référencée par la vue certifiée et refuse l'acte si le total résultant des allocations courantes effectives retenues dans cette vue dépasse ce plafond. Les allocations antérieures ne sont pas soumises rétroactivement à un plafond plus bas : après un passage de sept à cinq, les sept allocations existantes restent valides, une allocation supplémentaire est refusée tant que le total est supérieur ou égal à cinq, et elle redevient possible lorsque les retraits ou restitutions ont fait descendre ce total à quatre. Une dépendance absente ou un état local non certifié laisse l’acte en attente provisoire. Lorsque l'acte est accepté, son événement est ajouté à `rKA-historique-jeton-v1`, puis l'autorité ou la copie réceptrice délivre un reçu signé `rKA-recu-acte-v1` référençant cet événement, l'`acte_id`, la `revision_acte` et l'empreinte de l'acte.
7. Avant l'attestation, le Vérificateur rapproche les reçus signés, les événements de `rKA-historique-jeton-v1` et la liste des actes courants de la vue, puis journalise toute réclamation d'omission. Les copies éligibles recalculent l’historique et attestent la même vue selon [[rKA Coordination des vues et certificats de quorum]]. Après vérification d’un certificat strict `3X > 2C`, les compteurs de Jetons de Priorité des deux Problèmes sont recalculés comme effectifs par chaque application. Sans certificat, ils restent provisoires. Deux allocations concurrentes incompatibles sont marquées en conflit et le jeton est indisponible pour le comptage jusqu’à une résolution signée par son propriétaire dans une nouvelle vue certifiée. Avant cette certification, des résolutions concurrentes du même propriétaire sont toutes invalides ; après cette certification, la résolution demeure et les actes tardifs sont sans effet, selon [[rKA Dossiers de calcul et seuils entiers]].
8. Le jeton porte le pseudonyme de Chloé et le numéro d'ordre du Jeton de Priorité qu'elle a alloué au Problème : ces informations sont visibles de tous les autres membres, ainsi que, pour chaque membre, la liste des Problèmes auxquels il a alloué ses Jetons de Priorité, avec le numéro du Jeton alloué à chacun. L’affichage distingue explicitement l’état provisoire, l’état certifié et l’état en conflit.
9. Les déplacements sont conservés, ce qui montre l'évolution des priorités dans le temps. Les Jetons de Priorité alloués au Problème seront restitués à leurs propriétaires si une Proposition d'Action qui y répond est sélectionnée par un certificat du scénario 31a, y compris lorsqu'ils ont été maintenus après une réduction de charte. La restitution référence ce certificat et l’allocation précise qu’elle termine, et son rejeu est sans effet. Le jeton redevient alors disponible, mais toute nouvelle allocation reste soumise au plafond de la charte en vigueur.

10. Après certification, une réclamation `rKA-reclamation-omission-v1` est journalisée avec le reçu ou la preuve signée de l'historique. Si un acte valide non conflictuel a été reçu dans les temps mais omis, une nouvelle version de l'historique et un dossier `rKA-correction-scrutin-v1` suppléent les précédents sans les effacer ; une nouvelle vue, une époque supérieure et un nouveau certificat sont requis avant de corriger les compteurs effectifs. Les allocations, retraits et restitutions utilisent des `effet_id` stables et sont idempotents ou compensés une seule fois. Cette procédure ne rouvre pas un conflit déjà clos par une résolution certifiée et ne transforme pas un acte réellement tardif en acte reçu dans les temps. Sans preuve, les compteurs certifiés demeurent inchangés automatiquement.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Ch as Chloé
    participant A as Application reteKuneAgi
    participant C as Dépôt de communauté
    participant V as Vérificateur
    participant K as Copies éligibles
    Ch->>A: Veut allouer un Jeton de Priorité au Problème
    A->>Ch: Sept jetons alloués, lequel reprendre ?
    Ch->>A: Choisit le jeton à reprendre
    A->>A: Signe le retrait et l'allocation provisoires
    A->>C: Propose les deux fichiers et leurs références
    C->>V: Demande le contrôle local
    V-->>C: Signatures et plafond contrôlés, actes provisoires
    C-->>Ch: Reçu signé référençant l'événement de l'historique
    V->>V: Rapproche reçus, historique et actes courants de la vue
    C->>K: Soumet la vue de l'historique des jetons
    K-->>C: Attestations pour la même vue
    alt Quorum strict atteint
        C->>C: Vérifie le certificat 3X > 2C et actualise les compteurs effectifs
        C-->>Ch: Priorité certifiée, jeton visible de tous
    else Quorum absent ou conflit
        C-->>Ch: Actes provisoires ou jeton en conflit, aucun compteur effectif
    end
    opt Omission prouvée après certification
        Ch->>V: Réclamation avec reçu ou preuve signée de l'historique
        V->>V: Recalcule l'historique corrigé sans rouvrir un conflit certifié
        C->>K: Soumet la vue corrigée à une époque supérieure
        K-->>C: Nouveau certificat avant correction des compteurs
        C->>C: Effets idempotents ou compensés, ancien historique conservé
    end
    opt Nouvelle charte avec plafond réduit
        V-->>Ch: Allocations existantes maintenues sans retrait automatique
        V-->>Ch: Nouvelle allocation contrôlée avec le nouveau plafond
    end
```

Ce diagramme illustre la rupture avec KuneReti : là-bas, le jeton était un soutien (ou une opposition), dont la courbe saisonnière serait lue plus tard par le comité de pilotage, qui rendait seul un avis en feu tricolore (scénario 31 de KuneReti) ; ici, le Jeton de Priorité ne soutient pas, il priorise un Problème publié parmi tous, et personne n'arbitre à la place des membres : le seuil de la charte et le Jugement Majoritaire (scénarios 30b et 31a) font la sélection. L'astuce sociale conservée de Nova-Ideo reste la rareté : sept jetons seulement, qui obligent à arbitrer, chaque déplacement étant signé et conservé, ce qui montre l'évolution des priorités dans le temps. Le retrait et l'allocation restent toutefois deux opérations indépendantes : un membre peut reprendre un jeton sans avoir déjà choisi le Problème qui le recevra, ou allouer un jeton encore disponible sans rien retirer ; l'histoire de Chloé, où les sept jetons sont déjà alloués, enchaîne les deux en un transfert. Le maintien transitoire évite qu'une réduction de charte réécrive ces priorités : le nouveau plafond gouverne seulement les allocations postérieures, tandis que les allocations antérieures restent comptées jusqu'à leur retrait délibéré ou leur restitution par le scénario 31a. La transparence est totale : le pseudonyme de chaque membre ayant alloué un jeton, le numéro d'ordre du jeton alloué, et la liste des Problèmes priorisés par chaque membre sont visibles de tous, là où un serveur aurait pu ne montrer que des compteurs ; chaque application recalcule les compteurs à partir des fichiers signés, sans y croire sur parole. Cette transparence locale ne suffit pas à établir l’unicité pendant une partition : les compteurs sont provisoires jusqu’au certificat de l’historique, et une double allocation est signalée comme conflit plutôt que tranchée par l’ordre d’arrivée.

Cas d'utilisation : « Soutenir et sélectionner ». Retour à l'analyse : [[rKA Analyse]].