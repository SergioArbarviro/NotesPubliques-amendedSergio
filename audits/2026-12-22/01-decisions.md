# Qu’est-ce qui fait foi au moment de décider ?

[Retour au bilan](README.md) · [Recette par scénario](05-recette.md) · [Calculs reproductibles](cas_limites.py)

La distinction entre **prioriser un problème** et **juger les actions possibles** mérite d’être conservée. Elle permet à une même personne de soutenir le besoin de stationnement et de trouver médiocre la location du garage proposé. La difficulté commence au moment de transformer ces avis révisables en une décision qui engage tout le monde.

<a id="v1"></a>

## V1 · Avec cent membres, le vingtième jeton change-t-il le résultat ?

**Contradiction.** Le glossaire demande strictement plus de 20 % de jetons, au moins 20 % de jugements et une médiane au moins égale à « Bien ». L’analyse et la fiche 31 incluent aussi la borne des jetons et ajoutent la première place parmi les concurrentes. Le glossaire donne trois valeurs numériques, ce qui ne suffit pas à définir le classement. Les 15 % et « Assez bien » de la présentation sont des exemples configurables. [Glossaire, l. 84–87][src-G-84-87] · [Analyse, l. 393][src-A-393] · [31, l. 47–53][src-31-47-53] · [Présentation, l. 466–473][src-P-466-473]

**Expérience.** Cent membres, une seule action en tête, vingt jugements « Bien » et trois cosignataires disponibles. À 19 jetons le vote continue dans les deux lectures. À **20**, la fiche le clôt et le glossaire le laisse ouvert. À 21, les deux autorisent la suite. C’est une différence de règle, indépendamment de la méthode de départage.

| Membres de référence | Minimum selon 31, borne incluse | Minimum selon le glossaire, borne exclue | Jugements au minimum |
| ---: | ---: | ---: | ---: |
| 5 | 1 | 2 | 1 |
| 6 | 2 | 2 | 2 |
| 99 | 20 | 20 | 20 |
| 100 | 20 | 21 | 20 |
| 101 | 21 | 21 | 21 |

Pour une population positive `M`, les deux minima diffèrent exactement quand `M` est divisible par cinq. **Je recommande de retenir la borne inclusive** de 31 et d’écrire `5 × jetons ≥ M` et `5 × jugements distincts ≥ M` pour les paramètres par défaut. Prévoir des fractions exactes pour les autres chartes. Le glossaire dit « total des membres ». Préciser le traitement des membres sans droit de vote et des démissions, ainsi que l’instant du décompte. Passer de 100 à 101 membres pendant un calcul fait passer les deux minima inclusifs de 20 à 21. [40, l. 55–58][src-40-55-58] · [38a, l. 56–58][src-38a-56-58]

**Trois autres décisions modifient le gagnant.**

| Même dossier, deux lectures possibles | Conséquence | Proposition soumise à arbitrage |
| --- | --- | --- |
| 100 membres, 21 jetons. A reçoit 19 « Excellent », B reçoit 20 « Bien ». | Classer toutes les actions avant le quorum, comme le suggère 31, laisse le vote ouvert. Filtrer d’abord donne B. Une action sans aucun jugement n’a même pas de médiane. | Écrire l’ordre des opérations et la place d’une action sans note. Pour un premier essai, classer les seules actions au quorum et annoncer explicitement ce choix, qui modifie la lecture littérale de 31. |
| Une action reçoit 10 « Assez bien » et 10 « Bien ». | Les deux positions centrales encadrent le seuil. Choisir la 10ᵉ ou la 11ᵉ mention dans l’ordre croissant change l’éligibilité. | Fixer l’ordre des mentions, le rang médian et l’algorithme de départage par référence précise et jeux d’essai, y compris pour des effectifs différents. |
| A et B ont chacune 20 « Bien » et exactement le même profil. | La première place peut être partagée. Aucune priorité entre identifiants n’est donnée. | Maintenir le vote ouvert en cas d’égalité intégrale, avec échéance de réexamen fixée par la charte. Ne jamais départager par heure de synchronisation. |

La fiche 20 renvoie à un algorithme publié et la présentation cite Balinski et Laraki. Il faut relier cette référence aux entrées effectivement recueillies. En 19, chacun juge toutes les versions. En 30b, chacun juge séparément l’action de son choix. Une absence de jugement sur B n’est pas une mention « À rejeter ». [Glossaire, l. 125–132][src-G-125-132] · [19, l. 51–58][src-19-51-58] · [20, l. 52–55][src-20-52-55] · [30b, l. 49–56][src-30b-49-56] · [Présentation, l. 600][src-P-600] · [Présentation, l. 727][src-P-727]

<a id="v2"></a>

## V2 · Le vote peut être gelé sans sélection enregistrée

