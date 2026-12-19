# Entrer, voter et retrouver la communauté

[Sommaire](README.md) · [Le cycle des groupes](02-groupes-et-scrutins.md) · [Calculs reproductibles](05-controles.md)

Les décisions ci-dessous concernent le dossier consolidé au commit `3641ec5`. Le niveau P0 indique un point qui peut modifier un droit, une divulgation ou un résultat réel. Le niveau P1 indique un point à traiter avant de généraliser la fonction. Les propositions de rédaction demandent un arbitrage collectif.

<a id="selection"></a>

## P0 · 30a, 30b et 31 · Le cas qui départage encore l’analyse et le glossaire

**Révision du diagnostic du 16.** [Analyse, l. 390–394][src-NCA-390-394] indique maintenant que les jetons et les jugements peuvent atteindre exactement leur seuil. La médiane peut être égale à la mention requise. L’action doit arriver en tête. [Travail 31 (courte), l. 51][src-NTM31-51] suit cette lecture dans le dossier préparatoire. Les deux anciennes variantes de 31 ne constituent plus deux règles applicables en concurrence.

[Glossaire, l. 84–86][src-NCG-84-86] conserve en revanche un seuil strict sur les jetons et énumère trois conditions, sans citer le classement. Il indique « Bien » et 20 % de jugements au minimum. La table historique de [Analyse, l. 476–484][src-NCA-476-484] mentionne encore le choix final du comité. L’identifier comme historique pour éviter une troisième lecture.

Les exemples prennent une population de 100 membres et une charte aux valeurs par défaut. L’action étudiée arrive seule en tête, sauf à la dernière ligne. Les deux verdicts sont des lectures des documents.

| Jetons | Jugements | Médiane | Analyse | Glossaire lu isolément |
| ---: | ---: | --- | --- | --- |
| 19 | 21 | Très bien | Non | Non |
| **20** | **20** | **Bien** | **Oui** | **Non** |
| 21 | 19 | Très bien | Non | Non |
| 21 | 20 | Bien | Oui | Oui |
| 21 | 21 | Assez bien | Non | Non |
| 21 | 21 | Bien, action classée deuxième | Non | Les trois conditions chiffrées sont remplies. Le tableau ne suffit pas à décider. |

