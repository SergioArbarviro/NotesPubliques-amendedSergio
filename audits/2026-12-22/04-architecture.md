# Fonctionnement réparti, reprise et exploitation

[Retour au bilan](README.md) · [Calculs sur l’annuaire](cas_limites.py) · [Recette](05-recette.md)

Le projet sépare la personne qui fusionne, le vérificateur de la règle et le membre qui recalcule. C’est utile lorsque l’une des forges contient une écriture irrégulière. Il faut aussi résoudre le cas de **deux écritures régulières séparément qui ne peuvent pas produire leurs effets ensemble**. [33, l. 44–51][src-33-44-51] · [Présentation, l. 515–523][src-P-515-523]

<a id="a1"></a>

## A1 · Ce qu’il faut rejouer après une coupure

Deux fichiers distincts évitent une collision de noms. Ils peuvent pourtant disposer du même jeton, de la dernière place d’un groupe ou de la dernière unité du quota hebdomadaire. 32 vérifie les actes à l’import et 33 écarte une transition injustifiée. Aucun des deux ne départage deux transitions compatibles avec le même état antérieur. [32, l. 44–51][src-32-44-51] · [30a, l. 56–59][src-30a-56-59] · [15, l. 53–58][src-15-53-58] · [14a, l. 57][src-14a-57]

| Situation initiale | Deux actes valides sur des copies séparées | Propriété à préserver après échange |
| --- | --- | --- |
| Un jeton libre | Allocation à P, allocation à Q | Une seule affectation effective et la même sur chaque copie |
| Onze participants sur douze | Deux admissions pour la dernière place | Douze participants au plus, ordre de file explicable |
| Six publications sur sept | Deux soumissions dans la fenêtre | Une seule unité restante consommée, autre brouillon récupérable |
| Une version collective en attente de conformité | Publication sur une forge, clôture pour inactivité sur l’autre | Une issue motivée, une seule libération de place par participant |
| Un vote a déjà un bulletin | Deux remplacements indépendants depuis deux appareils | Une seule mention comptée, ou conflit visible à résoudre avant clôture |

**Pour un premier prototype**, définir une seule procédure d’acceptation par objet partagé, approuvée par la communauté. Une forge peut relayer un acte en attente sans décider de son effet. En présence de deux suites incompatibles, suspendre les effets concernés, présenter les deux versions et exiger une résolution commune traçable avant reprise. Ce choix réduit la disponibilité des décisions pendant une partition. Il laisse possibles la lecture, les brouillons et la préparation hors ligne. Une exploitation réelle demandera de spécifier qui peut résoudre, dans quels délais et avec quel recours.

**Contrat minimal à écrire** pour chaque transition, au-delà de l’exemple de processus de la présentation. [Glossaire, l. 113–114][src-G-113-114] · [Glossaire, l. 136–140][src-G-136-140] · [Présentation, l. 573–593][src-P-573-593]

- Indiquer l’identifiant stable de communauté, d’objet et d’acte, la version de charte et du processus, l’auteur, le mandat applicable, l’état de départ et les actes préalables.
- Décrire les pièces nécessaires, le motif d’acceptation, de refus ou d’attente, la révision remplacée et le résultat. Séparer les données de décision des vues recalculables.
- Lier toute écriture sur plusieurs dépôts à une décision unique. Une clôture doit pouvoir terminer le recensement, la libération des places et les notifications après une interruption entre deux écritures.
- Rejouer deux fois le même lot et tous les ordres d’arrivée d’un petit lot de référence. Les droits, les soldes, les versions et les motifs de rejet finaux doivent coïncider.

<a id="a2"></a>

## A2 · Quel instant rend un acte recevable ?

L’analyse conserve deux options et reconnaît les difficultés d’un scrutin sans temps partagé. 19 contrôle l’ouverture au dépôt, 20 retient la liste signée et 32 exige une arrivée avant clôture. L’annuaire compte les relances depuis un envoi. Cotisations, inactivité, quarantaine, notation et constitution d’équipe utilisent aussi des dates. [Analyse, l. 50–55][src-A-50-55] · [19, l. 56–59][src-19-56-59] · [20, l. 52][src-20-52] · [32, l. 51][src-32-51] · [03c, l. 73][src-03c-73] · [40, l. 55][src-40-55] · [31, l. 56][src-31-56]

