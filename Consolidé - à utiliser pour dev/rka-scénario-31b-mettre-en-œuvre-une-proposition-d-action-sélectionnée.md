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
resume: 'Scénario de mise en œuvre d''une Proposition d''Action sélectionnée : Émile, Fatou et Gerhard, qui faisaient partie du groupe de travail qui a publié la Proposition d''Action, acceptent de participer à son Équipe de mise en œuvre, dont les membres sont inscrits dans une liste ; l''Équipe travaille dans un cadre autre que reteKuneAgi, par exemple un espace de travail partagé comme NextCloud, et utilise un autre canal pour diffuser l''information ; la désélection exige une date strictement supérieure à `date_selection + duree` et l''absence de toute acceptation valide signée avant cette échéance, même si la constitution de l''Équipe n''est pas encore certifiée ; une acceptation parvenue après le terme ne renverse pas une désélection certifiée, qui est définitive ; le remplacement de la sélection clôture l''Équipe de la Proposition d''Action précédente ; le journal canonique `rKA-journal-effets-31b-v1` conserve l''état de chaque effet pour permettre une reprise sans doublon après interruption ; la désélection ne déclenche aucun mouvement des Jetons de Priorité, restitués à leurs propriétaires lors de la sélection (scénario 31a). La sélection et la désélection référencent le dossier 31a sans recalculer ses seuils démocratiques ; la constitution de l''Équipe et la désélection ne deviennent effectives qu''après certificats stricts `3X > 2C`, sous l''hypothèse `3B < C`.'
schema_version: 1
uid: 01M9ZZ9G5PYW7H4T8Y5E4RSCND
date_creation: 2026-12-23
langue: fr
date_modification: 2026-12-31
metadata_verifiees: false
---

# **Mettre en œuvre une Proposition d'Action sélectionnée**

## Résumé

Émile, Fatou et Gerhard, qui faisaient partie du groupe de travail lorsque la Proposition d'Action « Louer un garage à vélos mobile à la municipalité » a été publiée, acceptent de participer à son Équipe de mise en œuvre par des actes signés qui portent leur date de signature. Leur inscription dans la liste effective de l'Équipe exige un certificat de quorum sur la vue qui réunit la sélection certifiée et ces acceptations. Une acceptation valide signée avant l'échéance empêche cependant la désélection dès sa réception, même si cette inscription n'est pas encore certifiée. Après certification, l'Équipe travaille dans un cadre autre que reteKuneAgi, par exemple un espace de travail partagé comme NextCloud : l'unique objet de reteKuneAgi est d'élaborer et de sélectionner les actions engageant les ressources d'un collectif, pas de les réaliser une fois sélectionnées.

La désélection exige `date_constat > date_selection + duree` et l'absence de toute acceptation valide signée avant `date_selection + duree`. À défaut d'une telle acceptation, une vue de désélection est certifiée selon le quorum strict `3X > 2C`, sous l’hypothèse `3B < C`. La Proposition d'Action est alors enregistrée comme désélectionnée par manque d'Équipe de mise en œuvre, et tous les membres de la communauté en sont informés. Une acceptation parvenue après le terme ne renverse pas cette désélection certifiée, qui est définitive.

Chaque effet à produire est suivi dans le journal canonique `rKA-journal-effets-31b-v1`, qui permet de reprendre après interruption sans rejouer un effet déjà appliqué. Si le scénario 31a certifie la sélection d'une autre Proposition d'Action en remplacement de la précédente, l'Équipe de cette dernière est close par un effet idempotent journalisé. La désélection ne déclenche aucun mouvement des Jetons de Priorité : restitués à leurs propriétaires lors de la sélection (scénario 31a), ils restent à leur disposition.

## Acteurs en jeu

- **Émile, Fatou et Gerhard** : membres qui étaient participants du groupe de travail autour de la Proposition d'Action « Louer un garage à vélos mobile à la municipalité » lorsque celle-ci a été publiée.
- **Driss** : membre de la communauté.
- **Application reteKuneAgi** : enregistre les acceptations signées et leurs dates, constitue les vues candidates, vérifie les certificats, tient le journal canonique des effets et reprend après interruption sans doublon, inscrit les membres de l'Équipe de mise en œuvre, vérifie les conditions de désélection, clôt l'Équipe remplacée, enregistre et informe en distinguant le provisoire du confirmé.
- **Copies éligibles** : recalculent les vues de constitution et de désélection et signent au plus une attestation par domaine et époque selon [[rKA Coordination des vues et certificats de quorum]].
- **Dépôt de communauté** : porte la Proposition d'Action sélectionnée et son certificat, les acceptations et leurs dates, la liste des membres de l'Équipe de mise en œuvre, les journaux des effets, la clôture des Équipes remplacées, le registre des copies et les certificats de constitution, de désélection ou de remplacement.

