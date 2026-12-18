# Du premier amendement à l’action retenue

[Audit du 16 décembre](README.md) · [Suivi du 18 décembre](07-sources-et-controles.md#suivi) · [Repères de lecture et sources](07-sources-et-controles.md) · [Cas de recette](06-recette.md)

La séparation entre la priorité d’un problème et la qualité d’une solution est l’apport essentiel de reteKuneAgi. Il faut pouvoir dire « le stationnement est urgent » et rejeter la location proposée. Préserver ces deux actes distincts, y compris dans l’interface et dans les données exportées.

**Décision à prendre en premier.** Pour un même état des dépôts, tous les membres doivent pouvoir donner la même réponse à trois questions. Quelle version a gagné ? Quelle action engage la communauté ? Quels jetons restent disponibles ? À ce stade plusieurs réponses sont compatibles avec les textes.

<a id="v1"></a>

## V1 · P0 · Le seuil de sélection change selon le document

Lire ensemble [RP, l. 462–473][src-RP-462-473], [RG, l. 75–81][src-RG-75-81], [RA, l. 390–394][src-RA-390-394], [M31, l. 51–56][src-M31-51-56] et [L31, l. 47–80][src-L31-47-80]. Les valeurs d’exemple de la présentation sont paramétrables. L’écart porte aussi sur les opérateurs et sur le **nombre de conditions**.

| Source | Jetons du problème | Classement de l’action | Nombre de jugements | Médiane |
| --- | --- | --- | --- | --- |
| Présentation §5.11 | ≥ 15 % en exemple | Concurrence décrite, hors des deux conditions énumérées | Non précisé | ≥ Assez bien en exemple |
| Glossaire, trois conditions | > 20 % des membres | Non cité dans la liste | ≥ 20 % des membres | ≥ Bien |
| Analyse et fiche courte 31 | Minimum défini par charte | Première | > quorum | ≥ seuil |
| Fiche longue 31 | Minimum défini par charte | Première | > quorum | > seuil, par défaut Bien |

**Contre-exemples.** Supposons 100 membres, une seule action en tête, un seuil de 20 % et une note minimale « Bien ». Les lectures ci-dessous gardent la condition stricte de priorité du glossaire. La colonne glossaire applique uniquement ses trois conditions.

| Jetons | Jugements | Médiane | Glossaire | Analyse et courte | Longue |
| ---: | ---: | --- | --- | --- | --- |
| 21 | 20 | Très bien | Oui | Non | Non |
| 21 | 21 | Bien | Oui | Oui | Non |
| 21 | 21 | Très bien | Oui | Oui | Oui |
| 20 | 21 | Très bien | Non | Non selon cette hypothèse | Non selon cette hypothèse |

Avec vingt jetons exactement, configurer un « minimum de 20 » inclusif donnerait encore une autre réponse. La désignation d’une équipe et la libération des jetons dépendent de ces choix.

### Proposition de rédaction pour 31, à faire voter

> Pour une décision sur un Problème publié, le vérificateur utilise un seul état commun signé. Il compte N membres de la communauté, J porteurs distincts d’un jeton sur ce problème et, pour chaque action, Q jugements valides de membres distincts. Pour les valeurs par défaut, il faut N positif, 5 × J > N et 5 × Q ≥ N. Les actions qui atteignent le quorum sont classées sur leurs jugements valides selon la méthode publiée dans la charte. Une action est sélectionnable si elle est seule en tête après départage et si sa mention médiane atteint au moins « Bien ». À égalité persistante, la décision reste ouverte. Aucune restitution n’a lieu avant validation collective du résultat.

Cette proposition conserve les bornes du glossaire et ajoute le classement de 31. Elle **filtre le quorum avant classement**. Une action notée « Excellent » par une seule personne ne peut ainsi bloquer une concurrente correctement évaluée. C’est un choix à valider, car [L31, l. 53–56][src-L31-53-56] peut aussi se lire « classer tout le monde, puis contrôler le premier ». Pour 7 membres, il faut 2 porteurs et 2 jugements. Pour 5 membres, il faut 2 porteurs et **1 seul jugement**. Si cette dernière conséquence est jugée excessive, ajouter explicitement un plancher de participation à la charte et tester les communautés plus petites que ce plancher.

Conserver N comme le nombre de membres non sortis de la communauté à l’état retenu, y compris les inactifs, conformément à [RA, l. 434][src-RA-434]. Compter séparément les votants habilités. Afficher « seuil inaccessible » si les droits suspendus rendent le quorum impossible. Consigner ce cas pour une révision de charte, sans baisser le seuil pendant une décision.

<a id="v2"></a>

## V2 · P0 · La première copie qui franchit le seuil ne peut pas décider pour les autres

En [L30b, l. 63–75][src-L30b-63-75], le jugement est modifiable et enregistré à deux endroits. En [L31, l. 47–72][src-L31-47-72], un constat périodique ou manuel ferme le vote d’une action. À cet instant, seule la liste de ses jugements est explicitement figée. Or une priorité, le nombre de membres, les concurrents et leurs notes peuvent changer séparément.

**Parcours vérifié sur papier.** Les deux forges voient 21 jetons sur un problème de 100 membres. La première voit A en tête. La seconde reçoit de nouveaux jugements qui mettent B en tête avant d’apprendre la clôture de A. Chacune peut produire son propre constat. Une fois les jetons rendus, les réunir par fusion de fichiers ne désigne aucun gagnant légitime.

**Spécification proposée.**

1. Un membre ou une tâche propose un constat sur un état identifié. Cet acte gèle le problème et la **liste de toutes ses actions concurrentes**, leurs révisions publiées, la version de charte, la liste des membres, les droits, les affectations et les jugements retenus. Invalider un constat dont le parent a changé avant validation.
2. Afficher les entrées retenues et ménager une période de vérification. Publier la règle d’admission des actes reçus en retard. Une observation locale n’engage aucune ressource.
3. Recalculer le classement et la liste des exclusions avec motifs. Les signataires habilités certifient exactement le même état, y compris les restitutions. Deux constats concurrents maintiennent le dossier en attente de résolution. [Procédure commune](05-architecture-et-confiance.md).
4. Une seule décision validée par problème et par tour produit une sélection, libère une fois les jetons concernés, clôt ce tour pour toutes les concurrentes et ouvre l’appel à l’équipe. Garder les concurrentes consultables et rouvrables par une décision explicite. Une resynchronisation ne déclenche aucun deuxième effet.

Le jugement permanent est compatible avec cette proposition jusqu’au constat. Elle introduit une pause explicite entre constat et engagement. Si l’on souhaite un vote vraiment scellé, il faut des périodes d’engagement et de révélation, avec un autre déclencheur de clôture.

### Rattachements multiples et équipe

[RP, l. 284][src-RP-284] permet plusieurs problèmes par action, jusqu’à cinq en exemple. [L31, l. 34–41][src-L31-34-41] et [L31, l. 78–108][src-L31-78-108] raisonnent au singulier. Une victoire pour P1 ne dit rien du rang pour P2, des jetons à rendre sur P2, ni du risque de financer deux fois la même équipe.

- Pour le pilote, choisir **un problème décisionnaire par action** et autoriser des liens documentaires secondaires. Seuls les jetons du premier sont rendus. Si le collectif veut plusieurs rattachements décisionnaires, définir une décision par couple, une règle d’agrégation des mandats et une seule autorisation d’engagement.
- Garder la liste signée des participants à la **publication**. Inviter ceux qui sont encore habilités. Une acceptation signée dans le délai suffit dans le récit actuel. À sept jours sans volontaire, proposer la demande motivée de désélection de la fiche longue avec vérification commune. La variante automatique de [M31, l. 56][src-M31-56] est distincte. Prévoir qui constate si personne ne demande.
- Séparer les branches du diagramme [L31, l. 143–154][src-L31-143-154]. L’équipe accepte **ou** le délai expire sans réponse. Archiver une action désélectionnée sans reprendre les jetons déjà réutilisés. Ne pas promouvoir automatiquement la suivante. L’exécution et ses comptes rendus restent externes, comme prévu en [L31, l. 82–114][src-L31-82-114].

<a id="v3"></a>

## V3 · P0 · Compter un jugement par membre et par action, un jeton par membre et par problème

[M30a, l. 51–59][src-M30a-51-59] impose au plus un jeton du même membre sur un problème. [L30a, l. 77–110][src-L30a-77-110] contrôle propriétaire et disponibilité du jeton, sans réénoncer cette contrainte. Sans elle, une personne dotée de sept jetons peut dépasser à elle seule le seuil de priorité d’une communauté de 30 membres. L’historique est visible par les pairs selon [RA, l. 381][src-RA-381]. En informer avant signature.

- Conserver les actes de retrait et de pose séparés lorsque l’utilisateur veut libérer un jeton. Pour « déplacer », proposer une opération indivisible qui échoue en entier si la cible est devenue inéligible.
- Contrôler simultanément l’existence du jeton dans le budget du membre, l’unicité de son affectation, l’unicité du couple membre–problème et le dernier état référencé. Si deux appareils utilisent le même état antérieur, signaler le conflit. Aucune priorité supplémentaire avant résolution.
- Un jugement actif par membre et par révision d’action. Le compte et la page d’action affichent deux vues du même acte signé. Compter par identifiant stable de membre, y compris après changement de clé. Une nouvelle révision ne reprend pas silencieusement les notes de l’ancienne.
- Pour 38a et 40, distinguer les votes clos des préférences en cours. Proposition pour le vote permanent, retirer les jugements actifs d’un démissionnaire, suspendre ceux d’un membre privé du vote et exiger confirmation à son retour. Décider séparément si la priorité est un droit de vote. La démission retire déjà les jetons en [L38a, l. 65–69][src-L38a-65-69].

**Visibilité à trancher.** [RP, l. 430][src-RP-430] annonce le scellement des mentions communautaires. [L30b, l. 69–73][src-L30b-69-73] rend le jugement consultable immédiatement. Proposition pour conserver la sélection permanente, annoncer les jugements de 30b comme publics aux membres, sous pseudonyme, et réserver le scrutin scellé aux consultations à terme, dont 05. Documenter l’influence possible des résultats provisoires et la persistance des préférences. Si cette exposition est refusée, revoir 30b et 31 ensemble.

<a id="v4"></a>

## V4 · P0 · Donner un sens unique aux votes d’amendements

| Étape | Observation et cas qui tranche | Amélioration vérifiable |
| --- | --- | --- |
| 16 et 18, base | [K18, l. 46–53][src-K18-46-53] enregistre les sections et leurs empreintes. [KC, l. 321–322][src-KC-321-322] prévoit un nouveau dépôt signé si la base bouge. | Geler la base et la version de chaque amendement à l’ouverture. Toute réécriture après ouverture impose un nouveau vote sur la version modifiée. |
| 19, conflits | [L19, l. 50–64][src-L19-50-64] groupe les mêmes passages. A modifie X, B modifie X et Y, C modifie Y. Deux votes indépendants peuvent choisir B pour X et C pour Y et briser B. | Calculer les composantes de conflits sur une base commune. Pour chaque composante, soumettre des versions complètes compatibles, dont l’origine et, ici, A+C si cette combinaison est proposée et vérifiée. Borner le nombre de combinaisons par redécoupage avant vote. |
| 19, remplacement | [L19, l. 94–119][src-L19-94-119] exige un bulletin complet et retient le dernier valide. Deux appareils peuvent signer deux remplacements issus du même bulletin. | Chaque remplacement cite son prédécesseur et le scrutin. Les branches concurrentes exigent résolution signée avant clôture. Sans résolution, garder le dernier bulletin commun valide et notifier. |
| 20, participation | [K20, l. 40–41][src-K20-40-41] exige un quorum. [L20, l. 64–87][src-L20-64-87] le supprime et garde l’original sans jugement. Avec un bulletin complet valide sur douze, l’amendement peut donc gagner. | Si l’absence de quorum est voulue, la rendre visible. Zéro bulletin valide conserve l’origine. Un bulletin incomplet est rejeté en entier, une abstention individuelle n’annule pas les autres votes. Distinguer vote et co-signature du calcul. |
| 20, départage | [M20, l. 51–56][src-M20-51-56] invoque un algorithme publié. [KC, l. 350–354][src-KC-350-354] demande encore sa spécification. Deux mentions, « Passable » et « Très bien », encadrent le seuil « Bien ». | Versionner la méthode, l’ordre des sept mentions, la convention de médiane paire, le départage et les égalités parfaites. Inclure les mêmes vecteurs pour 19, la durée de 21 et 31. |
| 20, validité | [L20, l. 97–125][src-L20-97-125] et [L20, l. 170–173][src-L20-170-173] laissent ouvert le nombre de co-signatures. | Fixer dès l’ouverture le seuil, les signataires admissibles, leur suppléance et le sort d’un calcul contesté. À défaut de seuil atteint, aucun passage à `accepted` ni fusion. |
| 21, dernier mot | [K21, l. 47–50][src-K21-47-50] écartait les deux réponses annexes si la publication gagnait. [L21, l. 78–124][src-L21-78-124] conserve durée et mode pour traiter un refus en 47. [RA, l. 433][src-RA-433] écarte un vote supplémentaire sur l’ensemble. | Montrer le texte final et son empreinte avant « publier ou continuer ». Conserver les trois scrutins simultanés. Si conformité refusée, reprendre le mode et la durée déjà votés. |
| 21, silence | La poursuite et le mode amendements gagnent à égalité. La durée sans jugement et l’absence de tous les participants ne sont pas tranchées. | En l’absence de résultat pour la durée, proposer la durée précédente ou celle de première itération. Un cycle vide n’est pas une activité humaine au sens de 46b. |

### Jeu minimal pour deux implémentations indépendantes

Convention **proposée pour la discussion**, à confronter à la méthode de jugement majoritaire que retiendra le collectif. Ordonner du pire au meilleur, prendre la mention de rang ⌈n/2⌉ en comptant à partir de 1, donc la moins bonne des deux centrales pour un effectif pair. Pour un scrutin complet à effectifs égaux, en cas d’égalité retirer une occurrence de la médiane dans chaque liste à égalité, puis recommencer. À égalité intégrale avec l’origine, conserver l’origine. Entre deux changements ex æquo qui dépassent l’origine, rouvrir le choix limité aux premiers et à l’origine. Ne pas transformer une égalité en décision par ordre alphabétique.

| Données de test | Résultat selon la convention proposée |
| --- | --- |
| Aucun bulletin complet | Origine conservée, aucun calcul de médiane vide |
| Passable, Très bien | Passable |
| A reçoit Passable, Bien, Excellent. B reçoit Assez bien, Bien, Très bien. | Médiane Bien pour les deux. Après retrait, B gagne par Assez bien contre Passable. |
| Même distribution complète pour l’origine et le meilleur changement | Origine conservée |
| Un candidat de 31 a trois jugements, l’autre vingt | Les électorats diffèrent. Comparer les médianes après quorum et, à égalité, laisser ouvert tant qu’une règle adaptée aux effectifs différents n’a pas été adoptée. |

Le scénario 31 ne peut donc pas réutiliser 20 à l’identique. En 19, chaque bulletin juge tous les candidats. En 30b, chacun juge séparément les seules actions qu’il choisit. Une autre politique possible serait un tour comparatif commun avec bulletin complet, au prix d’une modification du vote permanent.

<a id="v5"></a>

## V5 · P0 · Un bulletin signé peut manquer à la clôture

[M20, l. 51][src-M20-51] fige la liste reçue. [RP, l. 602][src-RP-602] prévoit un recours et [K34, l. 40–52][src-K34-40-52] décrit même l’annulation. Le catalogue rKA ne reprend pas 34. Réintroduire ce parcours avant d’autoriser une fusion ou la restitution définitive des jetons.

**Critère de sortie.** Un reçu de dépôt absent de la liste provoque une contestation visible et suspend les effets litigieux. Un jury indépendant peut confirmer par décision motivée ou invalider et rouvrir avec un nouvel identifiant. Le vote remplacé, les motifs de rejet et l’ancien résultat restent auditables. La signature du seul votant ne prouve pas quand son bulletin a été remis. Voir [temps et preuves](05-architecture-et-confiance.md).

[src-RP-462-473]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L462-L473
[src-RG-75-81]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L75-L81
[src-RA-390-394]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L390-L394
[src-M31-51-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-31-s%C3%A9lectionner-une-proposition-d-action_MistralVibe.md?plain=1#L51-L56
[src-L31-47-80]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2031%20S%C3%A9lectionner%20Proposition%20d%27Action.md?plain=1#L47-L80
[src-L31-53-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2031%20S%C3%A9lectionner%20Proposition%20d%27Action.md?plain=1#L53-L56
[src-RA-434]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L434
[src-L30b-63-75]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2030b%20Jugement%20sur%20Proposition%20d%27Action.md?plain=1#L63-L75
[src-L31-47-72]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2031%20S%C3%A9lectionner%20Proposition%20d%27Action.md?plain=1#L47-L72
[src-RP-284]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L284
[src-L31-34-41]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2031%20S%C3%A9lectionner%20Proposition%20d%27Action.md?plain=1#L34-L41
[src-L31-78-108]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2031%20S%C3%A9lectionner%20Proposition%20d%27Action.md?plain=1#L78-L108
[src-M31-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-31-s%C3%A9lectionner-une-proposition-d-action_MistralVibe.md?plain=1#L56
[src-L31-143-154]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2031%20S%C3%A9lectionner%20Proposition%20d%27Action.md?plain=1#L143-L154
[src-L31-82-114]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2031%20S%C3%A9lectionner%20Proposition%20d%27Action.md?plain=1#L82-L114
[src-M30a-51-59]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-30a-prioriser-un-probl%C3%A8me_MistralVibe.md?plain=1#L51-L59
[src-L30a-77-110]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2030a%20Prioriser%20Probl%C3%A8me.md?plain=1#L77-L110
[src-RA-381]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L381
[src-L38a-65-69]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2038a%20Quitter%20communaut%C3%A9.md?plain=1#L65-L69
[src-RP-430]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L430
[src-L30b-69-73]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2030b%20Jugement%20sur%20Proposition%20d%27Action.md?plain=1#L69-L73
[src-K18-46-53]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2018%20Pr%C3%A9parer%20et%20soumettre%20un%20amendement.md?plain=1#L46-L53
[src-KC-321-322]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/kunereti.md?plain=1#L321-L322
[src-L19-50-64]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2019%20Vote%20amendements%20Jugement%20Majoritaire.md?plain=1#L50-L64
[src-L19-94-119]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2019%20Vote%20amendements%20Jugement%20Majoritaire.md?plain=1#L94-L119
[src-K20-40-41]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2020%20D%C3%A9pouiller%20le%20scrutin%20et%20produire%20la%20nouvelle%20version.md?plain=1#L40-L41
[src-L20-64-87]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2020%20D%C3%A9pouiller%20Jugement%20Majoritaire.md?plain=1#L64-L87
[src-M20-51-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-20-d%C3%A9pouiller-le-scrutin-de-jugement-majoritaire-et-produire-la-nouvelle-version_MistralVibe.md?plain=1#L51-L56
[src-KC-350-354]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/kunereti.md?plain=1#L350-L354
[src-L20-97-125]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2020%20D%C3%A9pouiller%20Jugement%20Majoritaire.md?plain=1#L97-L125
[src-L20-170-173]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2020%20D%C3%A9pouiller%20Jugement%20Majoritaire.md?plain=1#L170-L173
[src-K21-47-50]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2021%20Clore%20l%27it%C3%A9ration%20%3A%20publier%20ou%20continuer.md?plain=1#L47-L50
[src-L21-78-124]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2021%20Clore%20It%C3%A9ration%20%20Publier%20Poursuivre.md?plain=1#L78-L124
[src-RA-433]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L433
[src-M20-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-20-d%C3%A9pouiller-le-scrutin-de-jugement-majoritaire-et-produire-la-nouvelle-version_MistralVibe.md?plain=1#L51
[src-RP-602]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L602
[src-K34-40-52]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2034%20Contester%20un%20scrutin.md?plain=1#L40-L52