**Portée du désaccord.** Avec six membres, les deux textes exigent deux jetons. Avec cinq, l’analyse en accepte un et le glossaire en exige deux. À 20 %, seules les populations multiples de cinq sont touchées par cet écart d’arrondi. Le [calcul sur les effectifs de 1 à 100](05-controles.md#calculs) en identifie vingt. Le choix du nombre de membres à compter reste distinct de l’arrondi.

**Rédaction proposée pour le glossaire, sous réserve d’accord.** Pour une population de référence N strictement positive, un problème atteint le seuil de priorité quand cinq fois son nombre de jetons est supérieur ou égal à N. L’action doit être classée seule première, obtenir au moins un jugement pour cinq membres, arrondi à l’entier supérieur, et atteindre la mention médiane « Bien ». Ces quatre conditions sont vérifiées sur la même version des données. En cas d’égalité pour la première place, suspendre la sélection jusqu’au départage prévu par la charte.

Cette proposition privilégie la nouvelle analyse. Si la communauté retient une priorité strictement supérieure à 20 %, modifier l’analyse et inverser l’attente du cas à vingt jetons. Dans les deux cas, indiquer l’effectif retenu, notamment pour les membres suspendus, la date de référence et le traitement d’une adhésion simultanée.

### Éviter la double attribution

[14a, l. 54][src-NC14a-54] permet à une action de répondre à plusieurs problèmes. [Analyse, l. 378–388][src-NCA-378-388] décrit des jetons numérotés et une note visible dans deux enregistrements. [Analyse, l. 393][src-NCA-393] restitue les jetons du problème qui déclenche la sélection. La nouvelle fiche [23, l. 51–58][src-NC23-51-58] crée un groupe de fusion et conserve les textes d’origine. [Exemple de comptage avec un membre commun](06-fusion-et-admission.md#jetons). Les interactions de ces règles sont encore à écrire.

1. Un même numéro de jeton d’un membre ne soutient qu’un problème à la fois. Préciser en plus si plusieurs numéros d’un membre peuvent viser le même problème. Si le seuil mesure des personnes, compter les soutiens distincts.
2. Une action liée à deux problèmes franchit les deux seuils au même instant. Enregistrer une seule décision pour cette version, la liste des rattachements et les seules restitutions autorisées. La désélection ne doit jamais recréditer les mêmes jetons.
3. Deux copies désignent deux gagnants faute d’avoir reçu les mêmes jugements. Montrer les résultats provisoires. Ne pas engager les ressources avant accord sur la population, les actes admis et leur ordre. Les deux affichages de la note de Driss doivent découler du même jugement.
4. Si deux problèmes fusionnent, préciser la destination des jetons avant l’ouverture du vote de fusion. Tester un membre déjà présent des deux côtés et un rejet de la fusion.

<a id="reprise"></a>

## P0 · 03b, 04b et 27b · Quelle clé permet le premier échange ?

**Correction constatée.** [Analyse, l. 172–176][src-NCA-172-176] rend explicite le contrôle du pseudonyme avant la reprise. La fiche [04b, l. 56–64][src-NC04b-56-64] décrivait déjà ce contrôle. Elle maintient la validité des anciennes clés en cas d’échec et conserve les droits après succès. La nouvelle analyse et la fiche s’accordent mieux sur ce point.

**Étape manquante.** Bob a perdu son appareil et sa phrase de secours. L’étape 5 de 04b lui demande des messages privés avec les vérificateurs. L’étape 7 produit les nouvelles clés. Or [03b, l. 48][src-NC03b-48] suppose des clés déjà créées et [Analyse, l. 357–361][src-NCA-357-361] chiffre pour la candidate et ses vérificateurs. Le chemin par lequel Bob reçoit leur première réponse reste indéterminé.

| Étape proposée | Ce que Bob peut faire | Ce qui reste interdit |
| --- | --- | --- |
| Ouvrir un dossier | Créer des clés temporaires de demande et fournir les éléments nécessaires à l’examen. | Voter, révoquer l’ancien titulaire ou créer un nouveau solde de jetons. |
| Faire vérifier | Échanger dans le seul dossier avec les vérificateurs désignés. Lier chaque avis au dossier, à la communauté et aux clés proposées. | Réutiliser l’avis d’un autre dossier ou substituer de nouvelles clés après examen. |
| En cas d’échec | Fermer le dossier et appliquer le délai prévu par la charte. | Modifier les droits ou les clés de membre existants. |
| En cas de succès | Mettre à jour la même fiche, révoquer l’ancienne clé et activer la nouvelle dans une décision unique. | Dupliquer les adhésions, les votes ou les jetons. |

**Autre frontière à fixer.** Un avis favorable, un défavorable et une abstention n’atteignent pas la majorité favorable de [03b, l. 68][src-NC03b-68]. Les deux échecs cités dans [04b, l. 61][src-NC04b-61] sont une majorité défavorable ou aucun avis. Ajouter explicitement le cas d’égalité. Par défaut, ne changer aucune clé sans approbation positive.

**Données d’identité.** [03b, l. 63][src-NC03b-63] annonce que le triplet ne passe jamais par les dépôts. [Analyse, l. 360][src-NCA-360] décrit un message chiffré contenant ce triplet et déposé dans le dépôt communautaire. L’absence de dépôt et l’absence de contenu en clair sont deux garanties différentes. Choisir l’une des deux promesses. Si aucune copie n’est admise, prévoir un échange temporaire réservé aux vérificateurs et ne conserver que la preuve de la décision. Décrire ce qui subsiste chez les destinataires, même après suppression locale.

<a id="droits"></a>

## P0 · Candidature, démission et suspension

- **Avant admission.** [02, l. 52–57][src-NC02-52-57] place la copie du dépôt avant l’acceptation. [Glossaire, l. 36–41][src-NCG-36-41] y inscrit des données de membre. [51, l. 44–51][src-NC51-44-51] fait aussi copier un dépôt à un tiers. Définir un jeu de données minimal pour chacun, puis tester les copies réelles et l’historique. Une preuve de scrutin ne nécessite pas les pièces d’identité des candidats.
- **Réinscription.** [03b, l. 57–61][src-NC03b-57-61] réunit deux branches, dont l’une autorise la poursuite si le pseudonyme et l’empreinte existent et qu’aucune démission n’est inscrite. [38a, l. 60][src-NC38a-60] autorise le retour au terme de la quarantaine, tandis que 03b demande un délai strictement supérieur pour retrouver l’ancienne fiche. Or [02, l. 57][src-NC02-57] impose l’unicité du pseudonyme et de l’empreinte au dépôt. Choisir explicitement entre nouvelle demande, reprise d’un compte et admission depuis une copie de communauté avant de contrôler l’unicité. À la borne exacte, soumettre une règle unique à la charte. Par exemple, bloquer jusqu’à l’instant de fin exclu et n’autoriser qu’une adhésion active.
- **Mode léger.** [04a, l. 55–58][src-NC04a-55-58] crée un compte neuf sans lien avec les droits de l’ancien. Cette procédure ne permet pas de reconnaître automatiquement l’ancien titulaire. Afficher cette limite et définir l’expiration des droits inactifs avant de présenter un résultat comme un décompte de personnes physiques.
- **Identité affichée.** [Glossaire, l. 95–103][src-NCG-95-103] exclut l’identité civile en clair. [39, l. 48][src-NC39-48] permet de publier volontairement son nom. Clarifier ce qui est interdit, facultatif et visible par un tiers, avant la première synchronisation.

| Événement pendant un scrutin ouvert | Règle lue | Cas à trancher |
| --- | --- | --- |
| Entrée dans le groupe | [15, l. 58][src-NC15-58] reporte la participation au vote suivant. | Deux arrivées sur des copies différentes doivent conduire au même corps électoral. |
| Exclusion du groupe | [44, l. 56–59][src-NC44-56-59] donne le droit de réponse et écarte la personne visée de ce scrutin. | Préciser le sort de ses autres bulletins en cours et la date de prise d’effet du remplacement. |
| Départ du groupe seul | [15, l. 56–57][src-NC15-56-57] prévoit notes et remplacement. | Dire si le bulletin antérieur reste valide et si la personne peut le remplacer après sa sortie. |
| Démission de la communauté | [38a, l. 54–59][src-NC38a-54-59] écarte les bulletins ouverts et conserve les clos. | Conserver la liste d’ouverture et justifier chaque exclusion à la clôture. Un remplaçant ne reçoit pas le vote du sortant. |
| Expiration de cotisation | [40, l. 53–59][src-NC40-53-59] suspend les nouveaux bulletins et les mandats. Le paiement rouvre les scrutins futurs. | Préciser le sort du bulletin déjà reçu. Si une sanction est toujours active, le seul paiement ne devrait pas rétablir le droit. |

<a id="annuaire"></a>

## P0 si l’annuaire est activé · 03c, 38b et 52

Le délai de relance et le remplacement d’un membre qui ne répond pas sont mieux définis. [38b, l. 70–72][src-NC38b-70-72] part de la date d’envoi, distingue réponse et mise à jour effective et exclut des voisins déjà présents lors du tirage de remplacement. Le défaut démontré ci-dessous survient **avant** cette étape, même si tout le monde répond.

[03c, l. 57–58][src-NC03c-57-58] exige des contacts distincts. [38b, l. 56–57][src-NC38b-56-57] et [Analyse, l. 196–207][src-NCA-196-207] substituent les contacts selon leur numéro, sans modifier les autres relations. Dans l’exemple, les lettres indiquent les voisins aval dans l’ordre des deux cases.

| Membre | Avant le départ de A | Raccordement par case | Exemple de réparation avec deux cycles |
| --- | --- | --- | --- |
| A | E, C | Sortie | Sortie |
| B | C, D | C, D | E, C |
| C | A, E | **E, E** | B, D |
| D | B, A | B, C | C, E |
| E | D, B | D, B | D, B |

C joignait A dans sa première case et déjà E dans sa seconde. La substitution de A par E réduit donc les deux contacts à un seul. Le tableau de réparation donne deux cycles complets, B → E → D → C → B et B → C → D → E → B. Il illustre une solution possible, sans prétendre minimiser les changements.

**Contrôle étendu.** En partant des deux cycles inverses à trois membres et en insérant D puis E avec des amonts et des avals distincts, le [programme](05-controles.md#calculs) construit 24 configurations à deux cases. Sur les 120 départs testés, **48 produisent un doublon**. Ce décompte concerne uniquement cette famille de petits graphes, avec ses conventions de numérotation. Il ne prédit aucune fréquence en production.

**Règle proposée.** Vérifier les deux sens, l’absence de lien vers soi, le nombre de voisins distincts et la circulation d’un avis entre toutes les personnes restantes avant de publier l’image suivante. En cas d’échec, recalculer une affectation valide. Si N contacts distincts sont requis, il faut au moins N + 1 membres au total. À défaut, annoncer un fonctionnement dégradé et borner les tentatives.

**Reconstitution.** [03c, l. 49–51][src-NC03c-49-51] et [38b, l. 50][src-NC38b-50] décrivent les clés publiques amont et les adresses aval. [Glossaire, l. 101][src-NCG-101] cite les adresses des deux côtés. [Analyse, l. 419][src-NCA-419] fixe cinq relais, alors que [Glossaire, l. 56–57][src-NCG-56-57] et [Glossaire, l. 41][src-NCG-41] rendent ce nombre paramétrable. Conserver le minimum nécessaire et utiliser la valeur de charte. Vérifier la provenance du nouvel emplacement avec des informations conservées avant la panne. La simple répétition d’un pseudonyme et d’une clé publique ne prouve pas l’origine du message. Gérer les annonces répétées et deux dépôts concurrents avant de reprendre des décisions. Le brouillon [Travail 52 (longue), l. 161][src-NTL52-161] soulève lui-même ce dernier point.

<a id="partage"></a>

## P1 · Liens entre communautés et suivi local

[07, l. 54–60][src-NC07-54-60] fixe un partage unilatéral soumis au vote, une notification externe puis un retrait signé. Diffuser uniquement les textes collectifs autorisés. Préciser comment la communauté voisine retrouve la décision et comment elle vérifie qu’un retrait est plus récent. La fermeture d’un lien ne peut pas faire disparaître une copie déjà remise. Tester le retrait pendant une déconnexion, puis le retour en ligne.

[42, l. 44–55][src-NC42-44-55] limite la recherche à des étiquettes et maintient les requêtes sur le téléphone. [25, l. 44–51][src-NC25-44-51] traite les fichiers nouveaux **ou modifiés**. Un changement d’étiquette sur un texte déjà connu mérite un cas explicite. Rejouer le filtre sur les versions modifiées, après contrôle de l’accès, puis dédupliquer par contenu, version et règle d’abonnement. Un contenu retiré de la lecture ne doit plus alimenter l’index partagé ou les notifications.

[src-NCA-390-394]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L390-L394
[src-NTM31-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Travail%20-%20ne%20pas%20utiliser/Analyse/rka-sc%C3%A9nario-31-s%C3%A9lectionner-une-proposition-d-action_MistralVibe.md?plain=1#L51
[src-NCG-84-86]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L84-L86
[src-NCA-476-484]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L476-L484
[src-NC14a-54]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-14a-cr%C3%A9er-la-premi%C3%A8re-version-d-un-probl%C3%A8me-ou-d-une-proposition-d-action.md?plain=1#L54
[src-NCA-378-388]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L378-L388
[src-NCA-393]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L393
[src-NC23-51-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-23-fusionner-deux-probl%C3%A8mes-concurrents.md?plain=1#L51-L58
[src-NCA-172-176]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L172-L176
[src-NC04b-56-64]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md?plain=1#L56-L64
[src-NC03b-48]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L48
[src-NCA-357-361]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L357-L361
[src-NC03b-68]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L68
[src-NC04b-61]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md?plain=1#L61
[src-NC03b-63]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L63
[src-NCA-360]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L360
[src-NC02-52-57]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-02-rejoindre-une-communaut%C3%A9.md?plain=1#L52-L57
[src-NCG-36-41]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L36-L41
[src-NC51-44-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2051%20Faire%20v%C3%A9rifier%20un%20scrutin%20par%20un%20tiers.md?plain=1#L44-L51
[src-NC03b-57-61]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L57-L61
[src-NC38a-60]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38a-quitter-la-communaut%C3%A9.md?plain=1#L60
[src-NC02-57]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-02-rejoindre-une-communaut%C3%A9.md?plain=1#L57
[src-NC04a-55-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-04a-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-l%C3%A9ger.md?plain=1#L55-L58
[src-NCG-95-103]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L95-L103
[src-NC39-48]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2039%20G%C3%A9rer%20son%20profil.md?plain=1#L48
[src-NC15-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-15-rejoindre-ou-quitter-un-groupe-de-travail.md?plain=1#L58
[src-NC44-56-59]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-44-admettre-ou-exclure-un-participant-par-un-vote-du-groupe.md?plain=1#L56-L59
[src-NC15-56-57]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-15-rejoindre-ou-quitter-un-groupe-de-travail.md?plain=1#L56-L57
[src-NC38a-54-59]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38a-quitter-la-communaut%C3%A9.md?plain=1#L54-L59
[src-NC40-53-59]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-40-suspendre-et-r%C3%A9tablir-les-droits-d-un-membre.md?plain=1#L53-L59
[src-NC38b-70-72]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38b-quitter-la-communaut%C3%A9-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L70-L72
[src-NC03c-57-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L57-L58
[src-NC38b-56-57]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38b-quitter-la-communaut%C3%A9-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L56-L57
[src-NCA-196-207]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L196-L207
[src-NC03c-49-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L49-L51
[src-NC38b-50]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38b-quitter-la-communaut%C3%A9-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L50
[src-NCG-101]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L101
[src-NCA-419]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L419
[src-NCG-56-57]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L56-L57
[src-NCG-41]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L41
[src-NTL52-161]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Travail%20-%20ne%20pas%20utiliser/Analyse/rKA%20Sc%C3%A9nario%2052%20Reconstituer%20communaut%C3%A9.md?plain=1#L161
[src-NC07-54-60]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-07-relier-deux-communaut%C3%A9s.md?plain=1#L54-L60
[src-NC42-44-55]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-42-rechercher-et-suivre-ses-centres-d-int%C3%A9r%C3%AAt.md?plain=1#L44-L55
[src-NC25-44-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2025%20Consulter%20ses%20notifications.md?plain=1#L44-L51