**Progrès du 21 décembre.** La fiche 31 sépare le gel des jugements de l’enregistrement et demande trois cosignatures par défaut. Le glossaire reprend ce nombre. Le résumé général passe directement du constat à l’enregistrement et à la restitution. Avec seulement deux signatures, l’application qui suit la fiche a figé le vote et attend. Le texte ne donne ni délai de reprise ni issue si les signatures manquent. [31, l. 51–56][src-31-51-56] · [Glossaire, l. 83–87][src-G-83-87] · [Analyse, l. 393][src-A-393]

**Deux forges isolées.** Partir de 100 membres et 21 jetons sur un seul problème. Vingt personnes d’un côté attribuent toutes « Bien » à A et « Assez bien » à B. Vingt autres font l’inverse sur l’autre copie. Chaque copie connaît vingt jugements par action. Trois membres différents sur chaque copie peuvent confirmer des calculs locaux opposés. Après réunion, les profils sont identiques. Deux groupes de trois cosignataires peuvent être disjoints. Leur nombre seul ne détermine pas quelle liste d’actes fait foi.

**Décision à prendre.** Une sélection est-elle unique par problème, par version ou par période ? Définir aussi qui peut inscrire une nouvelle concurrente et jusqu’à quand. Une première action peut atteindre le seuil avant qu’une seconde, encore en contrôle de conformité, ne devienne visible. L’ouverture permanente d’un vote n’assure aucune période commune de comparaison.

**Séquence proposée pour l’essai**, sous l’hypothèse d’une seule sélection par problème et par période.

