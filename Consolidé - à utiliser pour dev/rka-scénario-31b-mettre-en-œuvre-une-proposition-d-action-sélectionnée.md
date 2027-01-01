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
resume: 'Scénario de mise en œuvre d''une Proposition d''Action sélectionnée pour un couple (Problème, Proposition d''Action) : Émile, Fatou et Gerhard, qui faisaient partie du groupe de travail qui a publié la Proposition d''Action, acceptent de participer à l''Équipe définie pour ce couple, dont les membres sont inscrits dans une liste ; si la même Proposition est sélectionnée indépendamment pour plusieurs Problèmes, chaque couple a ses propres acceptations, Équipe, échéance et désélection ; les Équipes peuvent avoir une intersection vide, partielle, une inclusion dans un sens ou l''autre, ou être identiques, sans contrôle par reteKuneAgi ; la réalisation elle-même est hors du périmètre de reteKuneAgi ; la désélection du couple exige une date strictement supérieure à `date_selection + duree` et l''absence de toute acceptation valide pour ce couple signée avant cette échéance, même si la constitution de son Équipe n''est pas encore certifiée ; une acceptation parvenue après le terme ne renverse pas une désélection certifiée, qui est définitive ; le remplacement de la sélection pour le même Problème clôture seulement l''Équipe du couple précédent ; le journal canonique `rKA-journal-effets-31b-v1`, dont `decision.id` et les `effet_id` identifient le couple, conserve l''état de chaque effet pour permettre une reprise sans doublon après interruption ; la désélection ne déclenche aucun mouvement des Jetons de Priorité, restitués à leurs propriétaires lors de la sélection (scénario 31a). La sélection et la désélection référencent le dossier 31a du couple sans recalculer ses seuils démocratiques ; la constitution de l''Équipe du couple et sa désélection ne deviennent effectives qu''après certificats stricts `3X > 2C`, sous l''hypothèse `3B < C` ; les acceptations ont des reçus signés avec dates de signature et de réception, et les omissions prouvées sont corrigées dans le journal d''effets existant par nouvelle époque et certificat, sans double effet.'
schema_version: 1
uid: 01M9ZZ9G5PYW7H4T8Y5E4RSCND
date_creation: 2026-12-23
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Mettre en œuvre une Proposition d'Action sélectionnée**

## Résumé

Émile, Fatou et Gerhard, qui faisaient partie du groupe de travail lorsque la Proposition d'Action « Louer un garage à vélos mobile à la municipalité » a été publiée, acceptent de participer à l'Équipe de mise en œuvre définie pour le couple formé par le Problème et cette Proposition, par des actes signés qui portent leur date de signature. Leur inscription dans la liste effective de cette Équipe exige un certificat de quorum sur la vue qui réunit la sélection certifiée de ce couple et ces acceptations. Une acceptation valide pour ce couple, signée avant l'échéance, empêche cependant sa désélection dès sa réception, même si cette inscription n'est pas encore certifiée. Après certification, l'Équipe travaille dans un cadre autre que reteKuneAgi, par exemple un espace de travail partagé comme NextCloud : la réalisation de l'action est hors du périmètre de reteKuneAgi.

