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
titre: 'rKA Scénario 51 : Faire vérifier un scrutin par un tiers'
type: document
themes:
- genie-logiciel
- scenarios
- democratie
- securite
- kuneagi
resume: 'Scénario de transparence : un tiers non membre copie les dépôts publics, vérifie les empreintes, rejoue les calculs entiers, le dépouillement, le classement majoritaire, les profils R et le tirage éventuel, puis exporte les justificatifs sans accéder aux identités. Lorsque la coordination est requise, il vérifie aussi registres, attestations et certificat `3X > 2C`, sans pouvoir démontrer à lui seul l''hypothèse réelle `3B < C`, et contrôle l''unicité des `membre_id` et des copies. L''export inclut reçus signés, journal, réclamations et corrections pour contrôler la complétude, rejouer les bulletins omis prouvés et vérifier les corrections après publication.'
schema_version: 1
uid: 01MAZHHG00NZH8TATGPP55KR2V
date_creation: 2026-12-29
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Faire vérifier un scrutin par un tiers**

## Résumé

Une journaliste veut vérifier que la charte des Tilleuls a bien été modifiée par le vote que la coopérative annonce. Elle n'est pas membre. Elle copie le dépôt public de la communauté, y lance les outils de vérification et refait les calculs et le dépouillement. Elle n'apprend l'identité de personne : il n'y a que des pseudonymes.

L'export comprend le dossier de calcul et les vues référencées par empreinte. Pour un Jugement Majoritaire, il contient aussi les profils réels et adaptés, les mentions majoritaires, les valeurs et le classement majoritaires ainsi que les justificatifs du tirage éventuel, selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]]. Règles communes de vue et de dossier : [[rKA Dossiers de calcul et seuils entiers]]. Lorsque le scrutin ou la transition appartient au périmètre de coordination, l’export comprend aussi la vue de coordination, les registres source et cible, les attestations complètes et le certificat selon [[rKA Coordination des vues et certificats de quorum]]. Cette extension conditionnelle ne modifie pas automatiquement le régime de l’exemple de charte.

L'export du tiers comprend aussi les reçus signés `rKA-recu-acte-v1`, le journal `rKA-journal-scrutin-v1`, les réclamations `rKA-reclamation-omission-v1` et les corrections `rKA-correction-scrutin-v1`, selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. Le contrôle porte donc sur la complétude des entrées autant que sur l'exactitude du calcul sur la liste fournie : le tiers rapproche actes acceptés, reçus, journal et liste close, puis recalcule toute omission prouvée. Il vérifie qu'une correction après publication supplée l'ancien dossier avec les époques et certificats requis et des effets sans doublon. Une allégation sans reçu ni autre preuve signée est distinguée d'une omission établie.

## Acteurs en jeu

- **Un tiers** : journaliste, chercheur, autorité de contrôle.
- **Outil de vérification** : la ligne de commande de Kunereti, libre.
- **Dépôt de communauté**, dans sa partie publique.

## Prérequis

- La communauté a rendu public son dépôt, ou en remet une copie au tiers.
- Le scrutin est clos et dépouillé.
- Le dossier de calcul, la charte, les listes, les actes, les reçus signés, le journal, la liste de clôture et les réclamations ou corrections éventuelles nécessaires au rejeu et au contrôle de complétude sont exportés avec le scrutin.
- Lorsque la coordination est requise, les registres source et cible, les attestations et le certificat sont exportés avec leurs versions et époques.
- Le tiers a installé l'outil de vérification.

## Étapes du scénario