## Prérequis

- La Proposition d'Action a été sélectionnée effectivement (scénario 31a) avec les empreintes de son dossier de calcul et de son certificat ; les membres qui étaient participants du groupe de travail à la publication ont reçu l'information confirmée de l'option de participer à son Équipe de mise en œuvre. Ce scénario référence ce dossier et ce certificat sans recalculer les quorums démocratiques.
- La date `date_selection` est celle portée par la sélection certifiée, et non la première observation locale d’un dossier provisoire. Avec la durée `duree` fixée par la charte, elle définit l'échéance `echeance = date_selection + duree`. La condition de délai de la désélection est `date_constat > echeance`, jamais `date_constat = echeance`.
- Le registre courant des copies et les époques de coordination sont disponibles pour certifier la constitution de l’Équipe ou la désélection selon [[rKA Coordination des vues et certificats de quorum]].
- La charte fixe la durée laissée aux anciens participants du groupe de travail pour rejoindre l'Équipe de mise en œuvre (7 jours par défaut, Glossaire métier).

## Étapes du scénario

1. Émile, Fatou et Gerhard, qui faisaient partie du groupe de travail lorsque la Proposition d'Action a été publiée, acceptent de participer à cette Équipe de mise en œuvre par des actes signés et stables. Chaque acte porte l'identifiant de la Proposition d'Action et une date de signature couverte par la signature ; l'application enregistre séparément sa date de réception. Ces acceptations sont d’abord provisoires pour l'inscription dans la liste effective et ne suffisent pas à y inscrire leurs pseudonymes. En revanche, une acceptation valide signée avant `echeance` empêche la désélection dès sa réception, même si la constitution de l'Équipe n'est pas encore certifiée.
2. L'application constitue une vue qui référence la sélection certifiée, le registre source, l’époque et les acceptations reçues. Les copies éligibles la recalculent et l’attestent selon [[rKA Coordination des vues et certificats de quorum]]. Si `3X > 2C` est satisfait avec `C` copies actives du registre source, le certificat de constitution est vérifié puis leurs pseudonymes sont inscrits dans la liste effective de l'Équipe de mise en œuvre. Sans ce certificat, la liste demeure provisoire et aucun effet externe n’est déclenché. Le rejeu du certificat ne duplique aucune inscription.
3. Pour chaque décision certifiée, chaque copie tient dans le dépôt de communauté une série de journaux persistants propre au couple `(copie_id, decision.id)`, au format `rKA-journal-effets-31b-v1`. Le journal est sérialisé en JSON canonique RFC 8785 selon [[rKA Dossiers de calcul et seuils entiers]] : clés triées lexicographiquement, liste `effets` triée par `effet_id`, UTF-8 avec fins de ligne `LF` et empreintes SHA-256. Sa forme est :
   ```json
   {
     "copie_id": "copie-a",
     "decision": {
       "empreinte_certificat": "empreinte du certificat",
       "empreinte_dossier": "empreinte du dossier certifié",
       "empreinte_vue": "empreinte de la vue certifiée",
       "epoque": 12,
       "id": "decision:exemple",
       "type": "constitution_equipe"
     },
     "effets": [
       {
         "cible": "membre:emile",
         "effet_id": "inscription_equipe:action:exemple:membre:emile",
         "empreinte_preuve": null,
         "statut": "en_attente",
         "tentatives": 0,
         "type": "inscription_membre"
       }
     ],
     "empreinte_journal": "empreinte du journal sans ce champ ni la signature",
     "empreinte_version_precedente": null,
     "format": "rKA-journal-effets-31b-v1",
     "signature": "signature de la copie sur le journal avec son empreinte",
     "version_journal": 1
   }
   ```
   Dans l'exemple, les valeurs descriptives des empreintes et de la signature sont remplacées en production par leurs valeurs canoniques ; toute empreinte SHA-256 est une chaîne de 64 caractères hexadécimaux minuscules. `empreinte_journal` est le SHA-256 de l'objet canonique sans les champs `empreinte_journal` et `signature`. La `signature` porte sur l'objet canonique contenant `empreinte_journal` mais sans le champ `signature`, et se vérifie avec la clef de la copie dans le registre source référencé par le certificat. `version_journal` commence à 1 et augmente de 1 à chaque transition. `empreinte_version_precedente` vaut null pour la version 1, puis contient la valeur `empreinte_journal` de la version précédente. Les versions antérieures sont conservées sans réécriture.
   Chaque effet possède un `effet_id` stable, utilisé comme clef d'idempotence par le réceptionnaire, un `type`, une `cible`, un `statut`, un entier `tentatives` et une `empreinte_preuve`. Les seuls statuts sont `en_attente`, `en_cours`, `applique` et `echec`. Le statut initial est `en_attente` avec `tentatives = 0` et `empreinte_preuve = null`. Chaque passage à `en_cours` incrémente `tentatives`. Seules les transitions `en_attente -> en_cours`, `en_cours -> applique`, `en_cours -> echec`, `echec -> en_cours` et, lors de la réconciliation après interruption, `en_cours -> en_attente` sont admises. `empreinte_preuve` reste null tant que l'effet n'est pas `applique`, puis contient l'empreinte de la preuve enregistrée.
   À la reprise, la copie vérifie le certificat, les empreintes et la signature, puis rapproche chaque `effet_id` des effets déjà présents dans le dépôt. Elle ne rejoue jamais un effet `applique`. Elle reprend les effets `en_attente` ou `echec` avec le même `effet_id`. Pour un effet `en_cours`, elle recherche d'abord sa preuve : si elle la trouve, elle le marque `applique` ; sinon elle le remet `en_attente` et le rejoue avec le même `effet_id`, que le réceptionnaire déduplique. Chaque transition produit une nouvelle version signée du journal.