Si la même Proposition d'Action est sélectionnée indépendamment pour les Problèmes P et Q, les statuts, acceptations, Équipes, échéances et désélections sont définis indépendamment pour chaque couple `(Problème, Proposition d'Action)`. Les Équipes peuvent avoir une intersection vide ou partielle, une inclusion dans un sens ou l'autre, ou être identiques. reteKuneAgi ne contrôle ni ces intersections ni la réalisation, qui sont hors de son périmètre.

La désélection du couple exige `date_constat > date_selection + duree` et l'absence de toute acceptation valide pour ce couple signée avant `date_selection + duree`. À défaut d'une telle acceptation, une vue de désélection du couple est certifiée selon le quorum strict `3X > 2C`, sous l’hypothèse `3B < C`. Le couple `(Problème, Proposition d'Action)` est alors enregistré comme désélectionné par manque d'Équipe de mise en œuvre, et tous les membres de la communauté en sont informés. Le statut de la même Proposition pour un autre Problème est inchangé. Une acceptation réellement reçue après le terme pour ce couple ne renverse pas cette désélection certifiée, qui est définitive. Une acceptation valide prouvée reçue avant l'échéance mais omise à tort suit en revanche la correction de l'étape 7, avec nouveau dossier, nouvelle époque et nouveau certificat avant réexamen des effets.

Chaque effet à produire pour un couple est suivi dans le journal canonique `rKA-journal-effets-31b-v1`, qui permet de reprendre après interruption sans rejouer un effet déjà appliqué. `decision.id` identifie la décision et le couple `(Problème, Proposition d'Action)` concerné : deux couples ne partagent ni série de journal ni `effet_id`. Si le scénario 31a certifie la sélection d'une autre Proposition d'Action pour le même Problème, seule l'Équipe du couple précédent est close par un effet idempotent journalisé, sans incidence sur la même Proposition pour un autre Problème. La désélection du couple ne déclenche aucun mouvement des Jetons de Priorité de ce Problème : restitués à leurs propriétaires lors de la sélection (scénario 31a), ils restent à leur disposition.

Chaque acceptation reçue est journalisée et donne lieu à un reçu signé `rKA-recu-acte-v1` portant le couple, l'`acte_id`, la `revision_acte`, les dates de signature et de réception et la référence de l'événement, selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. Le journal canonique `rKA-journal-effets-31b-v1` demeure l'unique journal des actes et des effets de ce couple : les reçus et corrections y référencent leurs versions et empreintes, sans série concurrente. Une acceptation valide prouvée reçue avant l'échéance mais omise à tort peut corriger une constitution ou une désélection par une nouvelle vue et un nouveau certificat ; une acceptation réellement reçue après le terme ne renverse pas une désélection certifiée. Les inscriptions, clôtures et notifications sont idempotentes ou compensées une seule fois.

## Acteurs en jeu

- **Émile, Fatou et Gerhard** : membres qui étaient participants du groupe de travail autour de la Proposition d'Action « Louer un garage à vélos mobile à la municipalité » lorsque celle-ci a été publiée et qui acceptent de rejoindre l'Équipe définie pour le couple examiné.
- **Driss** : membre de la communauté qui peut demander la désélection de ce couple.
- **Application reteKuneAgi** : enregistre les acceptations signées pour chaque couple et leurs dates, constitue les vues candidates du couple, vérifie les certificats, tient le journal canonique des effets et reprend après interruption sans doublon, inscrit les membres de l'Équipe du couple, vérifie les conditions de désélection du couple, clôt l'Équipe du couple remplacé, enregistre et informe en distinguant le provisoire du confirmé, sans contrôler les intersections entre Équipes de couples différents.
- **Copies éligibles** : recalculent les vues de constitution et de désélection du couple et signent au plus une attestation par domaine et époque selon [[rKA Coordination des vues et certificats de quorum]].
- **Dépôt de communauté** : porte la sélection du couple et son certificat, les acceptations rattachées à ce couple et leurs dates, la liste des membres de son Équipe de mise en œuvre, les journaux des effets identifiés par couple, la clôture des Équipes remplacées, le registre des copies et les certificats de constitution, de désélection ou de remplacement.

## Prérequis

- Le couple `(Problème, Proposition d'Action)` a été sélectionné effectivement (scénario 31a) avec les empreintes de son dossier de calcul et de son certificat ; les membres qui étaient participants du groupe de travail à la publication ont reçu l'information confirmée de l'option de participer à l'Équipe définie pour ce couple. Ce scénario référence ce dossier et ce certificat sans recalculer les quorums démocratiques ni modifier le statut d'un autre couple.
- La date `date_selection` est celle portée par la sélection certifiée de ce couple, et non la première observation locale d’un dossier provisoire. Avec la durée `duree` fixée par la charte, elle définit l'échéance `echeance = date_selection + duree` de ce couple. La condition de délai de sa désélection est `date_constat > echeance`, jamais `date_constat = echeance`.
- Le registre courant des copies et les époques de coordination sont disponibles pour certifier la constitution de l’Équipe de ce couple ou sa désélection selon [[rKA Coordination des vues et certificats de quorum]]. Un certificat d'un autre couple n'est pas recevable.
- La charte fixe la durée laissée aux anciens participants du groupe de travail pour rejoindre l'Équipe de mise en œuvre de ce couple (7 jours par défaut, Glossaire métier).

## Étapes du scénario

1. Émile, Fatou et Gerhard, qui faisaient partie du groupe de travail lorsque la Proposition d'Action a été publiée, acceptent de participer à l'Équipe de mise en œuvre définie pour le couple examiné par des actes signés et stables. Chaque acte porte les identifiants du Problème et de la Proposition d'Action et une date de signature couverte par la signature ; l'application enregistre séparément sa date de réception. Après acceptation, l'autorité ou la copie réceptrice journalise l'acte et délivre un reçu signé `rKA-recu-acte-v1` couvrant le couple, l'`acte_id`, la `revision_acte`, l'empreinte de l'acceptation, les dates de signature et de réception et la référence de l'événement de journal. Une acceptation pour P ne vaut pas pour Q. Ces acceptations sont d’abord provisoires pour l'inscription dans la liste effective de l'Équipe du couple et ne suffisent pas à y inscrire leurs pseudonymes. En revanche, une acceptation valide pour ce couple signée avant `echeance` empêche sa désélection dès sa réception, même si la constitution de son Équipe n'est pas encore certifiée, sans effet sur un autre couple.
2. L'application constitue une vue qui référence la sélection certifiée du couple, le registre source, l’époque et les acceptations reçues pour ce couple. Avant attestation, le Vérificateur rapproche les reçus signés, les dates de réception, le journal et la liste des acceptations retenues ; toute omission alléguée est journalisée selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. Les copies éligibles la recalculent et l’attestent selon [[rKA Coordination des vues et certificats de quorum]]. Si `3X > 2C` est satisfait avec `C` copies actives du registre source, le certificat de constitution du couple est vérifié puis leurs pseudonymes sont inscrits dans la liste effective de son Équipe de mise en œuvre. Sans ce certificat, la liste de ce couple demeure provisoire et aucun effet externe n’est déclenché. Le rejeu du certificat ne duplique aucune inscription et un certificat d'un autre couple n'est pas recevable.
3. Pour chaque décision certifiée d'un couple, chaque copie tient dans le dépôt de communauté une série de journaux persistants propre au couple `(copie_id, decision.id)`, où `decision.id` identifie aussi le couple `(Problème, Proposition d'Action)` concerné, au format `rKA-journal-effets-31b-v1`. Deux couples différents ne partagent ni série de journal ni `effet_id`, et chaque `effet_id` contient les identifiants du Problème et de la Proposition d'Action. Le journal est sérialisé en JSON canonique RFC 8785 selon [[rKA Dossiers de calcul et seuils entiers]] : clés triées lexicographiquement, liste `effets` triée par `effet_id`, UTF-8 avec fins de ligne `LF` et empreintes SHA-256. Sa forme est :
   ```json
   {
     "copie_id": "copie-a",
     "decision": {
       "empreinte_certificat": "empreinte du certificat",
       "empreinte_dossier": "empreinte du dossier certifié",
       "empreinte_vue": "empreinte de la vue certifiée",
       "epoque": 12,
       "id": "decision:probleme:velos:action:garage",
       "type": "constitution_equipe"
     },
     "effets": [
       {
         "cible": "membre:emile",
         "effet_id": "inscription_equipe:probleme:velos:action:garage:membre:emile",
         "empreinte_preuve": null,
         "statut": "en_attente",
         "tentatives": 0,
         "type": "inscription_membre"
       }
     ],
     "empreinte_journal": "empreinte du journal sans ce champ ni la signature",
     "empreinte_version_precedente": null,
     "evenements": [
       {
         "acte_id": "acceptation:probleme:velos:action:garage:membre:emile",
         "auteur": "autorite-ou-copie",
         "calcul_id": "decision:probleme:velos:action:garage",
         "empreinte_evenement": "empreinte de l'événement canonique",
         "empreinte_precedente": null,
         "evenement_id": "evenement:acceptation:probleme:velos:action:garage:membre:emile",
         "position": 1,
         "signature": "signature de l'événement",
         "type": "acceptation"
       }
     ],
     "format": "rKA-journal-effets-31b-v1",
     "signature": "signature de la copie sur le journal avec son empreinte",
     "version_journal": 1
   }
   ```
   Dans l'exemple, `decision.id` et `effet_id` identifient le couple formé par `probleme:velos` et `action:garage`. Les valeurs descriptives des empreintes et de la signature sont remplacées en production par leurs valeurs canoniques ; toute empreinte SHA-256 est une chaîne de 64 caractères hexadécimaux minuscules. `empreinte_journal` est le SHA-256 de l'objet canonique sans les champs `empreinte_journal` et `signature`. La `signature` porte sur l'objet canonique contenant `empreinte_journal` mais sans le champ `signature`, et se vérifie avec la clef de la copie dans le registre source référencé par le certificat. `version_journal` commence à 1 et augmente de 1 à chaque transition. `empreinte_version_precedente` vaut null pour la version 1, puis contient la valeur `empreinte_journal` de la version précédente. Les versions antérieures sont conservées sans réécriture. La liste `evenements`, triée par `position`, porte les dépôts, acceptations, reçus, remplacements, clôtures, réclamations, corrections et compensations avec les champs communs du §9 de [[rKA Dossiers de calcul et seuils entiers]]. Chaque nouvelle version ajoute les événements sans réécrire les précédents ; les chaînes des événements et des versions sont vérifiables, et ce format spécialise le journal commun pour les effets sans créer de série concurrente.
   Chaque effet possède un `effet_id` stable, utilisé comme clef d'idempotence par le réceptionnaire, un `type`, une `cible`, un `statut`, un entier `tentatives` et une `empreinte_preuve`. Les seuls statuts sont `en_attente`, `en_cours`, `applique` et `echec`. Le statut initial est `en_attente` avec `tentatives = 0` et `empreinte_preuve = null`. Chaque passage à `en_cours` incrémente `tentatives`. Seules les transitions `en_attente -> en_cours`, `en_cours -> applique`, `en_cours -> echec`, `echec -> en_cours` et, lors de la réconciliation après interruption, `en_cours -> en_attente` sont admises. `empreinte_preuve` reste null tant que l'effet n'est pas `applique`, puis contient l'empreinte de la preuve enregistrée.
   À la reprise, la copie vérifie le certificat, les empreintes et la signature, puis rapproche chaque `effet_id` des effets déjà présents dans le dépôt. Elle ne rejoue jamais un effet `applique`. Elle reprend les effets `en_attente` ou `echec` avec le même `effet_id`. Pour un effet `en_cours`, elle recherche d'abord sa preuve : si elle la trouve, elle le marque `applique` ; sinon elle le remet `en_attente` et le rejoue avec le même `effet_id`, que le réceptionnaire déduplique. Chaque transition produit une nouvelle version signée du journal.
4. Après certification de la constitution du couple, l'Équipe de mise en œuvre de ce couple travaille dans un cadre autre que reteKuneAgi, par exemple un espace de travail partagé comme NextCloud. La mise en œuvre est hors du périmètre de reteKuneAgi, qui n'en contrôle pas la réalisation. Si la même Proposition d'Action est sélectionnée pour P et Q, chaque couple a sa propre Équipe : leur intersection peut être vide ou partielle, avec une inclusion dans un sens ou l'autre, ou les Équipes peuvent être identiques, sans contrôle par reteKuneAgi. L'Équipe de chaque couple utilise également un autre canal pour diffuser l'information sur la réalisation ultérieure de la Proposition d'Action pour ce couple.
5. Le délai de désélection du couple court à partir de sa `date_selection`, avec `echeance = date_selection + duree`. \[Le système compare la date actuelle fournie par l'horloge commune avec `echeance` et constate si `date_constat > echeance` / *Si la date est strictement supérieure à `echeance = date_selection + duree` (7 jours par défaut, Glossaire métier), Driss demande à désélectionner le couple `(Problème, Proposition d'Action)`. Le système vérifie que les conditions de désélection de ce couple sont bien satisfaites. Si c'est le cas,*\] La condition de délai est satisfaite dès que `date_constat > echeance`, mais la désélection du couple n'est recevable que si aucune acceptation valide pour ce couple signée avant `echeance` n'a été reçue. À `date_constat = echeance`, elle n'est pas possible. Une acceptation pour ce couple signée avant l'échéance empêche sa désélection même sans certificat de constitution, sans inscrire son auteur dans la liste effective et sans effet sur un autre couple. Si ces conditions sont réunies, l’application constitue une vue candidate du couple qui référence le dossier et le certificat de sélection de ce couple, les acceptations reçues pour ce couple avec leurs dates de signature et de réception, et la référence temporelle. Après attestation par les copies et vérification d’un nouveau certificat `3X > 2C` pour ce couple, le système : (1) enregistre le couple comme désélectionné par manque d'Équipe de mise en œuvre, en référençant le dossier et le certificat de sélection du scénario 31a pour ce couple sans recalculer ses seuils démocratiques ni modifier le statut de la même Proposition pour un autre Problème ; (2) journalise chacun des effets du couple selon le format de l'étape 3 ; (3) informe tous les membres de la communauté de ce résultat confirmé pour ce couple. Sans certificat, la désélection du couple reste provisoire et sans effet. Une acceptation réellement reçue après le terme pour ce couple est conservée comme acte tardif mais ne renverse pas sa désélection certifiée, qui est définitive. En revanche, une acceptation valide prouvée reçue avant l'échéance mais omise à tort de la vue ouvre une correction déterministe : un nouveau dossier supplée l'ancien et une nouvelle vue, une époque supérieure et un nouveau certificat sont requis avant de réexaminer la désélection et ses effets. Sans reçu ni preuve signée du journal, la réclamation est conservée sans changement automatique. La désélection du couple ne déclenche aucun mouvement des Jetons de Priorité de ce Problème : restitués à leurs propriétaires lors de la sélection (scénario 31a), ils restent à leur disposition.
6. Lorsque le scénario 31a certifie la sélection d'une Proposition d'Action différente de celle précédemment sélectionnée pour le même Problème, seul le statut du couple `(Problème, ancienne Proposition d'Action)` est remplacé. Le certificat de remplacement référence l'identifiant de l'ancienne Équipe propre à ce couple. L'application ajoute alors au journal de ce couple un effet de type `cloture_equipe` ayant pour cible cette ancienne Équipe. Après vérification du certificat de remplacement du couple, elle enregistre sa clôture, empêche toute nouvelle inscription dans cette Équipe et informe ses membres. Cette clôture n'a aucun effet sur l'Équipe de la même ancienne Proposition d'Action pour un autre Problème. Cet effet suit le même format et les mêmes règles de reprise ; son rejeu ne produit aucun doublon. Les enregistrements antérieurs demeurent dans l'historique.

