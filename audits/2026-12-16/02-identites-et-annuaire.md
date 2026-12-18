# De l’invitation au départ, puis au retour

[Audit du 16 décembre](README.md) · [Suivi du 18 décembre](07-sources-et-controles.md#suivi) · [Sources](07-sources-et-controles.md) · [Recette](06-recette.md)

Les fiches de décembre séparent utilement l’inscription légère de la vérification d’identité et préservent l’ancien compte lors d’un échec de récupération robuste. Les risques majeurs apparaissent en reliant les fiches. Le dossier de candidature, la qualité de membre et la possession de clés doivent être trois objets distincts.

<a id="i1"></a>

## I1 · P1 · Créer, dupliquer ou restaurer

**01a.** Driss génère la racine, signe la notice, publie sur deux forges et fournit un QR code. Il vérifie lui-même les premières admissions quand le tirage est impossible. La garde de la racine reste ouverte dans [R01a, l. 51–57][src-R01a-51-57] et [R01a, l. 80][src-R01a-80]. Le scénario 06 d’élection a disparu du catalogue alors que Driss doit être remplaçable.

Proposer dès la fondation une charte signée qui fixe la fin des pouvoirs initiaux, le nombre minimal de membres indépendants pour chaque tirage, la suppléance, le changement de clé et le mécanisme de reprise. Si le fondateur est la seule personne disponible, signaler le niveau de confiance réduit et soumettre les décisions initiales à une revue ultérieure. Vérifier la concordance des deux publications et prévoir un moyen indépendant de confirmer l’empreinte du QR. Une adresse et une empreinte toutes deux issues de la même affiche ne suffisent pas à reconnaître la bonne communauté.

**01b.** La duplication emporte l’historique, les messages privés, les membres, les jetons et les scrutins. Elle signe une nouvelle notice et reconstruit l’annuaire. Une fiche retirée du dernier état demeure dans l’historique copié. [R01b, l. 55–65][src-R01b-55-65] et [L01b, l. 95–105][src-L01b-95-105] distinguent bien les racines et les groupes sources. Il manque le statut de chaque donnée importée.

| Source → cible | Règle à inscrire dans 01b |
| --- | --- |
| Légère → robuste | Nouvelle admission complète. Un pseudonyme identique ne vaut pas continuité. Permettre au détenteur d’une ancienne clé de signer une demande de continuité du pseudonyme, sous réserve d’admission. |
| Robuste → robuste | Traiter les comptes conservés comme des demandes à confirmer. Nouvelles clés, nouveau contrôle et nouvelles attestations. Ne pas compter les anciens avant confirmation. Examiner séparément les dossiers en quarantaine. |
| Légère → légère | Définir les pseudonymes réservés, leur échéance et les règles de réclamation. Ne pas réactiver les votes et mandats de la source. |
| Robuste → légère | Cas non explicité. Écarter les empreintes d’état civil et attestations devenues inutiles. Si cette transition est interdite, le dire avant de copier. |

Pour ces quatre cas, préférer une nouvelle communauté issue d’un **export limité aux objets partageables**, avec références signées aux sources autorisées. Garder les anciennes archives dans leur périmètre d’accès. Les jetons, mandats et scrutins ne deviennent jamais actifs par copie. En cas de disparition des forges, envisager d’abord la reprise de la **même** communauté en 52.

<a id="i2"></a>

## I2 · P0 · Un candidat ne doit pas recevoir un dépôt réservé

[R02, l. 51–58][src-R02-51-58] fait cloner le dépôt avant admission et limite ensuite la lecture aux contenus publics. Or [RG, l. 33–45][src-RG-33-45] décrit dans ce dépôt membres, liens d’annuaire et messages, et [RG, l. 89][src-RG-89] exclut l’accès du candidat aux contenus. Une application qui filtre l’écran après copie laisse les fichiers déjà reçus à disposition. De plus, [L02, l. 140–169][src-L02-140-169] intègre la fiche avant les contrôles métier de 03, alors que [R03a, l. 55–59][src-R03a-55-59] promet qu’un échec ne laisse aucune écriture.

**Parcours proposé.**

| État | Lecture | Écriture admise et contrôle |
| --- | --- | --- |
| Visiteur | Notice publique signée, charte, paramètres et points de dépôt | Aucune écriture directe dans le dépôt des membres |
| Candidature préparée | Données locales et notice validée | Demande signée dans un espace d’instruction restreint. Réserver le pseudonyme normalisé sur l’état de référence. |
| `applied` | État du dossier du candidat | En mode léger, vérifier les conditions puis décider. En robuste, contrôler la branche A ou B avant tirage. |
| `under_verification` | Dossier et seules réponses des personnes désignées | Autoriser les échanges de 27b dans les deux sens, limités à ce dossier, puis fermer ce canal. |
| Admis | Contenus autorisés par rôle | Enregistrer une seule transition et un seul budget de jetons. Déclencher 03c séparément si activé. |
| Refusé ou expiré | Résultat et voie de recours | Libérer la réservation et purger les données de travail selon la règle annoncée. Ne jamais publier les justificatifs ni la candidature refusée dans l’historique commun. |

**03a.** [L03a, l. 57–64][src-L03a-57-64] considère la collision simultanée de pseudonymes improbable et reporte la définition de la preuve d’humanité. Deux forges déconnectées peuvent accepter le même nom. Refaire le contrôle sur l’état commun au moment de l’admission, réserver aussi les dossiers concurrents et gérer explicitement les variantes de casse et d’Unicode. Un délai de dix secondes côté appareil ne constitue pas un contrôle partagé. Le mode léger convient aux essais sans enjeu de représentation. Il ne garantit pas une personne par voix, ce que [R03a, l. 81][src-R03a-81] reconnaît.

<a id="i3"></a>

## I3 · P0 · La branche de récupération contourne des conditions d’entrée

Dans [R02, l. 57][src-R02-57], l’unicité du pseudonyme et de l’empreinte est exigée dès le dépôt. La branche B de [R03b, l. 58–61][src-R03b-58-61] exige au contraire que les deux soient déjà présents sur la même fiche. Si 02 applique sa règle littéralement, la reprise de compte ne peut atteindre 03b. [L03b, l. 68–77][src-L03b-68-77] omet la quarantaine en B. La version de décembre a ajouté le contrôle de date, correction à conserver.

| Demande | Décision proposée avant vérification humaine |
| --- | --- |
| Pseudonyme libre, triplet absent des actifs et des sortants en quarantaine | A, nouveau dossier |
| Pseudonyme et triplet d’un même compte actif, perte de clés déclarée | B, appeler 04b, sans créer de seconde adhésion ni nouveau budget |
| Fiche importée en attente et correspondance complète | B, rattachement dans la communauté cible, nouvelle instruction |
| Démission effective depuis moins que le délai | Refuser A et B, même si le pseudonyme change |
| Instant exact de fin de quarantaine | Cesser le blocage avec la convention `départ ≤ instant < fin`. Autoriser la reprise de la fiche ou une nouvelle demande selon la charte. Une seule adhésion active. |
| Données contradictoires, homonymie complète, changement d’état civil | Suspendre la décision automatique, proposer une vérification contradictoire et un recours restreint. Ne pas communiquer l’identité d’un autre titulaire. |

[M38a, l. 59][src-M38a-59] parle du retour au terme de la quarantaine. [R03b, l. 59][src-R03b-59] exige en B une durée supérieure. Fixer la limite inclusive et choisir six mois calendaires ou une durée en jours. Distinguer cette quarantaine des 60 jours après échec d’une récupération et des dix secondes après erreur de saisie.

### Vérifier ce qui a réellement été attesté

Le triplet « prénoms, noms, date de naissance » peut être partagé par deux personnes, changer ou être saisi de plusieurs manières. Son empreinte ne corrige aucune de ces ambiguïtés. La conclusion « une personne = une voix » de [R03b, l. 98][src-R03b-98] et la qualification de secret partagé de [R04b, l. 97][src-R04b-97] excèdent la garantie démontrée. Un tiers connaissant déjà ces éléments peut rapprocher une empreinte déterministe de sa connaissance. La [CNIL distingue pseudonymisation et anonymisation](https://www.cnil.fr/fr/technologies/lanonymisation-de-donnees-personnelles).

**Cas de contrôle essentiel.** [L27b, l. 45–68][src-L27b-45-68] empêche de modifier le triplet dans l’interface et vérifie la signature du message. [R03b, l. 63–69][src-R03b-63-69] dispense les vérificateurs de refaire la recherche des comptes. Il manque une vérification explicite de la correspondance entre le triplet reçu, la valeur engagée dans le dossier et la pièce présentée. Une signature sur un message distinct ne réalise pas cette comparaison.

Proposer une normalisation documentée et un contrôle de cette correspondance chez chaque vérificateur. L’attestation lie l’identifiant du dossier, la communauté, l’objet contrôlé, les nouvelles clés, la règle applicable et le verdict. Une attestation d’un autre dossier est irrecevable. Traiter le registre d’unicité comme un composant restreint à étudier, avec accès et conservation minimisés. Éviter la diffusion de l’empreinte civile dans toutes les copies. Ce choix réduit la possibilité de contrôle direct par tous et exige de définir qui assure l’unicité. Tant que ce compromis reste ouvert, essayer la procédure sur des identités fictives.

**Majorité.** [L03b, l. 94][src-L03b-94] laisse le seuil ouvert. [R03b, l. 68][src-R03b-68] retient la majorité exprimée à l’échéance et refuse en l’absence d’avis. [R03b, l. 98][src-R03b-98] rappelle aussi l’ancienne règle du silence défavorable, reprise en [RA, l. 470][src-RA-470] dans la colonne consacrée à reteKuneAgi. Avec trois vérificateurs, un oui et deux silences suffisent selon la première lecture. Avec un oui, un non et un silence, [R04b, l. 61][src-R04b-61] ne couvre explicitement ni majorité défavorable ni absence totale. Pour l’admission robuste et la récupération, proposer au moins deux avis favorables distincts sur trois désignés. Remplacer les indisponibles dans un délai borné. À défaut, échec motivé et recours, sans changement du compte.

<a id="i4"></a>

## I4 · P0 · Récupérer sans les anciennes clés

**04a.** [R04a, l. 53–58][src-R04a-53-58] et [R04a, l. 76][src-R04a-76] ont raison de ne pas transférer un compte sur simple déclaration de pseudonyme. Le second compte reçoit pourtant de nouveaux jetons tandis que le premier conserve ses droits, ses mandats éventuels et ses liens. 46a et 46b ne traitent que le groupe. Prévoir à l’inscription une démonstration de restauration avec phrase de secours et une faculté de révocation préparée à l’avance. Sans preuve, ne jamais radier le premier compte sur la seule déclaration du second. Documenter le risque résiduel et la procédure légitime de gestion des comptes abandonnés.

**04b.** Bob a perdu appareil et phrase de secours. [R04b, l. 56–65][src-R04b-56-65] et [L04b, l. 71–81][src-L04b-71-81] le font passer par 27b avant de créer ses nouvelles clés. Or [M27b, l. 46–60][src-M27b-46-60] et [L27b, l. 36–52][src-L27b-36-52] supposent déjà des clés pour signer et déchiffrer. La messagerie de vérification est inutilisable telle quelle. **Le scénario initial offre déjà la correction de principe.** En [K04, l. 45–51][src-K04-45-51], Bob crée la nouvelle clé avant la demande, signe avec elle, puis attend les attestations pour qu’elle acquière des droits. Conserver cet ordre dans rKA en isolant les échanges du dossier.

1. Créer sur le nouvel appareil des clés destinées au dossier de récupération. Elles ne donnent aucun droit de membre. Enregistrer et faire confirmer les empreintes des futures clés de membre.
2. Proposer une demande liée à l’ancienne fiche. Notifier les canaux encore accessibles. Interdire deux récupérations concurrentes pour la même version du compte. Prévoir un signalement de vol distinct de la simple perte, avec gel contrôlé des actes sensibles.
3. Vérifier l’identité selon 03b et échanger par le canal restreint de 27b. Empêcher une demande non authentifiée de bloquer durablement la vraie personne par répétition du délai de 60 jours.
4. Si le contrôle échoue, détruire le dossier temporaire selon le délai prévu et conserver les droits initiaux. Si le contrôle réussit, révoquer les anciennes clés et activer les nouvelles en une seule transition sur la même identité. Une date saisie par le signataire ne suffit pas pour antidater un acte.
5. Conserver les actes antérieurs vérifiables et le solde de jetons. Signaler que les anciens messages demeurent inaccessibles. Renouveler la clé chez les voisins aval **et** reconstituer la part locale perdue, en redemandant les adresses aux voisins aval et en récupérant les clés amont vérifiées. [R04b, l. 64][src-R04b-64] ne décrit que la mise à jour chez les voisins.

<a id="i5"></a>

## I5 · P0 · Séparer la correspondance ordinaire des justificatifs

27a chiffre pour l’expéditeur et le destinataire puis signe l’enveloppe. 27b réutilise cette mécanique pour le triplet et les adresses. L’adresse de dépôt, la liste du destinataire et la signature peuvent révéler davantage que la taille du fichier. Le suivi de 03c exploite précisément des métadonnées. [L27a, l. 45–70][src-L27a-45-70], [L27b, l. 47–58][src-L27b-47-58] et [R03c, l. 49–53][src-R03c-49-53].

- Pour 27a, annoncer les métadonnées visibles, vérifier la clé du destinataire à l’envoi et gérer la rotation survenue entre rédaction et dépôt. Limiter les notifications affichées sur un écran verrouillé.
- Pour 27b, [R03b, l. 56][src-R03b-56] ne prévoit que la réception alors que la candidature exige aussi un envoi. [R03b, l. 63][src-R03b-63] dit que le triplet ne transite jamais par les dépôts. [L27b, l. 169–173][src-L27b-169-173] y conserve une copie chiffrée et [L27b, l. 50][src-L27b-50] permet même à Chloé de la relire. Effacer la saisie locale ne supprime pas ce fichier. Préférer un canal temporaire de bout en bout hors des dépôts répliqués pour ces échanges. Ne garder que le résultat minimal de l’instruction.
- Pour les pièces officielles de [R03b, l. 65–67][src-R03b-65-67], rétablir l’option de visioconférence proposée en [K03, l. 48][src-K03-48], sans enregistrement ni remise durable de copie. Si une copie est indispensable, masquer les champs inutiles, utiliser un transfert protégé à durée limitée, restreindre les lecteurs et organiser la suppression. Les [recommandations de la CNIL sur les échanges externes](https://www.cnil.fr/fr/securite-securiser-les-echanges-avec-lexterieur) précisent les précautions applicables aux messageries grand public.

Avant usage réel, faire examiner finalités, destinataires, recours, durées et gestion des copies par la personne responsable de la protection des données. Cet audit ne conclut pas à la conformité juridique.

<a id="i6"></a>

## I6 · P0 si l’annuaire est activé · Le départ peut supprimer la redondance

**03c, 38b et 52.** L’annuaire permet aux membres qui ne se connaissent que par pseudonyme de se retrouver après une panne. On note A → B quand A peut contacter B. A conserve l’adresse de B et B la clé publique de A, comme en [RG, l. 88][src-RG-88] et [R03c, l. 49–51][src-R03c-49-51]. [RG, l. 93][src-RG-93] et [RA, l. 435][src-RA-435] parlent aussi d’adresses amont, ce qui élargit inutilement les données stockées. Retenir une définition unique. Dans 52, remplacer le « 5 » en dur par le paramètre de charte.

### Contre-exemple vérifié par calcul

[R03c, l. 57–58][src-R03c-57-58] impose des voisins distincts. [L38b, l. 53–74][src-L38b-53-74] et [M38b, l. 55–56][src-M38b-55-56] raccordent amont et aval de même numéro sans autre modification. Partons de deux cycles sur trois membres, A→B→C→A et A→C→B→A. Insérer D dans A→B et B→A, puis E dans A→D et C→B. Chaque insertion coupe deux liens, avec deux amonts distincts et deux avals distincts. On obtient les deux premières colonnes de voisins ci-dessous.

| Membre | Aval 1 avant | Aval 2 avant | Aval 1 après le départ de A | Aval 2 après | Exemple de réparation, cases 1 et 2 |
| --- | --- | --- | --- | --- | --- |
| A | E | C | — | — | — |
| B | C | D | C | D | E, D |
| C | A | E | **E** | **E** | D, E |
| D | B | A | B | C | B, C |
| E | D | B | D | B | C, B |

En case 1, C→A→E devient C→E. Or C→E existe déjà en case 2. C perd un contact aval distinct et E perd un amont distinct. La règle de raccordement local a donc besoin d’un contrôle global. Le [calcul de recette](06-recette.md) vérifie également la réparation.

**Règles proposées pour valider la nouvelle image.**

- Avec m membres disponibles, exiger au plus m−1 voisins distincts de chaque côté, sans lien vers soi. Si m ≤ N, afficher un fonctionnement dégradé et réduire temporairement le degré à m−1. Avec un seul membre, annoncer qu’aucune reprise collective n’est possible.
- Contrôler chaque lien dans les deux sens dans les fiches concernées, distinguer les numéros locaux, interdire les doublons et vérifier que chaque membre peut atteindre tous les autres par relais. Deux cercles isolés peuvent chacun respecter le nombre de voisins.
- Si une substitution échoue, recalculer une affectation valide de manière reproductible sur la liste active, en limitant les changements. Borner les essais et prévoir une reconstruction complète. Publier l’image versionnée, les changements et les consignes correspondantes ensemble. Un second départ concurrent impose un nouveau calcul sur le résultat du premier.
- Distinguer « consigne envoyée », « échange confirmé par les deux pairs » et « contact testé ». Les messages attendus de 03c peuvent être déclarés terminés dès qu’un remplacement est engagé. Les confirmations locales restent inconnues. [L03c, l. 205–254][src-L03c-205-254] prévoit J+3 et J+7 et laisse ouvert le silence du nouvel arrivant. [L38b, l. 110–129][src-L38b-110-129] utilise la réception tout en disant qu’elle est invérifiable. Ajouter des accusés signés sans coordonnées et une vérification périodique volontaire. Une case non confirmée reste signalée comme telle. Le départ de Bob ne dépend pas de la réponse des autres.
- [R03c, l. 101][src-R03c-101] affirme qu’aucune adresse ne transite par les dépôts. En 27a le message contenant l’adresse est stocké chiffré. Si la promesse porte sur l’absence de toute copie, utiliser le canal temporaire de 27b proposé plus haut.

### Fiche 52 proposée pour remplacer le seul résumé

**Déclencheur et prérequis.** Les forges ne répondent plus. Fatou dispose d’un état commun signé, des empreintes des autorités, de sa part d’annuaire et d’au moins une copie locale. Une panne de réseau et une disparition définitive sont indiscernables depuis son seul poste.

1. Fatou recense les copies encore disponibles. Elle propose une reprise du dernier état vérifiable sur un nouvel hébergement. Le constat cite la communauté, le dernier état, les adresses des miroirs, l’identifiant unique de l’opération et sa durée de validité.
2. Les autorités de secours prévues dans la charte valident le même constat. Chaque relais vérifie cette validation et signe sa transmission. Un pseudonyme et une clé publique reproduits dans un courriel, comme en [RA, l. 419][src-RA-419], ne prouvent pas la possession de la clé. Ne jamais accepter automatiquement une nouvelle racine.
3. Chaque destinataire vérifie le lien amont, la signature, le contexte et l’absence de révocation connue. Il relaie une seule fois par identifiant vers ses voisins aval et signale les échecs de distribution. L’absence de contact déclenche le canal de secours convenu, par exemple un échange direct de lots de 32.
4. Si deux reprises concurrentes existent, comparer les derniers états et leurs preuves. Aucune inscription et aucun résultat définitif tant que la divergence persiste. Si l’ancienne confiance est irrécupérable, proposer explicitement une nouvelle fondation 01b avec consentement de chaque membre.
5. Les membres comparent les dépôts rétablis, les droits et les scrutins ouverts. Réconcilier les lots non publiés avant de reprendre les décisions. Si des membres manquent, présenter la couverture réelle.

**Résultat vérifiable.** Un seul état de reprise reconnu ou une divergence clairement signalée, aucune réactivation automatique d’un sortant, aucun envoi en boucle et aucun transfert silencieux de mandat. Tester aussi le retour de l’ancienne forge et le cas où l’annuaire était désactivé.

<a id="i7"></a>

## I7 · P1 · Sortie et suspension ont des effets différents

- **38a.** Conserver la demande puis la confirmation explicite, avec annulation par défaut. Un second affichage ne doit pas confirmer la sortie. [L38a, l. 61–73][src-L38a-61-73] révoque la clé avant la notation réciproque. Préparer les éventuelles appréciations avant la confirmation ou accepter leur absence. L’acte de départ déclenche sans double effet la fin des rôles et des places, le retrait des jetons, l’annulation des demandes en attente et la réparation de l’annuaire. Maintenir les preuves historiques.
- **Bulletins en cours.** [M38a, l. 57][src-M38a-57] reprend la règle de [K38, l. 49][src-K38-49] et écarte les bulletins des scrutins ouverts alors que [L19, l. 62][src-L19-62] fige l’électorat. Formaliser l’exception en distinguant liste initiale et bulletins encore recevables. Pour les votes à échéance, je recommande de conserver les bulletins valides déjà reçus et interdire tout nouveau vote après sortie. Si la communauté préfère la règle de 38a, publier le motif d’exclusion individuel et son effet sur le quorum. Les décisions déjà closes restent stables.
- **40.** [L40, l. 68–72][src-L40-68-72] limite la suspension de cotisation aux scrutins ouverts ensuite et préserve la lecture. [M40, l. 57–59][src-M40-57-59] ajoute une sanction. Conserver des causes indépendantes, une compétence signée et une échéance par cause. Un paiement ne lève pas une sanction, un mandat échu pendant la suspension ne renaît pas. Tester le cas du dernier trésorier ou de la dernière autorité suspendue. Définir l’effet sur le vote permanent dans [V3](04-votes-et-selection.md).

[src-R01a-51-57]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-01a-fonder-une-communaut%C3%A9-%C3%A0-partir-de-rien.md?plain=1#L51-L57
[src-R01a-80]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-01a-fonder-une-communaut%C3%A9-%C3%A0-partir-de-rien.md?plain=1#L80
[src-R01b-55-65]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-01b-fonder-une-communaut%C3%A9-%C3%A0-partir-d-une-communaut%C3%A9-existante.md?plain=1#L55-L65
[src-L01b-95-105]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2001b%20Fonder%20communaut%C3%A9%20%C3%A0%20partir%20communaut%C3%A9%20existante.md?plain=1#L95-L105
[src-R02-51-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-02-rejoindre-une-communaut%C3%A9.md?plain=1#L51-L58
[src-RG-33-45]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L33-L45
[src-RG-89]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L89
[src-L02-140-169]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2002%20Rejoindre%20la%20communaut%C3%A9.md?plain=1#L140-L169
[src-R03a-55-59]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03a-admettre-un-candidat-en-mode-l%C3%A9ger.md?plain=1#L55-L59
[src-L03a-57-64]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2003a%20Admettre%20un%20candidat%20en%20mode%20l%C3%A9ger.md?plain=1#L57-L64
[src-R03a-81]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03a-admettre-un-candidat-en-mode-l%C3%A9ger.md?plain=1#L81
[src-R02-57]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-02-rejoindre-une-communaut%C3%A9.md?plain=1#L57
[src-R03b-58-61]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L58-L61
[src-L03b-68-77]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2003b%20Admettre%20un%20candidat%20en%20mode%20robuste.md?plain=1#L68-L77
[src-M38a-59]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-38a-quitter-la-communaut%C3%A9_MistralVibe.md?plain=1#L59
[src-R03b-59]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L59
[src-R03b-98]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L98
[src-R04b-97]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md?plain=1#L97
[src-L27b-45-68]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2027b%20Message%20priv%C3%A9%20Candidat%20-%20V%C3%A9rificateurs.md?plain=1#L45-L68
[src-R03b-63-69]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L63-L69
[src-L03b-94]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2003b%20Admettre%20un%20candidat%20en%20mode%20robuste.md?plain=1#L94
[src-R03b-68]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L68
[src-RA-470]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L470
[src-R04b-61]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md?plain=1#L61
[src-R04a-53-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-04a-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-l%C3%A9ger.md?plain=1#L53-L58
[src-R04a-76]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-04a-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-l%C3%A9ger.md?plain=1#L76
[src-R04b-56-65]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md?plain=1#L56-L65
[src-L04b-71-81]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2004b%20R%C3%A9inscription%20en%20mode%20robuste.md?plain=1#L71-L81
[src-M27b-46-60]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-27b-%C3%A9changer-des-messages-priv%C3%A9s-entre-un-candidat-et-ses-v%C3%A9rificateurs_MistralVibe.md?plain=1#L46-L60
[src-L27b-36-52]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2027b%20Message%20priv%C3%A9%20Candidat%20-%20V%C3%A9rificateurs.md?plain=1#L36-L52
[src-K04-45-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2004%20Retrouver%20sa%20qualit%C3%A9%20de%20membre%20apr%C3%A8s%20la%20perte%20de%20ses%20cl%C3%A9s.md?plain=1#L45-L51
[src-R04b-64]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md?plain=1#L64
[src-L27a-45-70]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2027a%20Message%20priv%C3%A9%20entre%20membres.md?plain=1#L45-L70
[src-L27b-47-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2027b%20Message%20priv%C3%A9%20Candidat%20-%20V%C3%A9rificateurs.md?plain=1#L47-L58
[src-R03c-49-53]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L49-L53
[src-R03b-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L56
[src-R03b-63]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L63
[src-L27b-169-173]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2027b%20Message%20priv%C3%A9%20Candidat%20-%20V%C3%A9rificateurs.md?plain=1#L169-L173
[src-L27b-50]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2027b%20Message%20priv%C3%A9%20Candidat%20-%20V%C3%A9rificateurs.md?plain=1#L50
[src-R03b-65-67]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L65-L67
[src-K03-48]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2003%20Admettre%20un%20candidat.md?plain=1#L48
[src-RG-88]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L88
[src-R03c-49-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L49-L51
[src-RG-93]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L93
[src-RA-435]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L435
[src-R03c-57-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L57-L58
[src-L38b-53-74]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2038b%20Quitter%20Annuaire%20Distribu%C3%A9.md?plain=1#L53-L74
[src-M38b-55-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-38b-quitter-la-communaut%C3%A9-lorsque-l-annuaire-distribu%C3%A9-est-actif_MistralVibe.md?plain=1#L55-L56
[src-L03c-205-254]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2003c%20Accueil%20Annuaire%20Distribu%C3%A9.md?plain=1#L205-L254
[src-L38b-110-129]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2038b%20Quitter%20Annuaire%20Distribu%C3%A9.md?plain=1#L110-L129
[src-R03c-101]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L101
[src-RA-419]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L419
[src-L38a-61-73]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2038a%20Quitter%20communaut%C3%A9.md?plain=1#L61-L73
[src-M38a-57]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-38a-quitter-la-communaut%C3%A9_MistralVibe.md?plain=1#L57
[src-K38-49]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Sc%C3%A9nario%2038%20Quitter%20la%20communaut%C3%A9.md?plain=1#L49
[src-L19-62]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2019%20Vote%20amendements%20Jugement%20Majoritaire.md?plain=1#L62
[src-L40-68-72]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2040%20Suspendre%20r%C3%A9tablir%20droits%20membre.md?plain=1#L68-L72
[src-M40-57-59]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-40-suspendre-et-r%C3%A9tablir-les-droits-d-un-membre_MistralVibe.md?plain=1#L57-L59
