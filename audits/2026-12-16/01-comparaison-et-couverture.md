# Comparaison des deux projets et couverture des scénarios

[Audit du 16 décembre](README.md) · [Suivi du 18 décembre](07-sources-et-controles.md#suivi) · [Inventaire et liens vers les variantes](07-sources-et-controles.md) · [Recette](06-recette.md)

## Ce que change réellement l’amendement

Kunereti organise la délibération participative au sens large. Les contributions alimentent des fiches d’idées, les groupes élaborent des propositions, les membres disposent de soutiens et d’oppositions et un comité rend un avis. Voir [KA, l. 40–46][src-KA-40-46], [K30, l. 43–50][src-K30-43-50] et [K31, l. 45–52][src-K31-45-52].

reteKuneAgi vise à choisir démocratiquement des actions qui engagent les ressources d’un collectif. Cette spécialisation est revendiquée dans [RP, l. 139–147][src-RP-139-147] et [RG, l. 30–33][src-RG-30-33]. Le changement de vocabulaire recouvre donc un changement de pouvoir de décision. Le collectif sélectionne une action sur des critères définis par la charte. Les anciens participants du groupe peuvent ensuite en constituer l’équipe.

| Dimension | Kunereti | reteKuneAgi | Incidence pour le projet d’origine |
| --- | --- | --- | --- |
| Initiative | Contribution libre puis extraction d’idées | Problème ou action directement rédigé, modèle et nature d’action | Garder deux portes d’entrée configurables. Ne pas imposer un modèle à chaque contribution KR. |
| Organisation | Graphe de contributions et d’idées | Étiquettes fixes, filtres logiques locaux, problèmes et actions reliés | Réutiliser la recherche locale et les références entre versions. |
| Coécriture | Wiki, validation par un pair, amendements | Wiki ou amendements. Première version distincte du groupe | Conserver la validation de KR comme option. Mutualiser la gestion des révisions et des scrutins. |
| Engagement | Soutien ou opposition sur une proposition, avis du comité | Priorité positive sur un problème, jugement sur chaque action, sélection conditionnelle | Séparer les règles métier. Ne pas convertir automatiquement des oppositions en notes ni des soutiens en priorités. |
| Gouvernance | Vérification par pairs, autorité élue, recours | Admission légère ou robuste, annuaire facultatif, décisions permanentes | Réutiliser les procédures de contrôle. Clarifier ce qui arrive à l’élection et au recours. |
| Après décision | Suivi de mise en œuvre dans KR | Appel à une équipe puis exécution et information externes | Prévoir une preuve minimale de transmission du mandat, sans étendre le périmètre de rKA. |
| Infrastructure | Identités, fichiers signés, règles déclarées, clôture signée | Même ambition avec délais dépendant souvent d’une référence de temps | Traiter le temps comme un choix de fonctionnement explicite dans les deux projets. |

**Recommandation de rapprochement.** Conserver Kunereti comme référence générale, décrire reteKuneAgi comme une configuration métier distincte et partager les règles de preuve communes. Les scénarios réutilisés doivent nommer explicitement les différences. La suppression de la présentation générale et la réécriture partielle de l’analyse KR dans la branche n’assurent pas cette séparation.

## Table de correspondance

Les numéros rKA ouvrent le passage de l’analyse amendée. Les numéros KR ouvrent le scénario d’origine. La colonne « État » distingue les variantes d’écriture des décisions prises. « Renvoi » désigne un lien explicite vers une fiche KR. « Résumé » désigne un scénario rKA sans fiche détaillée dédiée ni lien direct de fiche KR. Les liens de la dernière colonne mènent au constat et à son essai proposé.

**Bilan de couverture.** 51 numéros KR, dont 35 repris sous leur numéro de base et 16 absents de la liste. Les subdivisions ajoutent neuf entrées, puis le nouveau 52 porte le total à 45. Parmi elles, 32 ont des fiches dédiées, 10 renvoient à KR et 3 restent au stade de résumé. Les 72 fichiers de scénarios ajoutés représentent 32 sujets. Aucun comptage de fichiers ne mesure à lui seul la qualité des parcours.

### 1 · Faire vivre la communauté

| rKA | Objet | Origine KR | État | Écart ou règle à vérifier | Analyse et essai |
| --- | --- | --- | --- | --- | --- |
| [01a][src-RA-115] | Fonder | [01][src-K01] | 3 fiches | Deux forges et un QR. Sortie du régime fondateur non définie. | [I1](02-identites-et-annuaire.md#i1) · [T01](06-recette.md#t01) |
| [01b][src-RA-121] | Dupliquer une communauté | [01][src-K01] | 3 fiches | Nouvelle racine et réadmission. Sort des données copiées à régler selon les deux modes. | [I1](02-identites-et-annuaire.md#i1) · [T02](06-recette.md#t02) |
| [02][src-RA-127] | Rejoindre | [02][src-K02] | 3 fiches | Le clonage précède les restrictions. Les contrôles d’unicité ordinaires bloquent les reprises. | [I2](02-identites-et-annuaire.md#i2) · [T03](06-recette.md#t03) |
| [03a][src-RA-133] | Admission légère | [03][src-K03] | 3 fiches | Automatisation sans preuve d’unicité humaine. Deux réservations du même nom restent possibles. | [I2](02-identites-et-annuaire.md#i2) · [T04](06-recette.md#t04) |
| [03b][src-RA-139] | Admission robuste | [03][src-K03] | 3 fiches | Branches A et B, désaccord sur la quarantaine et le silence. Attestation à lier au dossier. | [I3](02-identites-et-annuaire.md#i3) · [T05](06-recette.md#t05) |
| [03c][src-RA-145] | Insérer dans l’annuaire | [03][src-K03] | 3 fiches | Le suivi des messages ne prouve pas l’installation des contacts. | [I6](02-identites-et-annuaire.md#i6) · [T06](06-recette.md#t06) |
| [04a][src-RA-166] | Perte en mode léger | [04][src-K04] | 3 fiches | La réinscription indépendante est cohérente, l’ancien compte peut rester actif. | [I4](02-identites-et-annuaire.md#i4) · [T07](06-recette.md#t07) |
| [04b][src-RA-172] | Perte en mode robuste | [04][src-K04] | 3 fiches | Il manque les clés nécessaires à l’échange de vérification avant la réémission. | [I4](02-identites-et-annuaire.md#i4) · [T08](06-recette.md#t08) |
| [05][src-RA-178] | Changer la charte | [05][src-K05] | Renvoi | Le scrutin scellé s’applique, sa prise d’effet et les migrations restent à écrire. | [A2](05-architecture-et-confiance.md#a2), [A3](05-architecture-et-confiance.md#a3) · [T09](06-recette.md#t09) |
| [07][src-RA-184] | Relier deux communautés | [07][src-K07] | Résumé | La lecture peut devenir unilatérale. Le lien signé ne définit pas toutes les autorisations. | [A4](05-architecture-et-confiance.md#a4) · [T10](06-recette.md#t10) |
| [38a][src-RA-190] | Démissionner | [38][src-K38] | 2 fiches | Distinguer révocation, file, appréciations et sort des bulletins en cours. | [I7](02-identites-et-annuaire.md#i7) · [T11](06-recette.md#t11) |
| [38b][src-RA-196] | Réparer l’annuaire | [38][src-K38] | 2 fiches | Le raccordement par numéro peut donner deux fois le même voisin. | [I6](02-identites-et-annuaire.md#i6) · [T12](06-recette.md#t12) |
| [39][src-RA-213] | Gérer le profil | [39][src-K39] | Renvoi | La levée volontaire du pseudonymat fragilise l’anonymat annoncé à un tiers. | [A4](05-architecture-et-confiance.md#a4) · [T13](06-recette.md#t13) |
| [40][src-RA-219] | Suspendre et rétablir | [40][src-K40] | 2 fiches | Séparer les causes de suspension et les dates du mandat. | [I7](02-identites-et-annuaire.md#i7) · [T14](06-recette.md#t14) |

### 2 · Faire une veille

| rKA | Objet | Origine KR | État | Écart ou règle à vérifier | Analyse et essai |
| --- | --- | --- | --- | --- | --- |
| [42][src-RA-227] | Suivre un intérêt | [42][src-K42] | 2 fiches | Les requêtes locales remplacent la veille sur les idées. Les types couverts diffèrent. | [G6](03-groupes-et-publication.md#g6) · [T15](06-recette.md#t15) |

### 3 · Coécrire et publier

| rKA | Objet | Origine KR | État | Écart ou règle à vérifier | Analyse et essai |
| --- | --- | --- | --- | --- | --- |
| [14a][src-RA-235] | Créer le premier texte | [14][src-K14] | 2 fiches | L’initiative directe remplace l’idée mûre. Le quota porte sur les soumissions. | [G1](03-groupes-et-publication.md#g1) · [T16](06-recette.md#t16) |
| [41][src-RA-241] | Modérer l’ébauche | [41][src-K41] | Résumé | La fiche dédiée manque. Clarifier l’option, les motifs et le défaut de réponse. | [G1](03-groupes-et-publication.md#g1), [G5](03-groupes-et-publication.md#g5) · [T17](06-recette.md#t17) |
| [14b][src-RA-247] | Créer le groupe | [14][src-K14] | 2 fiches | Quatre options dans l’analyse, trois dans la fiche courte. Distinguer création et activation. | [G1](03-groupes-et-publication.md#g1) · [T18](06-recette.md#t18) |
| [15][src-RA-253] | Entrer ou sortir | [15][src-K15] | 2 fiches | Les plafonds de groupe et de membre se croisent avec la file d’attente. | [G2](03-groupes-et-publication.md#g2) · [T19](06-recette.md#t19) |
| [16][src-RA-259] | Modifier en wiki | [16][src-K16] | Renvoi | La fiche KR doit tenir compte de la phase de travail et du gel du texte. | [G6](03-groupes-et-publication.md#g6) · [T20](06-recette.md#t20) |
| [18][src-RA-265] | Déposer un amendement | [18][src-K18] | Renvoi | La base signée reste essentielle, la référence aux idées devient inadaptée. | [G6](03-groupes-et-publication.md#g6), [V4](04-votes-et-selection.md#v4) · [T21](06-recette.md#t21) |
| [19][src-RA-271] | Voter les amendements | [19][src-K19] | 2 fiches | Le recouvrement transitif et le dernier bulletin reçu doivent être déterminés. | [V4](04-votes-et-selection.md#v4) · [T22](06-recette.md#t22) |
| [20][src-RA-277] | Dépouiller | [20][src-K20] | 2 fiches | Le quorum KR disparaît dans la fiche longue. Méthode et co-signatures incomplètes. | [V4](04-votes-et-selection.md#v4), [V5](04-votes-et-selection.md#v5) · [T23](06-recette.md#t23) |
| [21][src-RA-283] | Publier ou continuer | [21][src-K21] | 2 fiches | Les trois scrutins simultanés évitent de revoter les paramètres après refus. | [V4](04-votes-et-selection.md#v4) · [T24](06-recette.md#t24) |
| [22][src-RA-289] | Dupliquer un travail | [22][src-K22] | 2 fiches | Nouvelle filiation sans transfert de pouvoir. La copie des discussions est à restreindre. | [G4](03-groupes-et-publication.md#g4) · [T25](06-recette.md#t25) |
| [23][src-RA-295] | Fusionner des problèmes | [23][src-K23] | 2 fiches | Accord des groupes et méthode de fusion divergent. Sort des priorités absent. | [G4](03-groupes-et-publication.md#g4) · [T26](06-recette.md#t26) |
| [44][src-RA-301] | Décider de la composition | [44][src-K44] | 2 fiches | Majorité qualifiée et droit de réponse. Validité et quorum à fixer. | [G2](03-groupes-et-publication.md#g2) · [T27](06-recette.md#t27) |
| [45][src-RA-307] | Apprécier ses pairs | [45][src-K45] | 2 fiches | Option ou obligation, attribution et calcul à stabiliser. | [G3](03-groupes-et-publication.md#g3) · [T28](06-recette.md#t28) |
| [46a][src-RA-313] | Inactivité individuelle | [46][src-K46] | 2 fiches | Le critère vote ou amendement ignore la rédaction wiki. | [G3](03-groupes-et-publication.md#g3) · [T29](06-recette.md#t29) |
| [46b][src-RA-319] | Inactivité collective | [46][src-K46] | 2 fiches | Le délai de recrutement et les contrôles en cours se chevauchent. | [G3](03-groupes-et-publication.md#g3) · [T30](06-recette.md#t30) |
| [47][src-RA-325] | Contrôler la conformité | [47][src-K47] | 2 fiches | Le pilote à cinq ne fournit que deux contrôleurs hors d’un groupe de trois. | [G5](03-groupes-et-publication.md#g5) · [T31](06-recette.md#t31) |

### 4 · Discuter

| rKA | Objet | Origine KR | État | Écart ou règle à vérifier | Analyse et essai |
| --- | --- | --- | --- | --- | --- |
| [24][src-RA-333] | Discuter | [24][src-K24] | Renvoi | Les fils signés doivent préserver le contexte de révision. | [G6](03-groupes-et-publication.md#g6) · [T32](06-recette.md#t32) |
| [25][src-RA-339] | Recevoir les alertes | [25][src-K25] | Renvoi | Calcul local conservé, traitement du retard à préciser. | [G6](03-groupes-et-publication.md#g6) · [T33](06-recette.md#t33) |
| [26][src-RA-345] | Résumer un fil | [26][src-K26] | Renvoi | Le synthétiseur subsiste malgré le retrait du parcours de contrôle des agents. | [G6](03-groupes-et-publication.md#g6), [A5](05-architecture-et-confiance.md#a5) · [T34](06-recette.md#t34) |
| [27a][src-RA-351] | Correspondance privée | [27][src-K27] | 2 fiches | La signature, le destinataire et la taille laissent des métadonnées. | [I5](02-identites-et-annuaire.md#i5) · [T35](06-recette.md#t35) |
| [27b][src-RA-357] | Échanges d’admission | [27][src-K27] | 2 fiches | L’écriture du candidat et la conservation des données contredisent d’autres fiches. | [I4](02-identites-et-annuaire.md#i4), [I5](02-identites-et-annuaire.md#i5) · [T36](06-recette.md#t36) |
| [28][src-RA-363] | Juger un signalement | [28][src-K28] | 2 fiches | Le jury tranche le masquage. L’égalité et le recours doivent être univoques. | [G5](03-groupes-et-publication.md#g5) · [T37](06-recette.md#t37) |
| [29][src-RA-369] | Écrire dans deux langues | [29][src-K29] | 2 fiches | Extension notable de la traduction à l’édition avec retour à la langue de référence. | [G6](03-groupes-et-publication.md#g6) · [T38](06-recette.md#t38) |

### 5 · Prioriser et sélectionner

| rKA | Objet | Origine KR | État | Écart ou règle à vérifier | Analyse et essai |
| --- | --- | --- | --- | --- | --- |
| [30a][src-RA-378] | Prioriser les problèmes | [30][src-K30] | 2 fiches | Jetons positifs, budget individuel et unicité par problème à aligner. | [V3](04-votes-et-selection.md#v3) · [T39](06-recette.md#t39) |
| [30b][src-RA-384] | Juger une action | [30][src-K30] | 2 fiches | Jugement individuel modifiable, visibilité incompatible avec le scellement général. | [V2](04-votes-et-selection.md#v2), [V3](04-votes-et-selection.md#v3) · [T40](06-recette.md#t40) |
| [31][src-RA-390] | Sélectionner et mandater | [31][src-K31] | 2 fiches | Fin du feu tricolore. Les conditions de classement et les bornes se contredisent. | [V1](04-votes-et-selection.md#v1), [V2](04-votes-et-selection.md#v2) · [T41](06-recette.md#t41) |

### 6 · Garantir la confiance

| rKA | Objet | Origine KR | État | Écart ou règle à vérifier | Analyse et essai |
| --- | --- | --- | --- | --- | --- |
| [32][src-RA-398] | Échanger sans forge | [32][src-K32] | Renvoi | Les écritures hors ligne demeurent des propositions avant acceptation. | [A1](05-architecture-et-confiance.md#a1), [A2](05-architecture-et-confiance.md#a2) · [T42](06-recette.md#t42) |
| [33][src-RA-404] | Refuser une fusion | [33][src-K33] | Renvoi | Le membre doit vérifier les décisions même si la forge ne le fait plus. | [A1](05-architecture-et-confiance.md#a1), [A3](05-architecture-et-confiance.md#a3) · [T43](06-recette.md#t43) |
| [51][src-RA-410] | Faire vérifier par un tiers | [51][src-K51] | Renvoi | La copie intégrale est incompatible avec la confidentialité promise. | [A4](05-architecture-et-confiance.md#a4) · [T44](06-recette.md#t44) |
| [52][src-RA-416] | Reconstituer la communauté | Ajout | Résumé | Nouveau scénario. Le courriel ne démontre ni mandat ni continuité de la racine. | [I6](02-identites-et-annuaire.md#i6), [A1](05-architecture-et-confiance.md#a1) · [T45](06-recette.md#t45) |

## Les 16 numéros KR absents du catalogue amendé

Une absence du catalogue ne constitue pas à elle seule une perte fonctionnelle. Les 51 fichiers KR restent présents dans l’arbre amendé. Le tableau distingue les choix compatibles avec la spécialisation des dépendances encore nécessaires.

| KR | Lecture et risque | Suite proposée |
| --- | --- | --- |
| [06][src-K06] Élection et révocation | Les autorités, la médiation et la trésorerie restent nécessaires. Le scénario 33 invoque même la révocation. | **Réintroduire** l’élection des rôles et la suppléance. Ne pas rétablir un comité décisionnaire par défaut. |
| [08][src-K08] Contribution libre | Remplacée par le premier document de 14a. | Conserver côté KR. Pour rKA, accepter un premier jet incomplet et une aide au choix du modèle. |
| [09][src-K09] Question et réponses | Une discussion 24 ne fournit pas un questionnaire structuré. | Laisser hors du périmètre rKA tant qu’aucune décision ne dépend de ce type de consultation. |
| [10][src-K10] Appel à idées | L’initiative est ouverte à tout membre. Le problème donne le contexte des solutions. | Conserver côté KR. Documenter l’absence de date limite pour la mise en concurrence des actions rKA. |
| [11][src-K11] Fiches d’idées | Le curateur disparaît de la chaîne nominale. | Retirer les références résiduelles au dépôt d’idées dans les documents rKA. Garder la fonction d’origine dans KR. |
| [12][src-K12] Contester une fiche | Plus de fiche d’idée à contester. Des synthèses et traductions peuvent rester infidèles. | Reprendre le droit de signaler l’erreur, relier la correction aux sources et retirer les dérivés obsolètes. |
| [13][src-K13] Carte des contenus | La recherche par étiquette ne restitue pas tous les liens d’ascendance et de concurrence. | Ajouter une vue locale problème → actions → versions et doublons. Conserver la provenance des copies. |
| [17][src-K17] Validation par un pair | Deux modes seulement dans [RP, l. 392–400][src-RP-392-400]. Le contrôle 47 ne valide pas chaque modification. | Choix cohérent en rKA. Ne pas supprimer le troisième mode du projet général. |
| [34][src-K34] Contestation | Recours encore annoncé par [RP, l. 602][src-RP-602], nécessaire en cas d’omission de bulletin. | **Réintroduire** avec reçus, délai, jury indépendant et traitement des effets provisoires. |
| [35][src-K35] Changement d’exécutant | L’objet « idée » disparaît, quatre fonctions assistées restent. | Transposer la révocation de clé, la comparaison et la provenance aux agents maintenus. |
| [36][src-K36] Instructions dans le contenu | Le risque persiste dans les messages, traductions et aides à l’amendement. | Réintroduire un scénario d’erreur pour chaque périmètre d’écriture d’agent. |
| [37][src-K37] Import d’instance | [RP, l. 663][src-RP-663] privilégie une reprise manuelle vu le faible volume déclaré. 01b concerne déjà des dépôts. | Inventorier et attester les archives importées. Aucun vote historique ne devient un scrutin vérifié par copie. |
| [43][src-K43] Observateur | L’acteur subsiste dans l’analyse et le glossaire. Le droit de lecture des personnes en attente est restreint. | Définir les droits par visibilité du groupe et restaurer ou retirer explicitement le rôle. |
| [48][src-K48] Événement | La logistique des réunions n’est pas nécessaire à la sélection. | Laisser hors du périmètre. Une référence externe dans une discussion peut suffire. |
| [49][src-K49] Mise en œuvre | [L31, l. 82–114][src-L31-82-114] arrête la responsabilité de l’outil à la désignation de l’équipe. | Documenter le canal de reddition de comptes et le cas sans volontaire. Ne pas ajouter de suivi opérationnel si le besoin reste externe. |
| [50][src-K50] Statistiques | L’historique des mouvements subsiste. Les statistiques d’opposition n’ont plus la même signification. | Fournir effectifs, évolution des priorités, participation et raisons du classement, dans les limites de visibilité. |

## Quatre parcours de contrôle de bout en bout

1. **Une personne contribue.** 01a → 02 → 03a ou 03b avec 27b → 03c si activé → 14a → 41 → 14b. Vérifier ce qui a été partagé à chaque étape et ce qui reste local.
2. **Un groupe publie.** 15 et éventuellement 44 → 16 ou 18–20 → 21 → 47 → 45. En cas de refus, retour à l’itération déjà paramétrée. Vérifier que la bonne version passe au bon public.
3. **La communauté choisit.** Publier d’abord un problème, puis au moins deux actions par le parcours précédent. 30a et 30b → 31 → équipe ou désélection. Refaire le calcul sur deux copies et vérifier chaque restitution.
4. **La continuité est mise à l’épreuve.** Perte des clés 04a ou 04b, sanction 40, démission 38a et 38b, échange direct 32, fusion litigieuse 33, recours KR 34, audit 51 et reprise 52. Contrôler notamment qu’une ancienne copie ne réactive pas un droit révoqué.

Ces parcours constituent une revue des spécifications. Les [cas de recette](06-recette.md) donnent les actions et résultats à tester lorsqu’une implémentation sera disponible.

[src-KA-40-46]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Analyse.md?plain=1#L40-L46
[src-K30-43-50]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2030%20Soutenir%20ou%20rejeter%20une%20proposition.md?plain=1#L43-L50
[src-K31-45-52]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2031%20Rendre%20l%27avis%20du%20comit%C3%A9%20de%20pilotage.md?plain=1#L45-L52
[src-RP-139-147]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L139-L147
[src-RG-30-33]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L30-L33
[src-RA-115]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L115
[src-K01]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2001%20Fonder%20une%20communaut%C3%A9.md
[src-RA-121]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L121
[src-RA-127]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L127
[src-K02]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2002%20Rejoindre%20une%20communaut%C3%A9.md
[src-RA-133]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L133
[src-K03]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2003%20Admettre%20un%20candidat.md
[src-RA-139]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L139
[src-RA-145]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L145
[src-RA-166]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L166
[src-K04]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2004%20Retrouver%20sa%20qualit%C3%A9%20de%20membre%20apr%C3%A8s%20la%20perte%20de%20ses%20cl%C3%A9s.md
[src-RA-172]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L172
[src-RA-178]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L178
[src-K05]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2005%20Modifier%20la%20charte%20par%20un%20scrutin%20scell%C3%A9.md
[src-RA-184]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L184
[src-K07]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2007%20Relier%20deux%20communaut%C3%A9s.md
[src-RA-190]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L190
[src-K38]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2038%20Quitter%20la%20communaut%C3%A9.md
[src-RA-196]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L196
[src-RA-213]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L213
[src-K39]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2039%20G%C3%A9rer%20son%20profil.md
[src-RA-219]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L219
[src-K40]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2040%20Suspendre%20et%20r%C3%A9tablir%20les%20droits%20d%27un%20membre.md
[src-RA-227]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L227
[src-K42]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2042%20Rechercher%20et%20suivre%20ses%20centres%20d%27int%C3%A9r%C3%AAt.md
[src-RA-235]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L235
[src-K14]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2014%20Ouvrir%20un%20groupe%20de%20travail.md
[src-RA-241]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L241
[src-K41]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2041%20Mod%C3%A9rer%20une%20contribution%20avant%20sa%20publication.md
[src-RA-247]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L247
[src-RA-253]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L253
[src-K15]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2015%20Rejoindre%20ou%20quitter%20un%20groupe%20de%20travail.md
[src-RA-259]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L259
[src-K16]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2016%20Modifier%20le%20texte%20en%20mode%20wiki.md
[src-RA-265]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L265
[src-K18]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2018%20Pr%C3%A9parer%20et%20soumettre%20un%20amendement.md
[src-RA-271]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L271
[src-K19]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2019%20Voter%20les%20amendements%20au%20jugement%20majoritaire.md
[src-RA-277]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L277
[src-K20]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2020%20D%C3%A9pouiller%20le%20scrutin%20et%20produire%20la%20nouvelle%20version.md
[src-RA-283]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L283
[src-K21]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2021%20Clore%20l%27it%C3%A9ration%20%3A%20publier%20ou%20continuer.md
[src-RA-289]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L289
[src-K22]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2022%20Dupliquer%20une%20proposition.md
[src-RA-295]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L295
[src-K23]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2023%20Fusionner%20deux%20propositions%20concurrentes.md
[src-RA-301]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L301
[src-K44]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2044%20Admettre%20ou%20exclure%20un%20participant%20par%20un%20vote%20du%20groupe.md
[src-RA-307]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L307
[src-K45]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2045%20Appr%C3%A9cier%20ses%20pairs%20%C3%A0%20la%20sortie%20d%27un%20groupe.md
[src-RA-313]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L313
[src-K46]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2046%20Constater%20l%27inactivit%C3%A9%20d%27un%20participant%20ou%20d%27un%20groupe.md
[src-RA-319]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L319
[src-RA-325]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L325
[src-K47]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2047%20Contr%C3%B4ler%20la%20conformit%C3%A9%20d%27une%20proposition%20avant%20sa%20soumission.md
[src-RA-333]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L333
[src-K24]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2024%20Discuter%20d%27un%20contenu.md
[src-RA-339]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L339
[src-K25]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2025%20Consulter%20ses%20notifications.md
[src-RA-345]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L345
[src-K26]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2026%20Synth%C3%A9tiser%20un%20fil%20de%20discussion.md
[src-RA-351]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L351
[src-K27]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2027%20Envoyer%20un%20message%20priv%C3%A9.md
[src-RA-357]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L357
[src-RA-363]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L363
[src-K28]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2028%20Signaler%20un%20contenu%20et%20le%20faire%20juger.md
[src-RA-369]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L369
[src-K29]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2029%20Traduire%20une%20proposition.md
[src-RA-378]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L378
[src-K30]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2030%20Soutenir%20ou%20rejeter%20une%20proposition.md
[src-RA-384]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L384
[src-RA-390]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L390
[src-K31]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2031%20Rendre%20l%27avis%20du%20comit%C3%A9%20de%20pilotage.md
[src-RA-398]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L398
[src-K32]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2032%20Travailler%20hors%20ligne%20et%20%C3%A9changer%20sans%20forge.md
[src-RA-404]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L404
[src-K33]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2033%20Refuser%20une%20fusion%20ill%C3%A9gale.md
[src-RA-410]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L410
[src-K51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2051%20Faire%20v%C3%A9rifier%20un%20scrutin%20par%20un%20tiers.md
[src-RA-416]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L416
[src-K06]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2006%20%C3%89lire%20un%20comit%C3%A9%20ou%20une%20autorit%C3%A9.md
[src-K08]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2008%20Publier%20une%20contribution.md
[src-K09]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2009%20Poser%20une%20question%20et%20y%20r%C3%A9pondre.md
[src-K10]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2010%20Lancer%20un%20appel%20%C3%A0%20id%C3%A9es.md
[src-K11]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2011%20Tenir%20les%20fiches%20d%27id%C3%A9es.md
[src-K12]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2012%20Contester%20une%20fiche%20d%27id%C3%A9e.md
[src-K13]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2013%20Explorer%20la%20carte%20des%20contenus.md
[src-K17]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2017%20Modifier%20le%20texte%20en%20mode%20avec%20validation.md
[src-RP-392-400]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L392-L400
[src-K34]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2034%20Contester%20un%20scrutin.md
[src-RP-602]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L602
[src-K35]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2035%20Rejouer%20le%20pipeline%20d%27id%C3%A9es%20et%20changer%20d%27ex%C3%A9cutant.md
[src-K36]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2036%20Neutraliser%20une%20tentative%20d%27injection.md
[src-K37]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2037%20Importer%20une%20instance%20KuneAgi.md
[src-RP-663]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L663
[src-K43]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2043%20Suivre%20un%20groupe%20en%20observateur.md
[src-K48]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2048%20Organiser%20un%20%C3%A9v%C3%A9nement%20de%20discussion.md
[src-K49]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2049%20Suivre%20la%20mise%20en%20%C5%93uvre%20d%27une%20proposition%20adopt%C3%A9e.md
[src-L31-82-114]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2031%20S%C3%A9lectionner%20Proposition%20d%27Action.md?plain=1#L82-L114
[src-K50]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2050%20Consulter%20les%20statistiques%20des%20soutiens.md