7. Après une constitution ou une désélection certifiée, une réclamation `rKA-reclamation-omission-v1` est jointe au reçu ou à la preuve signée du journal. Si une acceptation valide a été reçue avant l'échéance mais omise à tort, le Vérificateur recalcule la vue et produit un dossier `rKA-correction-scrutin-v1` qui supplée l'ancien ; une nouvelle époque et un nouveau certificat sont requis avant tout effet corrigé. Une nouvelle version signée de `rKA-journal-effets-31b-v1` conserve l'historique et réutilise les `effet_id` stables ou journalise les compensations, sans double inscription, clôture ou notification. La réalisation externe déjà engagée n'est pas réécrite silencieusement : tout conflit de compensation est signalé. Une acceptation réellement tardive et une allégation sans preuve ne modifient pas automatiquement la décision certifiée.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant EFG as Émile, Fatou et Gerhard
    participant S as Application reteKuneAgi
    participant C as Dépôt de communauté
    participant Dr as Driss
    participant M as Membres de la communauté
    participant K as Copies éligibles
    EFG->>S: Signent leurs acceptations datées pour ce couple
    S->>C: Enregistre les acceptations du couple et leurs dates
    C-->>EFG: Reçus signés avec dates de signature et de réception
    S->>S: Rapproche reçus, journal et acceptations retenues
    S->>K: Soumet la vue de constitution de l'Équipe du couple
    K-->>S: Attestations pour la même vue du couple
    alt Quorum de constitution du couple atteint
        S->>C: Vérifie le certificat du couple et inscrit sa liste effective
        S->>C: Journalise les effets du couple et leurs preuves
    else Quorum de constitution absent
        C-->>EFG: Liste provisoire du couple, aucune inscription effective
    end
    alt Date strictement supérieure à l'échéance du couple
        alt Acceptation valide pour ce couple signée avant l'échéance reçue
            C-->>Dr: Désélection du couple empêchée, inscription effective toujours soumise au certificat
        else Aucune acceptation valide pour ce couple signée avant l'échéance
            Dr->>S: Demande la désélection du couple
            S->>K: Soumet la vue de désélection du couple référençant sa sélection certifiée
            K-->>S: Attestations pour la même vue du couple
            alt Quorum de désélection du couple atteint
                S->>C: Vérifie le certificat du couple et enregistre sa désélection définitive
                S->>C: Journalise les effets du couple et leurs preuves
                C-->>M: Couple désélectionné, autres couples et Jetons de Priorité inchangés
                C-->>EFG: Acceptation tardive sans effet sur ce couple
            else Quorum de désélection absent
                C-->>M: Désélection du couple provisoire, aucun effet effectif
            end
        end
    end
    opt Omission prouvée d'une acceptation reçue avant l'échéance
        EFG->>S: Réclamation avec reçu ou preuve signée du journal
        S->>S: Recalcule la vue et produit le dossier de correction
        S->>K: Soumet une nouvelle vue à époque supérieure
        K-->>S: Nouveau certificat avant effets corrigés
        S->>C: Nouvelle version du journal des effets, compensations sans doublon
    end
    opt Remplacement certifié pour le même Problème
        S->>C: Enregistre la clôture de l'Équipe du couple précédent
        S->>C: Journalise cloture_equipe avec un identifiant stable du couple
        C-->>EFG: Ancienne Équipe du couple close, aucune nouvelle inscription
    end
    opt Même Proposition sélectionnée pour un autre Problème
        C->>C: Équipe définie indépendamment pour chaque couple
        C->>C: Intersection des Équipes non contrôlée par rKA
    end
    opt Interruption puis reprise
        S->>C: Vérifie le journal du couple et rapproche les preuves par effet_id
        S->>C: Réconcilie les effets en_cours du couple avant tout rejeu
        S->>C: Reprend seulement les effets en_attente ou echec du couple
    end