Un horodatage suivant la [RFC 3161, ` 1](https://www.rfc-editor.org/rfc/rfc3161.html#section-1) peut attester l’existence d’une donnée à une échéance. Il ne désigne pas le dépôt qui a reçu le bulletin, la liste complète des demandes ou l’autorité habilitée à fermer le scrutin. Un déclenchement manuel à J+30 demande encore une règle pour constater que trente jours se sont écoulés.

**Décision recommandée pour l’essai.** Déclarer un profil avec référence temporelle commune. Pour chaque délai, publier son point de départ, son unité, son fuseau, l’inclusion de la borne et l’événement qui fait foi. Dans le profil testé, distinguer « préparé », « transmis », « reçu avec preuve », « admis » et « compté ». Si la référence manque à l’échéance, rendre la décision indisponible, prévenir les membres et appliquer la règle de reprise votée à l’avance. Tester une coupure avant et après l’échéance et un désaccord entre forges. Le fonctionnement sans référence commune reste à spécifier pour ces actes.

<a id="a3"></a>

## A3 · Qui remplace une autorité ?

Le fondateur est la première autorité. La présentation prévoit l’élection et la révocation. 33 renvoie au scénario 6, absent du catalogue. 40 présuppose une instance de médiation et un trésorier ou un logiciel de paiement. La clôture de 20 dépend d’une autorité de groupe. La charte et les mandats ont besoin d’un parcours de création et de succession vérifiable. [01a, l. 52–57][src-01a-52-57] · [Présentation, l. 631][src-P-631] · [33, l. 49–51][src-33-49-51] · [40, l. 47–60][src-40-47-60] · [20, l. 52][src-20-52]

1. Définir comment le premier groupe obtient son autorité et comment une communauté quitte le régime où le fondateur vérifie seul les admissions. Décrire le cas du dernier titulaire indisponible, démissionnaire, récusé ou suspendu.
2. Pour chaque mandat, publier l’objet, les opérations autorisées, les dates, les incompatibilités, le mode de nomination et la révocation. Inclure les émetteurs des messages système, l’agent et l’exécutant. Un mandat de signature d’avis n’accorde aucun pouvoir de modifier la charte.
3. Décrire la garde et la continuité de la clé racine, le changement de clé et la mise à jour des références publiques. Pour le vérificateur épinglé, définir qui publie une version, comment une communauté l’adopte et comment rejouer un vote régi par une version antérieure. Le guide de profil doit distinguer clés de signature et de messagerie. [Glossaire, l. 105][src-G-105] · [01a, l. 52–56][src-01a-52-56] · [Présentation, l. 515][src-P-515] · [33, l. 41][src-33-41]
4. Pour chaque tirage, figer les personnes admissibles, les exclusions, la source publique et son instant, l’ordre, la règle de remplacement et le traitement d’un vivier insuffisant. La reproductibilité du classement ne résout pas la composition de la liste. [03b, l. 51–52][src-03b-51-52] · [03b, l. 62][src-03b-62] · [41, l. 53][src-41-53] · [47, l. 52][src-47-52] · [28, l. 55][src-28-55]

Le comité de pilotage reste cité dans l’analyse et la présentation. 31 attribue la sélection au calcul validé par les membres. Retirer les anciens pouvoirs incompatibles ou préciser les seuls avis consultatifs prévus. La suspension d’un droit et l’exclusion d’un groupe ne règlent pas l’expulsion de la communauté, explicitement laissée ouverte. [Analyse, l. 71–82][src-A-71-82] · [Analyse, l. 484][src-A-484] · [Présentation, l. 591][src-P-591] · [31, l. 51–53][src-31-51-53] · [Présentation, l. 259][src-P-259] · [Analyse, l. 504][src-A-504]

<a id="i1"></a>

## I1 · Créer, essaimer ou remettre en service

| Opération | Règle disponible | Décision manquante |
| --- | --- | --- |
| Fondation | 01a crée une communauté, une racine, une première autorité et deux copies. | Que devient une fondation dont une seule publication réussit ? Comment rejoindre via un QR code si l’unique adresse inscrite est indisponible ? [01a, l. 51–57][src-01a-51-57] · [Glossaire, l. 152][src-G-152] |
| Essaimage volontaire | 01b donne une nouvelle identité à la communauté et les membres doivent présenter leur candidature. | Distinguer membres hérités, membres admis et votants. Décider du transfert des contrats de groupe, des scrutins, des jetons, des avis et des anciennes coordonnées. Couvrir les couples de modes source et destination autorisés. [01b, l. 55–65][src-01b-55-65] |
| Perte de toutes les forges | Le résumé 52 prévoit une nouvelle communauté et des réinscriptions de proche en proche. | Choisir entre continuer la même communauté et en créer une autre. Le texte ne départage pas deux reconstructions ni deux historiques incomplets. [Analyse, l. 416–420][src-A-416-420] |

01b copie les messages privés et tout l’historique avant de retirer des membres. Le retrait d’une fiche courante ne la retire pas des versions distribuées. Pour un essaimage, privilégier la reprise explicite des seuls documents transmissibles, des attributions et des règles choisies. Laisser inactifs les mandats et les décisions de la communauté d’origine. Pour une restauration, conserver la continuité démontrable ou avertir qu’il s’agit d’une nouvelle fondation.

<a id="i6"></a>

## I6 · La substitution par numéro peut dégrader l’annuaire

**Règle relue.** Chaque membre a N contacts amont et N contacts aval distincts dans chaque liste. À l’insertion, 03c vérifie cette distinction. Au départ, 38b raccorde les deux voisins de même numéro sans changer les autres relations. Le remplacement à sept jours traite une absence de réaction, donc ne répare pas une erreur immédiate lorsque tous répondent. [03c, l. 47–58][src-03c-47-58] · [38b, l. 55–57][src-38b-55-57] · [38b, l. 70–72][src-38b-70-72]

**Contre-exemple à deux contacts.** Lire chaque ligne comme un circuit fermé de courriels. Le premier circuit est la case 1, le deuxième la case 2.

```text
Avant           A → B → D → E → C → A
                E → A → C → D → B → E

Après départ    B → D → E → C → B
de A            E → C → D → B → E
```

E envoie maintenant **deux fois à C**. Avant le départ, C et E étaient les deux voisins amont de A, B et C ses voisins aval. Leur seule autre association donnerait C → C et E → B. En exigeant deux contacts distincts autres que soi, réparer ce cas impose donc de modifier aussi une autre relation ou de déclarer l’annuaire dégradé. On peut par exemple vérifier que les deux circuits `B → E → D → C → B` et `B → C → D → E → B` sont admissibles une fois les autres cases modifiées. Ce n’est pas encore une procédure de réparation globale.

**Calcul reproduit et étendu.** Partir de `ABC` et `ACB`, insérer D puis E en coupant deux arcs dont les origines et destinations sont distinctes. Les 24 configurations obtenues donnent 120 retraits. **48 produisent un doublon et, pour ces 48, aucune permutation des seuls raccordements ne suffit** si l’on interdit de se prendre soi-même comme contact. Il s’agit d’une exploration bornée de ce modèle, sans estimation de fréquence en exploitation. [Programme](cas_limites.py)

**Avec la valeur par défaut de cinq contacts.** Numéroter sept personnes de 0 à 6. La case k du membre i conduit à `(i + k) modulo 7` pour k de 1 à 5. Au départ de 0, la case 1 de 6 devient 1, déjà sa case 2. Sur les 120 permutations possibles des cinq destinations libérées, une seule préserve localement les degrés et les contacts distincts sans boucle. Le choix prescrit échoue. Si l’effectif tombe à cinq, maintenir cinq autres contacts devient impossible.

**Au-delà du nombre de voisins.** Deux triangles indépendants avec N = 2 ont les bons degrés. Une alerte partie de A y atteint seulement trois personnes sur six en comptant A. Cet exemple teste la suffisance du critère de degré, sans supposer que ces triangles résultent des insertions précédentes. Vérifier l’accessibilité de tous depuis chaque initiateur autorisé. Conserver la distinction entre image publiée, échange signalé et part locale réellement à jour. 03c observe des envois, 38b invoque aussi des réceptions que l’application dit ne pas connaître. [03c, l. 72–74][src-03c-72-74] · [38b, l. 68–72][src-38b-68-72]

### Contenu minimal à donner à la fiche 52

- Fixer les contacts à partir de **N** et de la dernière image reconnue. Le résumé utilise cinq en dur. Le glossaire oscille entre adresses amont et clés publiques amont. Définir la constitution des premières parts et le cas sans annuaire. [Analyse, l. 419][src-A-419] · [Analyse, l. 435][src-A-435] · [Glossaire, l. 97–102][src-G-97-102] · [03c, l. 50–51][src-03c-50-51]
- Comparer les copies survivantes, l’état des groupes et les derniers votes finalisés. Définir comment reconnaître une annonce autorisée, traiter les doublons, arrêter les renvois circulaires et informer les personnes injoignables.
- Simuler deux initiatives concurrentes, une clé renouvelée, un membre parti, une adresse périmée et un groupe absent des sauvegardes. Rendre visible ce qui est restauré, perdu ou en litige. Aucune deuxième dotation, aucun second mandat, aucune décision concurrente activée silencieusement.
- Mesurer la durée de reprise, la période de données non récupérées et le nombre de membres rejoints. Publier les responsabilités de mise à jour et les critères de remise en service.

<a id="a5"></a>

## A5 · Utilisabilité et exploitation

La présentation reconnaît l’absence d’application, de synchronisation sélective à grande échelle et d’export automatique complet de l’existant. Ces sujets appellent des mesures sur un prototype. [Présentation, l. 656–665][src-P-656-665]

| Essai proposé | Mesure ou preuve à produire |
| --- | --- |
| Adhésion sans caméra, vote au clavier, contrôle au lecteur d’écran | Parcours alternatif au QR code, ordre et visibilité du focus, libellés, erreurs récupérables, confirmation explicite. Accompagner les barres colorées de 20 des effectifs, mentions et médiane en texte. Référence de conception proposée — [WCAG 2.2, notamment 1.4.1 et 2.1.1](https://www.w3.org/TR/WCAG22/). [20, l. 55][src-20-55] |
| Synchronisation sur téléphone peu doté | Mesurer mémoire, stockage, données transférées et temps de première copie puis de rattrapage. Comparer un petit groupe et une communauté de plusieurs centaines de dépôts en séparant pièces jointes et messages. Signaler les données incomplètes qui empêchent un vote vérifiable. |
| Perte de réseau pendant un vote court | Afficher la date locale et la référence de clôture, le statut du reçu et l’état de synchronisation. Mesurer les bulletins préparés mais non parvenus, y compris si l’alerte arrive après l’échéance. [Glossaire, l. 68–73][src-G-68-73] · [25, l. 44–51][src-25-44-51] |
| Exploitation et migration | Inventorier versions de charte, droits de reprise, documents, auteurs et pièces. Comparer les effectifs et le contenu avant et après un import fictif. Tester restauration et retour à l’état antérieur. Ne pas attribuer aux anciens textes des signatures jamais produites. |
| Assistance indisponible | Faire créer, discuter, amender, juger et vérifier un texte sans modèle de langage. Mesurer les abandons et erreurs de compréhension. Les données dérivées doivent pouvoir manquer sans arrêter la délibération. |

Fixer les budgets de temps et de volume avec le collectif après une première mesure de référence. Aucun objectif chiffré de performance ou constat de conformité d’interface n’est déduit des seuls scénarios.

[src-33-44-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2033%20Refuser%20une%20fusion%20ill%C3%A9gale.md?plain=1#L44-L51
[src-P-515-523]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L515-L523
[src-32-44-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2032%20Travailler%20hors%20ligne%20et%20%C3%A9changer%20sans%20forge.md?plain=1#L44-L51
[src-30a-56-59]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30a-prioriser-un-probl%C3%A8me.md?plain=1#L56-L59
[src-15-53-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-15-rejoindre-ou-quitter-un-groupe-de-travail.md?plain=1#L53-L58
[src-14a-57]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-14a-cr%C3%A9er-la-premi%C3%A8re-version-d-un-probl%C3%A8me-ou-d-une-proposition-d-action.md?plain=1#L57
[src-G-113-114]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L113-L114
[src-G-136-140]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L136-L140
[src-P-573-593]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L573-L593
[src-A-50-55]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L50-L55
[src-19-56-59]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-19-voter-les-amendements-au-jugement-majoritaire.md?plain=1#L56-L59
[src-20-52]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-20-d%C3%A9pouiller-le-scrutin-de-jugement-majoritaire-et-produire-la-nouvelle-version.md?plain=1#L52
[src-32-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2032%20Travailler%20hors%20ligne%20et%20%C3%A9changer%20sans%20forge.md?plain=1#L51
[src-03c-73]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L73
[src-40-55]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-40-suspendre-et-r%C3%A9tablir-les-droits-d-un-membre.md?plain=1#L55
[src-31-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31-s%C3%A9lectionner-une-proposition-d-action.md?plain=1#L56
[src-01a-52-57]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-01a-fonder-une-communaut%C3%A9-%C3%A0-partir-de-rien.md?plain=1#L52-L57
[src-P-631]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L631
[src-33-49-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2033%20Refuser%20une%20fusion%20ill%C3%A9gale.md?plain=1#L49-L51
[src-40-47-60]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-40-suspendre-et-r%C3%A9tablir-les-droits-d-un-membre.md?plain=1#L47-L60
[src-G-105]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L105
[src-01a-52-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-01a-fonder-une-communaut%C3%A9-%C3%A0-partir-de-rien.md?plain=1#L52-L56
[src-P-515]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L515
[src-33-41]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2033%20Refuser%20une%20fusion%20ill%C3%A9gale.md?plain=1#L41
[src-03b-51-52]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L51-L52
[src-03b-62]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L62
[src-41-53]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-41-mod%C3%A9rer-de-fa%C3%A7on-distribu%C3%A9e-un-contenu-avant-sa-publication.md?plain=1#L53
[src-47-52]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-47-contr%C3%B4ler-la-conformit%C3%A9-d-un-contenu-avant-sa-soumission.md?plain=1#L52
[src-28-55]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-28-signaler-un-contenu-et-le-faire-juger.md?plain=1#L55
[src-A-71-82]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L71-L82
[src-A-484]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L484
[src-P-591]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L591
[src-31-51-53]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31-s%C3%A9lectionner-une-proposition-d-action.md?plain=1#L51-L53
[src-P-259]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L259
[src-A-504]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L504
[src-01a-51-57]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-01a-fonder-une-communaut%C3%A9-%C3%A0-partir-de-rien.md?plain=1#L51-L57
[src-G-152]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L152
[src-01b-55-65]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-01b-fonder-une-communaut%C3%A9-%C3%A0-partir-d-une-communaut%C3%A9-existante.md?plain=1#L55-L65
[src-A-416-420]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L416-L420
[src-03c-47-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L47-L58
[src-38b-55-57]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38b-quitter-la-communaut%C3%A9-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L55-L57
[src-38b-70-72]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38b-quitter-la-communaut%C3%A9-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L70-L72
[src-03c-72-74]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L72-L74
[src-38b-68-72]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38b-quitter-la-communaut%C3%A9-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L68-L72
[src-A-419]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L419
[src-A-435]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L435
[src-G-97-102]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L97-L102
[src-03c-50-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L50-L51
[src-P-656-665]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L656-L665
[src-20-55]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-20-d%C3%A9pouiller-le-scrutin-de-jugement-majoritaire-et-produire-la-nouvelle-version.md?plain=1#L55
[src-G-68-73]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L68-L73
[src-25-44-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2025%20Consulter%20ses%20notifications.md?plain=1#L44-L51
