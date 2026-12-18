# Architecture distribuée, gouvernance et contrôle des preuves

[Audit du 16 décembre](README.md) · [Suivi du 18 décembre](07-sources-et-controles.md#suivi) · [Sources](07-sources-et-controles.md) · [Recette](06-recette.md)

Kunereti donne au membre la capacité de refaire les contrôles après une fusion forcée. C’est une propriété à préserver dans les deux projets. L’adaptation introduit des actes dont la validité dépend de plusieurs dépôts ou de plusieurs moments. Un contrôle fichier par fichier ne suffit plus à décider si ces actes peuvent tous avoir effet ensemble.

<a id="a1"></a>

## A1 · P0 · Distinguer proposition locale et décision commune

[RP, l. 515–524][src-RP-515-524] promet des écritures sans collision et [RP, l. 586][src-RP-586] un traitement rejouable. Un fichier par opération évite certaines collisions textuelles. Il ne tranche pas deux demandes concurrentes pour la douzième place, deux emplois d’un jeton ou deux clôtures sur des listes différentes. L’enjeu est la cohérence du résultat métier.

### Répartition des responsabilités proposée

| Objet | Référence faisant foi | Données dérivées et contrôle |
| --- | --- | --- |
| Communauté, charte, rôles, clés et révocations | Historique des décisions de communauté | Fiche de membre reconstruite à une révision donnée. La rotation ne crée pas une nouvelle personne. |
| Groupe et places | Enregistrement commun de participation, avec preuve de décision du groupe si requise | Liste du groupe et compteur par membre. Vérifier les plafonds locaux et globaux au même instant. |
| Texte et amendements | Dépôt du groupe | Index communautaire avec empreinte de la révision admise et preuve de 47. Ne pas maintenir deux textes modifiables concurrents. |
| Scrutin de groupe | Dépôt du groupe et version des règles de communauté référencée | Électorat, bulletins valides, exclusions motivées, résultat co-signé. La preuve reste vérifiable après une sortie. |
| Jetons, jugements, sélection | Actes signés de communauté | Compteurs, pages des actions et comptes personnels sont recalculés. L’acte de sélection contient les restitutions. |
| Candidature, justificatifs et messages sensibles | Espace d’instruction à accès limité et durée bornée | Seules les preuves strictement nécessaires sont partagées. Voir [I2 à I5](02-identites-et-annuaire.md). |
| Préférences, brouillons, contacts et notifications | Appareils autorisés | Ces données locales sont des exceptions explicites au principe « aucun état hors des dépôts ». Prévoir sauvegarde et reconstitution. |

### Contrat minimal pour les actes

Tout acte porte un identifiant unique, le domaine de signature, la communauté et le dépôt, l’objet et sa version antérieure, l’auteur et la version de sa clé, la charte et la règle utilisées, le contenu exact ou son empreinte et les preuves requises. Spécifier les octets signés, le traitement des fins de ligne et des caractères Unicode, les champs exclus du calcul et le rejet des clés YAML dupliquées. Un équipement ne doit jamais pouvoir donner un autre sens au même document signé.

| Étape | Comportement attendu |
| --- | --- |
| Proposer | Créer un acte local, le signer et afficher « en attente ». Un changement d’adresse de forge ne change pas l’identité de l’acte. |
| Recevoir | Vérifier le format et la signature dans le bon contexte, le rôle à la révision considérée, les dépendances et la règle. Une dépendance manquante impose une attente explicite. |
| Décider | Évaluer les préconditions sur un état commun identifié. Une décision cite son prédécesseur et toutes les entrées retenues. Les signataires recalculent avant de signer. |
| Répliquer | Renvoyer le même acte ne produit aucun effet supplémentaire. Les compteurs et états affichés sont reconstruits depuis les décisions validées. |
| Réconcilier | Isoler une divergence sur la même ressource. Conserver les deux preuves, présenter le dernier état commun vérifié et appliquer la procédure de résolution avant tout effet irréversible. |

**Choix de pilote.** Employer une suite unique de décisions par communauté, avec une référence publique à la dernière décision acceptée et des miroirs de lecture. Proposer pour les décisions sensibles un collège préalablement désigné de trois personnes, dont deux doivent signer exactement le même successeur, chacune conservant un registre des décisions déjà signées. Une personne qui a déjà signé un successeur refuse un autre successeur du même état. En cas d’indisponibilité, les brouillons, échanges et propositions continuent, les engagements attendent.

**Limite.** Ce mécanisme d’essai suppose que les cosignataires respectent cette interdiction. Deux sur trois n’empêche pas deux décisions si la personne commune aux deux paires signe deux versions incompatibles. Tester ce cas, suspendre les effets et prévoir remplacement ou arbitrage par la communauté. Ce choix n’est ni une démonstration de consensus distribué ni une solution définitive. Si la résistance à des signataires malveillants est requise, définir le modèle de menace et faire valider un protocole éprouvé avant tout engagement réel.

Pour une opération impliquant deux dépôts, conserver un identifiant commun et des étapes observables, par exemple « résultat de groupe validé », « publication enregistrée par la communauté », « index du groupe actualisé ». Une interruption entre deux étapes se répare par reprise. Une publication n’est sélectionnable qu’après enregistrement communautaire. Une simple ligne ajoutée au fichier du groupe ne la rend jamais sélectionnable.

<a id="a2"></a>

## A2 · P0 · Horodatage, remise et clôture sont trois faits distincts

[RA, l. 50–55][src-RA-50-55] étudie un service de temps central. [RP, l. 598–602][src-RP-598-602] et [KC, l. 356–362][src-KC-356-362] utilisent une clôture signée. [K32, l. 44–51][src-K32-44-51] accepte un bulletin hors ligne à condition qu’il arrive avant la clôture. Un horodatage au sens de la [RFC 3161, sections 1 et 2](https://www.rfc-editor.org/rfc/rfc3161.html#section-1) atteste l’existence d’une donnée à une date donnée. Il faut encore préciser **qui reçoit l’acte** et **quelle liste ferme la consultation**.

Exemple à discuter avec les membres. Le vote de Bob est signé et horodaté à 11 h 59. L’urne convenue le reçoit à 12 h 01 pour une échéance à midi. Le texte a existé à temps, mais la remise est tardive. À l’inverse, un acte remis à temps et absent du résultat doit être contestable.

1. Déclarer avant ouverture la référence temporelle, la précision, le fuseau, les points de réception habilités, le délai de rapprochement et le traitement des interruptions. Utiliser des intervalles ouverts à droite, par exemple de 9 h inclus à 12 h exclu, pour les votes à échéance.
2. Délivrer un reçu signé qui engage le point de réception sur l’identifiant du scrutin, l’empreinte de l’acte, la révision et l’instant de remise. Les appareils distinguent « préparé », « transmis », « reçu », « retenu » et « écarté avec motif ».
3. Réunir les reçus de tous les points autorisés avant de figer les listes admise et écartée. En cas de partition non résolue, afficher « clôture en attente ». Les absences de données ne valent ni silence favorable ni absence d’avis.
4. Signer le périmètre de la clôture et ouvrir le recours de 34. En cas d’annulation, créer un nouveau scrutin lié au précédent, conserver les preuves et lever les effets provisoires selon des règles publiées à l’avance.
5. Pour les consultations scellées de 05, prévoir aussi la date limite de révélation et le calcul du quorum sur bulletins valides révélés. Publier le nombre d’engagements non révélés. [K05, l. 45–52][src-K05-45-52] considère un bulletin non révélé comme nul. Le scellement retarde la divulgation. Ne pas annoncer un scrutin secret.

**Arbitrage conseillé.** Pour un premier essai, adopter une référence temporelle convenue avec une règle de panne explicite. En cas d’indisponibilité, geler les expirations sensibles, puis publier la reprise et la prolongation communes. Pour une communauté refusant toute référence de temps, proposer des passages de phase signés et des quotas par période décidée collectivement. Cette variante change le sens de « dix jours » ou « six mois ». Elle demande une charte distincte. Un signalement manuel ne suffit pas à prouver une durée.

| Échéance | À fixer dans la charte |
| --- | --- |
| 03a, 03b et 04b | Mesure locale des reprises de saisie, délai de vérification, point de départ des 60 jours et effet d’un échec ou d’une erreur de frappe |
| 03c, 38b et 52 | Date de la consigne initiale, relance et remplacement, durée de validité d’une alerte de reprise |
| 14a et 28 | Fenêtre glissante de sept jours par membre et type de quota. Une nouvelle synchronisation ne redémarre jamais une fenêtre. |
| 19, 20, 21, 41, 44 et 47 | Départ au bon état, clôture, réception, relance, durée de recours, cas sans jury admissible |
| 30b et 31 | Instant du constat commun, contestation, date de sélection définitive puis délai de constitution de l’équipe |
| 38a, 40, 45, 46a et 46b | Date effective d’une démission, fin de quarantaine, validité d’une cotisation, âge des notes et dernier événement pertinent |

<a id="a3"></a>

## A3 · P0 · Gouverner les règles et leurs exécutants

**05 et 06.** Réintroduire l’élection et la révocation de [K06, l. 43–50][src-K06-43-50] pour les autorités, la trésorerie et la médiation. Le comité qui décidait du sort des propositions a perdu cette fonction dans 31. Éviter de la lui restituer par inadvertance. [RP, l. 590–593][src-RP-590-593] et [RA, l. 484][src-RA-484] évoquent encore ce comité. Décrire le mandat, les conflits d’intérêts, la vacance du dernier titulaire, les clés perdues, les suppléants et l’habilitation limitée de l’application de paiement.

Un changement de charte se vote selon l’ancienne règle, sur une révision précise. Définir son entrée en vigueur et ses migrations. Passer de sept à neuf jetons attribue deux nouveaux emplacements une seule fois. La réduction inverse exige un délai de réaffectation. Un changement de quorum ne modifie pas un scrutin déjà ouvert. Le passage léger → robuste est réservé à 01b dans la version étudiée. Interdire un contournement par modification de charte en 05.

**Tirages.** [KC, l. 455][src-KC-455] et [R03b, l. 62][src-R03b-62] proposent un rang déterministe. Figer la liste admissible et les exclusions avant que la graine soit connue. Lier cette dernière au dossier, à la mission et au tour. Définir l’ordre en cas d’égalité, le remplacement sans répétition et la procédure si le vivier est insuffisant. Produire une preuve rejouable. Un tirage répété à volonté jusqu’à un résultat souhaité invaliderait l’objectif.

**32 et 33.** [K33, l. 44–51][src-K33-44-51] prévoit le contrôle sur le poste du membre même si la forge passe outre. Conserver un vérificateur de confiance dont la version et l’empreinte sont approuvées séparément. Distinguer sa copie distribuée, son manifeste et la décision autorisant sa mise à jour. Ne jamais exécuter automatiquement un programme reçu dans un lot. Vérifier chaque dépendance des lots hors ligne, isoler les actes invalides et afficher les motifs. Une version incompatible maintient le lecteur sur le dernier état vérifié.

<a id="a4"></a>

## A4 · P0 · Le périmètre de lecture fait partie du protocole

[RA, l. 187][src-RA-187] ouvre une lecture dans un seul sens. [K07, l. 44–50][src-K07-44-50] décrit des liens réciproques. Un lien de catalogue localise un dépôt et ne suffit pas à définir qui peut en lire chaque partie. Conserver la possibilité d’une ouverture unilatérale, signée après le vote, limitée aux publications autorisées. La révocation ferme les accès futurs. Les copies déjà transmises ne peuvent être rappelées.

| Destinataire | Accès proposé | Contrôle d’acceptation |
| --- | --- | --- |
| Visiteur ou candidat | Notice publique, charte et ses propres échanges autorisés | Aucun fichier brut des membres ou de la messagerie commune dans la copie reçue |
| Membre | Contenus de communauté et groupes que la charte lui ouvre | La signature d’une fiche ne lui confère aucun rôle supplémentaire |
| Communauté liée | Export des seules révisions publiées dont la lecture est accordée | Aucun accès aux dossiers d’admission, fils réservés, messages et préférences. Ni jeton ni vote. |
| Tiers de 51 | Dossier de vérification du scrutin concerné | Peut vérifier la règle et le résultat dans le périmètre annoncé, sans cloner la base des membres |
| Agent | Données nécessaires à sa mission et espace de sortie dédié | Impossible de modifier le texte faisant foi, un rôle, un bulletin ou une décision de masquage |

**51.** La journaliste de [RA, l. 413][src-RA-413] copie un dépôt présumé public et ne doit apprendre aucune identité. [K39, l. 48][src-K39-48] permet au contraire d’afficher un nom durablement, et le mode robuste ajoute empreintes et attestations. Fournir un paquet d’audit distinct contenant règle, version du vérificateur, clés ou attestations de droit nécessaires, liste de référence autorisée, engagements, bulletins vérifiables, clôture, motifs d’exclusion, résultat et co-signatures. Ne pas y inclure l’annuaire, les coordonnées, le profil complet, les empreintes civiles ou les justificatifs. Expliquer quels liens entre pseudonymes restent visibles.

Limiter la conclusion du tiers à ce que les preuves autorisent. Refaire le calcul sur l’électorat fourni ne démontre ni l’unicité des personnes ni la complétude d’un registre non accessible. Si l’électorat ne peut être rendu vérifiable publiquement, distinguer le contrôle par des membres autorisés du contrôle public du calcul. [K51, l. 44–51][src-K51-44-51] formule déjà une partie de cette limite.

<a id="a5"></a>

## A5 · P1 · Continuer sans IA et sans synchronisation intégrale

- La disparition du curateur d’idées ne supprime pas les agents. [RP, l. 616–627][src-RP-616-627] conserve assistant, synthétiseur, traducteur et veilleur. Reprendre 35 et 36 pour ces rôles, avec données traitées comme texte, lectures minimales, sorties dérivées, provenance, remplacement de clé et refus de toute écriture non autorisée. Une décision de droits ou un calcul électoral ne doit jamais dépendre d’une prédiction du modèle.
- Pour chaque dérivé, conserver versions des sources, exécutant, modèle, paramètres pertinents et moment du calcul. Signaler une traduction périmée ou une synthèse contestée. Une seconde génération peut différer. Le contrôle porte sur l’attribution, le périmètre et la fidélité aux sources. Prévoir rédaction manuelle et lecture de la source en cas d’indisponibilité.
- La réplication exhaustive est une limite reconnue par [RP, l. 656–663][src-RP-656-663]. Tester sur un appareil modeste la première copie, la reprise interrompue, la consommation de stockage et l’export hors ligne. Séparer catalogue minimal et contenus à la demande. Avant un vote, télécharger et vérifier toutes les preuves nécessaires ou afficher explicitement qu’elles manquent.
- Afficher en toutes lettres le sens de la décision, la version, qui peut lire le vote, les effets de la signature et l’état de synchronisation. Doubler les barres de couleur de 20 par un tableau des effectifs et médianes, exploitable au clavier et par lecteur d’écran. Tester le rétablissement des clés et la consultation dans deux langues sans manipuler Git à la main.

## Ce qui reste à démontrer

Ces propositions décrivent des règles et des essais possibles. La branche ne fournit ni implémentation du vérificateur rKA, ni protocole de consensus qualifié, ni mécanisme démontré de vote secret ou d’unicité civile. Le choix du protocole de signature complet, le modèle de menace, le régime de protection des données et la performance à grande échelle restent à valider séparément. Aucun engagement réel de ressources ne devrait reposer sur les seuls calculs d’exemple du présent audit.

[src-RP-515-524]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L515-L524
[src-RP-586]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L586
[src-RA-50-55]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L50-L55
[src-RP-598-602]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L598-L602
[src-KC-356-362]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/kunereti.md?plain=1#L356-L362
[src-K32-44-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2032%20Travailler%20hors%20ligne%20et%20%C3%A9changer%20sans%20forge.md?plain=1#L44-L51
[src-K05-45-52]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2005%20Modifier%20la%20charte%20par%20un%20scrutin%20scell%C3%A9.md?plain=1#L45-L52
[src-K06-43-50]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2006%20%C3%89lire%20un%20comit%C3%A9%20ou%20une%20autorit%C3%A9.md?plain=1#L43-L50
[src-RP-590-593]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L590-L593
[src-RA-484]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L484
[src-KC-455]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/kunereti.md?plain=1#L455
[src-R03b-62]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L62
[src-K33-44-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2033%20Refuser%20une%20fusion%20ill%C3%A9gale.md?plain=1#L44-L51
[src-RA-187]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L187
[src-K07-44-50]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2007%20Relier%20deux%20communaut%C3%A9s.md?plain=1#L44-L50
[src-RA-413]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L413
[src-K39-48]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2039%20G%C3%A9rer%20son%20profil.md?plain=1#L48
[src-K51-44-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2051%20Faire%20v%C3%A9rifier%20un%20scrutin%20par%20un%20tiers.md?plain=1#L44-L51
[src-RP-616-627]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L616-L627
[src-RP-656-663]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L656-L663