1. Le tiers obtient l'adresse du dépôt et l'empreinte de la clé racine, par le QR code de la communauté.
2. Il copie le dépôt et l'export du scrutin, qui comprend les actes, les reçus signés, le journal chaîné en ajout seul, la liste de clôture, les réclamations et les corrections éventuelles avec leurs preuves et références de certification.
3. L'outil vérifie la chaîne de confiance : la clé racine, les autorités, les fiches de membres et leurs clés. Lorsque la coordination est requise, il vérifie aussi le registre des copies et les transitions certifiées qui ont produit les versions source et cible, sans confondre clefs de copies et clefs des membres. Il refuse tout doublon de `copie_id`, de `membre_id` ou de clef publique parmi les copies inscrites et recalcule `C` depuis les seules copies actives.
4. Il vérifie le scrutin : la version de la charte, le corps électoral figé à l'ouverture, la signature et la révision courante de chaque acte, les listes figées à la clôture, les reçus signés et la chaîne du journal. Il rapproche les actes acceptés, les reçus et la liste close pour détecter toute omission, sans confondre un acte réellement tardif avec un acte prouvé reçu dans les temps.
5. Il recalcule les empreintes canoniques et vérifie que le dossier référence exactement les vues exportées. Il refuse toute référence manquante ou divergente.
6. Il recalcule `M`, `X` et chaque seuil en nombres entiers selon [[rKA Dossiers de calcul et seuils entiers]]. Pour un scrutin de charte régi par [[rKA Scénario 05 : Modifier la charte par un scrutin scellé]], il distingue le quorum sur les engagements valides et la majorité sur les bulletins révélés et valides. Lorsque le certificat de coordination est requis, il recalcule séparément `C` depuis le registre source et `X` depuis les attestations éligibles distinctes, puis vérifie `3X > 2C`, les signatures, les époques, les versions, l’absence de double emploi d’une copie et l’unicité des `copie_id`, des `membre_id` et des clefs publiques parmi les copies inscrites.
7. Il refait le dépouillement après le contrôle de complétude et compare son résultat au résultat publié. Si un reçu ou le journal prouve qu'un bulletin valide reçu dans les temps a été omis, il recalcule le dossier corrigé et vérifie que la correction publiée supplée l'ancien avec les références requises. Sans preuve, il documente la divergence ou la réclamation sans modifier automatiquement le résultat. Pour un Jugement Majoritaire, il recalcule les mentions majoritaires par médiane inférieure, les valeurs et le classement majoritaires, les profils adaptés par R et le tirage vérifiable éventuel selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]].
8. Il vérifie que la modification de la charte correspond bien au texte soumis au vote, par son empreinte.
9. Le tiers exporte les données du scrutin dans un format ouvert : mentions par pseudonyme, profils réels et adaptés, mentions majoritaires, valeurs et classement majoritaires, justificatifs du tirage éventuel, vues canoniques et dossier de calcul, ainsi que reçus signés, journal chaîné, liste de clôture, réclamations, preuves et corrections avec leurs empreintes et références de certification. Si la coordination s’applique, il ajoute les registres, attestations, certificat, preuves d’équivocation éventuelles et résultat de précédence des époques.
10. Il peut attester ce qu'il a constaté. Il ne peut pas dire qui a voté quoi, seulement quel pseudonyme. Le registre prouve l'unicité d'une copie par `membre_id`, pas celle des personnes physiques. En mode léger, plusieurs comptes et copies d'une même personne sont acceptés ; en mode robuste, l'unicité effective dépend aussi de l'invariant « au plus un compte actif par hashcode ». Pour la coordination, il vérifie des clefs, des signatures et des calculs, mais ne peut pas démontrer que les copies sont réellement indépendantes ni que l’hypothèse réelle `3B < C` est satisfaite.

11. Les contrôles minimaux couvrent trois cas : un bulletin valide omis avec reçu signé et réception dans les temps est réintégré par recalcul ; une allégation sans reçu ni preuve signée du journal est conservée sans changement automatique ; une correction après publication conserve l'ancien dossier, fait suppléer le nouveau avec les époques et certificats requis et vérifie des effets idempotents ou compensés une seule fois. Un acte réellement tardif ne peut pas utiliser cette procédure.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant T as Tiers
    participant O as Outil de vérification
    participant C as Dépôt de communauté
    T->>C: Copie le dépôt public et l'export du scrutin
    T->>O: Lance la vérification
    O->>C: Lit clés, charte, listes et actes
    O->>C: Lit reçus, journal, réclamations et corrections
    O->>O: Recalcule les empreintes des vues et la chaîne du journal
    O->>O: Rapproche actes acceptés, reçus et liste close
    O->>O: Rejoue les seuils entiers et le dépouillement
    O->>O: Recalcule mentions majoritaires, classement, profils R et tirage éventuel
    opt Coordination requise
        O->>C: Lit registres source et cible, attestations et certificat
        O->>O: Vérifie signatures, versions, époques et unicité des membres et copies
        O->>O: Recalcule C et X puis le seuil strict 3X > 2C
        O->>O: Contrôle la liaison au dossier et la précédence
    end
    opt Bulletin omis avec reçu valide
        O->>O: Recalcule le dossier corrigé avec le bulletin reçu dans les temps
    end
    opt Allégation sans preuve signée
        O->>O: Conserve la réclamation sans changement automatique du résultat
    end
    opt Correction après publication
        O->>O: Vérifie nouveau dossier, époques, certificats et effets sans doublon
    end
    O-->>T: Résultat identique au résultat publié ou divergence documentée
    T->>O: Exporte les données et justificatifs en format ouvert
```

Cette transparence était visée par les spécifications de 2011, qui offraient le téléchargement de la base, et approchée par KuneAgi en 2017 avec l'export des justificatifs de scrutin. Elle est ici structurelle. Pour un Jugement Majoritaire, le tiers peut rejouer le document commun, les profils R et le tirage éventuel à partir des vues exportées. Sa limite demeure celle de tout le système : on vérifie des signatures et des calculs, pas des personnes. Pour la coordination, le tiers peut établir qu’un certificat satisfait formellement `3X > 2C`, mais non que les copies sont indépendantes ou que l’hypothèse de sécurité réelle `3B < C` est respectée.

Cas d'utilisation : « Garantir la confiance sans serveur ». Retour à l'analyse : [[rKA Analyse]].