```

L'Équipe de mise en œuvre est définie pour chaque couple `(Problème, Proposition d'Action)` et marque la frontière du logiciel : reteKuneAgi enregistre les actes et les états de ce couple, mais sa réalisation se fait ailleurs, dans un cadre et sur un canal choisis par son Équipe. Si la même Proposition est sélectionnée pour P et Q, les Équipes sont définies indépendamment pour chaque couple ; leur intersection peut être vide ou partielle, avec une inclusion dans un sens ou l'autre, ou elles peuvent être identiques, sans contrôle par reteKuneAgi. Les acceptations signées pour un couple restent provisoires pour son inscription jusqu’au certificat de constitution, mais une acceptation valide pour ce couple signée avant `echeance` empêche déjà sa désélection dès sa réception. Le délai du couple court depuis sa `date_selection`, non depuis une observation locale. Sa désélection est recevable seulement lorsque `date_constat > date_selection + duree` et qu'aucune acceptation valide pour ce couple signée avant cette échéance n'a été reçue. À date exactement égale à l'échéance, elle n'est pas possible. Après certification selon le quorum strict `3X > 2C`, sous l’hypothèse `3B < C`, la désélection du couple est définitive : une acceptation réellement reçue après le terme est conservée comme acte tardif et ne la renverse pas, sans effet sur les autres couples ; une acceptation valide prouvée reçue avant l'échéance mais omise suit la correction de l'étape 7.

Le journal `rKA-journal-effets-31b-v1` conserve, pour chaque copie et chaque décision d'un couple, les identifiants stables des effets, leurs statuts, leurs tentatives et leurs preuves selon le format de l'étape 3. `decision.id` et chaque `effet_id` identifient le couple, qui ne partage aucun effet avec un autre couple. Après interruption, la reprise vérifie le certificat et le journal du couple, ne rejoue jamais un effet `applique`, réconcilie les effets `en_cours` du couple avec les preuves déjà présentes et ne reprend que ses effets restants avec le même identifiant d'idempotence. Lorsqu'une autre Proposition d'Action remplace la sélection pour le même Problème selon le scénario 31a, une époque supérieure et un nouveau certificat du couple sont exigés, et seule l'Équipe du couple précédent est close par un effet journalisé et idempotent, sans incidence sur un autre Problème. La désélection du couple ne déclenche aucun mouvement des Jetons de Priorité de ce Problème : restitués à leurs propriétaires lors de la sélection (scénario 31a), ils restent à leur disposition, et le couple désélectionné ne peut plus satisfaire la cinquième condition du scénario 31a pour ce couple, sans empêcher la même Proposition de la satisfaire pour un autre Problème.

Cas d'utilisation : « Soutenir et sélectionner ». Retour à l'analyse : [[rKA Analyse]].