1. **Ouvert.** Les compteurs locaux sont provisoires. Fixer la date d’admission des concurrentes et l’instant de référence des droits.
2. **Constat proposé.** Produire un dossier commun avec le problème, la période, la charte, les versions des actions, la population, les jetons, la dernière révision admise de chaque jugement et les motifs des exclusions. Si deux dossiers sont en concurrence, signaler le conflit et suspendre les effets.
3. **Gel reconnu.** Lier la clôture à un dossier unique selon la procédure de réception et de recours [A1 et A2](04-architecture.md#a1). Rendre explicite le sort des retraits et jugements intervenus pendant la vérification. Un simple calcul local n’engage personne.
4. **Validation.** Recueillir le nombre requis de signatures distinctes sur le même résultat et le même dossier. Publier le délai, les conditions d’abandon et le retour à l’état ouvert si le dossier expire. Attendre la fin de la période de contestation avant tout engagement extérieur.
5. **Sélection enregistrée.** Inscrire une décision unique. Rattacher à son identifiant la restitution de chaque affectation encore concernée, les notifications et l’appel à l’équipe. Après interruption, reprendre les effets manquants sans les répéter.
6. **Équipe ou archive.** Conserver la liste des participants à la date de publication. À sept jours par défaut, trancher l’égalité exacte à l’échéance et le cas d’une acceptation reçue en même temps qu’une demande d’archivage. La désélection n’effectue aucune deuxième restitution. Dire si les concurrentes restent ouvertes et comment le problème redevient priorisable. [Glossaire, l. 90][src-G-90] · [31, l. 53–56][src-31-53-56]

La mise en œuvre de l’action a lieu hors de reteKuneAgi. L’essai s’arrête à l’état de l’équipe, à la restitution et à l’archivage éventuel. Le financement effectif n’entre pas dans la recette. [31, l. 54–56][src-31-54-56] · [Présentation, l. 475–477][src-P-475-477]

<a id="v3"></a>

## V3 · Un jeton par problème et un jugement par personne

La nouvelle fiche règle deux questions importantes. Le retrait peut rester sans nouvelle allocation, et le vérificateur doit refuser un deuxième jeton du même membre sur le même problème. Le plafond de sept est celui de la charte d’exemple. Une modification de charte peut le porter à neuf. [30a, l. 49–61][src-30a-49-61] · [Analyse, l. 181][src-A-181] · [01a, l. 54][src-01a-54]

| Cas à départager | Risque métier | Condition de réussite proposée |
| --- | --- | --- |
| Le retrait arrive après la nouvelle affectation du même jeton. Deux copies affectent le jeton libre à P et Q. | Rejeter définitivement le premier fichier ou accepter la première arrivée donne des soldes différents selon l’ordre. | Relier la nouvelle affectation à l’état précédent de ce jeton numéroté. Garder une dépendance absente en attente. En cas de conflit, un arbitrage commun précède le comptage. Un retrait isolé reste valable. |
| Le jeton a été restitué puis alloué à Q. La restitution de P est rejouée. | Q perdrait un jeton déjà réutilisé. | La restitution désigne l’affectation à P, une seule fois. Rejouer la même décision ne touche pas Q. |
| Driss remplace « Passable » par « Bien ». Son compte et le document n’ont pas encore la même version. | Deux notes possibles ou deux unités au quorum. | Une seule suite d’actes par membre, action et version. Reconstruire les deux vues depuis cette suite. Identifier explicitement le jugement remplacé. [30b, l. 52–56][src-30b-52-56] |
| Une action répond à P et Q. Elle gagne pour P, mais Q est sous le seuil. | Geler l’action globalement priverait Q d’un choix. Restituer tous les jetons de Q anticiperait une décision. | Définir le périmètre des jugements et la portée du résultat. Pour l’essai, distinguer les décisions par couple problème et action et ne restituer que les jetons de P. Faire trancher la prise en charge commune de l’action. [14a, l. 54][src-14a-54] · [Présentation, l. 284][src-P-284] · [31, l. 53][src-31-53] |

Une charte réduisant le nombre de jetons doit aussi traiter les affectations déjà effectuées. Une nouvelle règle ne doit pas rendre inexplicable le résultat d’un ancien dépouillement.

<a id="v4"></a>

## V4 · Produire la version que le groupe a réellement votée

Les empreintes de départ, le texte original parmi les candidats, le bulletin complet remplaçable et les deux cosignatures d’intégration forment une base vérifiable. La fiche 20 prévoit explicitement l’absence de jugement et l’absence de quorum de participation. Il reste à décrire les transitions qui en résultent. [18, l. 51–53][src-18-51-53] · [19, l. 51–59][src-19-51-59] · [20, l. 52–58][src-20-52-58]

| Entrée de recette | Résultat requis ou à décider |
| --- | --- |
| Le texte initial est seul en tête. | Le conserver et rejeter les amendements concurrents. Produire un résultat justifié sans créer un faux amendement gagnant. |
| Aucun bulletin pour un scrutin ouvert. | Conserver l’original, comme en 20. Définir le constat de clôture et sa validation quand aucune mention médiane n’existe. |
| Aucun amendement déposé. | 19 suppose des amendements, 21 suppose un dépouillement. Prévoir le passage direct à la version inchangée et au vote de publication. |
| Un seul bulletin valide, puis une seule cosignature. | L’absence de quorum permet le calcul. Une seule signature ne permet pas la fusion avec les valeurs par défaut. Spécifier le délai et la nouvelle tentative. |
| X modifie les sections 1 et 2, Y uniquement le même passage de 1, Z uniquement le même passage de 2. | Dire si Y et Z peuvent être combinés contre X. Préserver l’intention indivisible de X et ne jamais appliquer une moitié rejetée. Tester aussi deux insertions au même emplacement et une suppression de section. |
| Deux amendements non concurrents gagnent séparément mais leurs montants sont incompatibles. | Montrer le texte complet résultant au vote de publication. Le groupe peut choisir de continuer. Un vote supplémentaire n’est pas acquis. [Analyse, l. 433][src-A-433] |

Le passage de 20 à 21 exige une version figée. Si les trois questions de 21 sont ouvertes ensemble, prédéfinir la politique d’absence de voix pour les durées, le cas d’égalité parfaite entre deux couples de durées et la visibilité des votes intermédiaires. Le texte tranche déjà l’égalité en faveur de la poursuite et du mode avec amendements. Publier simultanément les résultats ne suffit pas à retarder la lecture de bulletins déjà diffusés. [21, l. 51–62][src-21-51-62]

<a id="v5"></a>

## V5 · Scrutin de charte, preuve et contestation

**Les régimes de visibilité diffèrent.** La charte est votée par engagement puis révélation. Les votes de groupe sont nominatifs sous pseudonyme. Les jugements de 30b sont consultables par les membres dès leur dépôt. La généralisation du vote scellé dans la présentation contredit ce dernier cas. Un vote révélé est attribuable après clôture. Le secret durable reste explicitement hors périmètre. [05, l. 45–52][src-05-45-52] · [19, l. 58][src-19-58] · [30b, l. 53–56][src-30b-53-56] · [Présentation, l. 430][src-P-430] · [Présentation, l. 604–608][src-P-604-608] · [Analyse, l. 504][src-A-504]

**Essai de charte.** Avec un quorum configuré à 20, vingt engagements et dix-neuf révélations valides, le vingtième bulletin est nul. Le quorum est-il atteint ? La fiche 05 ne fixe ni le dénominateur à cette étape, ni le délai de révélation, ni la règle qui fait gagner une modification seule. Sa référence à 20 concerne un vote d’amendements avec deux cosignatures par défaut et sans quorum. Définir séparément la procédure de charte, sa date d’effet et les règles qui ne peuvent changer sur place, dont le passage du léger au robuste. [05, l. 41–52][src-05-41-52] · [03b, l. 98][src-03b-98] · [Glossaire, l. 83–87][src-G-83-87]

**Recours.** Le texte de présentation permet à un jury d’annuler un scrutin contesté. La fiche 20 exclut ce qui manque à la liste de clôture. Le tiers de 51 vérifie la liste publiée. Ces deux vérifications ne prouvent pas que la liste soit complète. [Présentation, l. 602][src-P-602] · [Glossaire, l. 141][src-G-141] · [20, l. 52][src-20-52] · [51, l. 44–51][src-51-44-51]

Proposer au membre une preuve de réception identifiant le scrutin, l’acte reçu et sa révision. Donner le délai de réclamation, l’autorité de saisine, la composition du jury sans conflits d’intérêts, les pièces admises, le statut provisoire des effets et la décision motivée. Rejouer le cas d’un bulletin omis avec reçu, puis sans reçu, et une annulation après publication. Conserver l’ancienne décision comme annulée et indiquer les actes à reprendre, y compris les restitutions déjà faites. Aucun jury des signalements de 28 ne reçoit automatiquement ce mandat.

[src-G-84-87]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L84-L87
[src-A-393]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L393
[src-31-47-53]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31-s%C3%A9lectionner-une-proposition-d-action.md?plain=1#L47-L53
[src-P-466-473]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L466-L473
[src-40-55-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-40-suspendre-et-r%C3%A9tablir-les-droits-d-un-membre.md?plain=1#L55-L58
[src-38a-56-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38a-quitter-la-communaut%C3%A9.md?plain=1#L56-L58
[src-G-125-132]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L125-L132
[src-19-51-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-19-voter-les-amendements-au-jugement-majoritaire.md?plain=1#L51-L58
[src-20-52-55]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-20-d%C3%A9pouiller-le-scrutin-de-jugement-majoritaire-et-produire-la-nouvelle-version.md?plain=1#L52-L55
[src-30b-49-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30b-porter-un-jugement-sur-une-proposition-d-action.md?plain=1#L49-L56
[src-P-600]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L600
[src-P-727]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L727
[src-31-51-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31-s%C3%A9lectionner-une-proposition-d-action.md?plain=1#L51-L56
[src-G-83-87]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L83-L87
[src-G-90]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L90
[src-31-53-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31-s%C3%A9lectionner-une-proposition-d-action.md?plain=1#L53-L56
[src-31-54-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31-s%C3%A9lectionner-une-proposition-d-action.md?plain=1#L54-L56
[src-P-475-477]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L475-L477
[src-30a-49-61]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30a-prioriser-un-probl%C3%A8me.md?plain=1#L49-L61
[src-A-181]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L181
[src-01a-54]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-01a-fonder-une-communaut%C3%A9-%C3%A0-partir-de-rien.md?plain=1#L54
[src-30b-52-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30b-porter-un-jugement-sur-une-proposition-d-action.md?plain=1#L52-L56
[src-14a-54]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-14a-cr%C3%A9er-la-premi%C3%A8re-version-d-un-probl%C3%A8me-ou-d-une-proposition-d-action.md?plain=1#L54
[src-P-284]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L284
[src-31-53]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31-s%C3%A9lectionner-une-proposition-d-action.md?plain=1#L53
[src-18-51-53]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2018%20Pr%C3%A9parer%20et%20soumettre%20un%20amendement.md?plain=1#L51-L53
[src-19-51-59]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-19-voter-les-amendements-au-jugement-majoritaire.md?plain=1#L51-L59
[src-20-52-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-20-d%C3%A9pouiller-le-scrutin-de-jugement-majoritaire-et-produire-la-nouvelle-version.md?plain=1#L52-L58
[src-A-433]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L433
[src-21-51-62]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-21-clore-l-it%C3%A9ration-publier-ou-continuer.md?plain=1#L51-L62
[src-05-45-52]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2005%20Modifier%20la%20charte%20par%20un%20scrutin%20scell%C3%A9.md?plain=1#L45-L52
[src-19-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-19-voter-les-amendements-au-jugement-majoritaire.md?plain=1#L58
[src-30b-53-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30b-porter-un-jugement-sur-une-proposition-d-action.md?plain=1#L53-L56
[src-P-430]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L430
[src-P-604-608]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L604-L608
[src-A-504]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L504
[src-05-41-52]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2005%20Modifier%20la%20charte%20par%20un%20scrutin%20scell%C3%A9.md?plain=1#L41-L52
[src-03b-98]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L98
[src-P-602]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L602
[src-G-141]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L141
[src-20-52]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-20-d%C3%A9pouiller-le-scrutin-de-jugement-majoritaire-et-produire-la-nouvelle-version.md?plain=1#L52
[src-51-44-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2051%20Faire%20v%C3%A9rifier%20un%20scrutin%20par%20un%20tiers.md?plain=1#L44-L51