4. Après certification de la constitution, l'Équipe de mise en œuvre travaille dans un cadre autre que reteKuneAgi, par exemple un espace de travail partagé comme NextCloud : l'unique objet de reteKuneAgi est d'élaborer et de sélectionner les actions engageant les ressources d'un collectif, pas de les réaliser une fois sélectionnées. L'Équipe utilise également un autre canal pour diffuser l'information sur la réalisation ultérieure de la Proposition d'Action.
5. Le délai de désélection court à partir de `date_selection`, avec `echeance = date_selection + duree`. \[Le système compare la date actuelle fournie par l'horloge commune avec `echeance` et constate si `date_constat > echeance` / *Si la date est strictement supérieure à `echeance = date_selection + duree` (7 jours par défaut, Glossaire métier), Driss demande à désélectionner la Proposition d'Action. Le système vérifie que les conditions de désélection sont bien satisfaites. Si c'est le cas,*\] La condition de délai est satisfaite dès que `date_constat > echeance`, mais la désélection n'est recevable que si aucune acceptation valide signée avant `echeance` n'a été reçue. À `date_constat = echeance`, elle n'est pas possible. Une acceptation signée avant l'échéance empêche la désélection même sans certificat de constitution, sans inscrire son auteur dans la liste effective. Si ces conditions sont réunies, l’application constitue une vue candidate qui référence le dossier et le certificat de sélection, les acceptations reçues avec leurs dates de signature et de réception, et la référence temporelle. Après attestation par les copies et vérification d’un nouveau certificat `3X > 2C`, le système : (1) enregistre la Proposition d'Action comme désélectionnée par manque d'Équipe de mise en œuvre, en référençant le dossier et le certificat de sélection du scénario 31a sans recalculer ses seuils démocratiques ; (2) journalise chacun des effets selon le format de l'étape 3 ; (3) informe tous les membres de la communauté de ce résultat confirmé. Sans certificat, la désélection reste provisoire et sans effet. Une acceptation parvenue après le terme est conservée comme acte tardif mais ne renverse pas une désélection certifiée, qui est définitive. La désélection ne déclenche aucun mouvement des Jetons de Priorité : restitués à leurs propriétaires lors de la sélection (scénario 31a), ils restent à leur disposition.
6. Lorsque le scénario 31a certifie la sélection d'une Proposition d'Action différente de celle précédemment sélectionnée pour le même Problème, le certificat de remplacement référence l'identifiant de l'ancienne Équipe. L'application ajoute alors à son journal un effet de type `cloture_equipe` ayant pour cible cette ancienne Équipe. Après vérification du certificat, elle enregistre sa clôture, empêche toute nouvelle inscription et informe ses membres. Cet effet suit le même format et les mêmes règles de reprise ; son rejeu ne produit aucun doublon. Les enregistrements antérieurs demeurent dans l'historique.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant EFG as Émile, Fatou et Gerhard
    participant S as Application reteKuneAgi
    participant C as Dépôt de communauté
    participant Dr as Driss
    participant M as Membres de la communauté
    participant K as Copies éligibles
    EFG->>S: Signent leurs acceptations datées
    S->>C: Enregistre les acceptations provisoires et leurs dates
    S->>K: Soumet la vue de constitution de l'Équipe
    K-->>S: Attestations pour la même vue
    alt Quorum de constitution atteint
        S->>C: Vérifie le certificat 3X > 2C et inscrit la liste effective
        S->>C: Journalise les effets et leurs preuves
    else Quorum de constitution absent
        C-->>EFG: Liste provisoire, aucune inscription effective
    end
    alt Date strictement supérieure à l'échéance
        alt Acceptation valide signée avant l'échéance reçue
            C-->>Dr: Désélection empêchée, inscription effective toujours soumise au certificat
        else Aucune acceptation valide signée avant l'échéance
            Dr->>S: Demande la désélection de la Proposition d'Action
            S->>K: Soumet la vue de désélection référençant la sélection certifiée
            K-->>S: Attestations pour la même vue
            alt Quorum de désélection atteint
                S->>C: Vérifie le certificat et enregistre la désélection définitive
                S->>C: Journalise les effets et leurs preuves
                C-->>M: Proposition désélectionnée, Jetons de Priorité inchangés
                C-->>EFG: Acceptation tardive sans effet sur la désélection
            else Quorum de désélection absent
                C-->>M: Désélection provisoire, aucun effet effectif
            end
        end
    end
    opt Remplacement certifié par une autre Proposition d'Action
        S->>C: Enregistre la clôture de l'Équipe précédente après certificat de remplacement
        S->>C: Journalise cloture_equipe avec un identifiant stable
        C-->>EFG: Ancienne Équipe close, aucune nouvelle inscription
    end
    opt Interruption puis reprise
        S->>C: Vérifie le journal et rapproche les preuves par effet_id
        S->>C: Réconcilie les effets en_cours avant tout rejeu
        S->>C: Reprend seulement les effets en_attente ou echec
    end
```

L'Équipe de mise en œuvre marque la frontière du logiciel : reteKuneAgi s'arrête à la sélection de l'action, sa réalisation se fait ailleurs, dans un cadre et sur un canal choisis par l'Équipe. Les acceptations signées restent provisoires pour l'inscription jusqu’au certificat de constitution, mais une acceptation valide signée avant `echeance` empêche déjà la désélection dès sa réception. Le délai court depuis `date_selection`, non depuis une observation locale. La désélection est recevable seulement lorsque `date_constat > date_selection + duree` et qu'aucune acceptation valide signée avant cette échéance n'a été reçue. À date exactement égale à l'échéance, elle n'est pas possible. Après certification selon le quorum strict `3X > 2C`, sous l’hypothèse `3B < C`, la désélection est définitive : une acceptation parvenue après le terme est conservée comme acte tardif mais ne la renverse pas.

Le journal `rKA-journal-effets-31b-v1` conserve, pour chaque copie et chaque décision, les identifiants stables des effets, leurs statuts, leurs tentatives et leurs preuves selon le format de l'étape 3. Après interruption, la reprise vérifie le certificat et le journal, ne rejoue jamais un effet `applique`, réconcilie les effets `en_cours` avec les preuves déjà présentes et ne reprend que les effets restants avec le même identifiant d'idempotence. Lorsqu'une autre Proposition d'Action remplace la sélection selon le scénario 31a, une époque supérieure et un nouveau certificat sont exigés, et l'Équipe de la Proposition précédente est close par un effet journalisé et idempotent. La désélection ne déclenche aucun mouvement des Jetons de Priorité : restitués à leurs propriétaires lors de la sélection (scénario 31a), ils restent à leur disposition, et la Proposition d'Action désélectionnée ne peut plus satisfaire la cinquième condition du scénario 31a, qui exige qu'elle n'ait pas été désélectionnée par manque d'Équipe de mise en œuvre.

Cas d'utilisation : « Soutenir et sélectionner ». Retour à l'analyse : [[rKA Analyse]].