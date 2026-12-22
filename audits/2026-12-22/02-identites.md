# Identité, confidentialité et droit de copie

[Retour au bilan](README.md) · [Annuaire et reprise](04-architecture.md#i6) · [Recette](05-recette.md)

Le premier choix d’architecture est de décider **quelles données chaque personne reçoit réellement**. Un contrôle d’affichage, un droit de dépôt, le droit de lire les octets et le droit de les transmettre sont quatre décisions différentes. La distinction vaut aussi pour les anciennes versions, les pièces jointes, les index et les exports.

<a id="i2"></a>

## I2 · Le périmètre du dépôt public reste indéterminé

Chloé clone le dépôt avant admission. Elle ne doit consulter que les contenus publics. Le glossaire décrit un candidat sans accès aux contenus et un dépôt intégralement copié par les membres. Une journaliste peut recevoir une copie pour vérifier un scrutin et exporter des mentions par pseudonyme. Ce même dépôt porte les fiches, les listes de contacts, les messages chiffrés et les priorités individuelles. La « partie publique » mentionnée en 51 n’a ni inventaire ni format de livraison. [02, l. 53–58][src-02-53-58] · [Glossaire, l. 33–45][src-G-33-45] · [Glossaire, l. 97–108][src-G-97-108] · [51, l. 35–51][src-51-35-51]

**Matrice proposée pour la recette.** Les périmètres ci-dessous sont des hypothèses restrictives à faire approuver. Chaque ligne doit être vérifiée sur l’ensemble des fichiers et versions livrés.

| Destinataire | Ce dont il a besoin | Ce qui doit rester hors de la copie par défaut |
| --- | --- | --- |
| Visiteur ou personne avant candidature | Notice publique, charte, modalités d’adhésion, références permettant de vérifier leur origine | Registre complet des membres, candidatures, notes, messages et travaux internes |
| Candidat en vérification | Son dossier, état et canal réservé aux vérificateurs désignés | Dossiers des autres candidats, listes de messages internes, droits de vote |
| Vérificateur d’identité | Justificatifs strictement requis pendant la vérification qui lui est confiée | Pièces des autres dossiers, diffusion durable à la communauté |
| Membre sans rôle dans un groupe | Contenus publiés, décisions et informations que la charte rend explicitement visibles | Brouillons personnels, pièces civiles, discussions dont l’accès lui est refusé |
| Modérateur ou contrôleur | Version assignée, contexte et critères applicables pour la durée du mandat | Accès général aux dossiers privés et aux autres groupes |
| Communauté liée | Versions finales désignées par le lien de 07 | Votes, discussions, dossiers d’admission et droits de contribution |
| Tiers auditeur | Règles, versions, liste électorale limitée aux informations nécessaires, preuves et résultat du scrutin concerné | Fiches complètes, courriels, réputation, messagerie et autres scrutins |

Pour le tiers, énumérer les garanties que permet chaque export. Si les pièces pour vérifier l’électorat ne peuvent pas être diffusées, rendre explicite la différence entre un recomptage des bulletins publiés et une vérification des habilitations. Un rapport qui montre seulement des pseudonymes ne démontre pas l’unicité des personnes. La fiche 51 reconnaît cette limite.

<a id="i3"></a>

## I3 · Une candidature nouvelle et la reprise d’un dossier suivent des règles opposées

1. **Entrée.** Le contrôle commun de 02 rejette un pseudonyme déjà pris et exige l’unicité de l’empreinte en mode robuste. La voie B de 03b requiert précisément les deux informations dans le même enregistrement. 01b y renvoie pour les membres conservés. Choisir la branche avant le contrôle d’unicité et distinguer un dossier reçu d’une fiche `applied` déjà fusionnée. 03a et 03b présupposent cette fiche puis redécrivent le dépôt initial. [02, l. 56–58][src-02-56-58] · [03a, l. 47–59][src-03a-47-59] · [03b, l. 48–61][src-03b-48-61] · [01b, l. 58–60][src-01b-58-60]
2. **Quarantaine.** À l’instant exact de fin, la durée de sortie n’est plus « inférieure » au délai. A peut donc accepter un autre pseudonyme, sous réserve des autres conditions. B exige une durée strictement supérieure et refuse encore l’ancien. 38a décrit les deux retours au terme du délai. Proposer une seule date de réadmission, avec interdiction avant cette date et autorisation à partir de celle-ci. Écrire la règle pour six mois calendaires, les fins de mois et le fuseau. [03b, l. 58–59][src-03b-58-59] · [38a, l. 49][src-38a-49] · [38a, l. 60][src-38a-60] · [Glossaire, l. 93][src-G-93]
3. **Retour après une première réadmission.** Si un ancien enregistrement est conservé après retour sous un autre pseudonyme par A, B ne précise pas le contrôle des autres enregistrements actifs pour la même personne. Spécifier la clôture des anciennes possibilités de reprise et une décision unique par dossier. Contrôler à la validation finale les candidatures concurrentes. [03b, l. 59–69][src-03b-59-69]
4. **Identité civile.** Un homonyme né le même jour peut partager le triplet d’un autre membre. Une même personne peut avoir eu plusieurs noms légaux. Documenter les conventions de saisie, les rectifications, la résolution humaine d’une ambiguïté et la voie d’appel sans transfert automatique de compte. Les vérificateurs vérifient les justificatifs. La seule correspondance du triplet ne démontre pas une bijection entre personnes et comptes. [Glossaire, l. 99–101][src-G-99-101] · [03b, l. 65–68][src-03b-65-68]
5. **Mode léger.** La preuve d’humanité est un prérequis sans critères de validation ni alternative accessible décrite. 04a délivre une nouvelle dotation et laisse l’ancien compte inscrit. Documenter le devenir des anciens droits, jetons et sièges dans l’annuaire et leur poids dans les quorums. Ne promettre aucune garantie d’unicité individuelle dans ce mode. [03a, l. 49–60][src-03a-49-60] · [04a, l. 53–58][src-04a-53-58] · [Présentation, l. 220–223][src-P-220-223]

<a id="i4"></a>

## I4 · Bob ne peut pas commencer la vérification après la perte de ses clés

**Contradiction d’ordre.** Bob n’a plus son appareil ni sa phrase de secours. L’étape 5 de 04b appelle les messages de 27b. Celle-ci exige une clé de chiffrement connue, la signature du candidat puis sa capacité à lire les réponses. Les nouvelles clés de Bob apparaissent seulement à l’étape 7, après le succès. Le scénario d’une première candidature fonctionne sur ce point grâce à 02. La reprise n’a pas cet amorçage. [04b, l. 48–64][src-04b-48-64] · [27b, l. 46–60][src-27b-46-60] · [02, l. 55][src-02-55]

**Correction proposée.** Distinguer une identité de dossier temporaire, limitée à l’échange avec les vérificateurs, des droits du compte. Relier dossier, ancien compte et demande de remplacement. Après succès, activer les nouveaux droits et révoquer les anciens dans une seule décision datée. Sur échec, conserver le compte inchangé, fermer le canal et définir le départ du délai de 60 jours. Documenter le cas d’avis partagés, la concurrence entre deux dossiers, la perte d’un appareil retrouvé pendant la vérification et le traitement des opérations en attente.

La reprise doit conserver l’ancienne dotation. Le renvoi à 03b ne doit pas exécuter une nouvelle attribution de sept jetons. Après perte du téléphone, prévenir les membres aval met à jour leur copie de la clé de Bob. Sa propre part locale, avec les adresses de ses contacts aval, doit aussi être reconstruite. [03b, l. 70][src-03b-70] · [04b, l. 62–65][src-04b-62-65] · [03c, l. 51][src-03c-51]

<a id="i5"></a>

## I5 · Le dossier de vérification laisse plusieurs traces

| Objet | Constat documentaire | Exigence à préciser |
| --- | --- | --- |
| Triplet et droits du candidat | 03b exclut le transit par les dépôts et n’accorde que la réception. 27b impose à l’application du candidat d’y déposer un message chiffré par vérificateur. | Dire explicitement si la promesse concerne le texte en clair ou tout stockage. Autoriser les seuls échanges nécessaires et établir leur lien avec le même dossier. [03b, l. 56][src-03b-56] · [03b, l. 63–64][src-03b-63-64] · [27b, l. 54–59][src-27b-54-59] |
| Relecture et disparition | 27b permet une relecture par Chloé puis lui cache le message. L’application de Chloé doit supprimer les messages en sortie de vérification, avec persistance reconnue dans l’historique. | Séparer visibilité, destinataires et conservation. Prévoir la clôture même si Chloé ne se reconnecte jamais après refus. [27b, l. 55–61][src-27b-55-61] · [27b, l. 87][src-27b-87] |
| Pièces d’identité | Une copie partielle est envoyée à chaque vérificateur par courriel. La destruction par le destinataire est demandée. | Définir les champs indispensables, le canal, les durées, les autres copies, les responsables et la trace de fin de traitement sans joindre la pièce au journal. [03b, l. 65–71][src-03b-65-71] |
| Messages et annuaire | Le résumé annonce seulement une existence et une taille. Les procédures d’annuaire utilisent également expéditeur, destinataire et date. | Spécifier ce que conserve chaque acteur. Un envoi ne démontre ni réception ni mise à jour de la part privée. [Analyse, l. 354][src-A-354] · [27a, l. 53–57][src-27a-53-57] · [03c, l. 72–73][src-03c-72-73] · [38b, l. 68–70][src-38b-68-70] |
| Profil et engagements | Le profil KR autorise la publication du nom. Les jetons numérotés et les jugements sont attribuables au pseudonyme. La note décroît, les avis subsistent. | Corriger les affirmations générales d’absence d’identité et documenter les conséquences d’un dévoilement volontaire sur les anciens actes. [39, l. 43–49][src-39-43-49] · [Glossaire, l. 96–104][src-G-96-104] · [30a, l. 60–61][src-30a-60-61] · [30b, l. 53][src-30b-53] · [45, l. 92][src-45-92] |

**Choix recommandé pour le prototype.** N’utiliser que des identités fictives. Pour une future communauté réelle, étudier un canal à durée limitée hors historique partagé pour les pièces, le triplet et les coordonnées. Conserver dans le registre commun uniquement les attestations et les données de décision dont la nécessité est démontrée. La conservation du registre d’unicité mérite sa propre justification.

### Points à instruire si le RGPD s’applique

Le pseudonymat n’établit pas l’anonymat lorsque les données peuvent être rattachées à une personne. Les rapprochements entre profil, avis, votes et historique sont particulièrement pertinents ici. [CNIL, anonymisation et pseudonymisation](https://www.cnil.fr/fr/technologies/lanonymisation-de-donnees-personnelles)

- Pour chaque finalité, identifier les responsables et prestataires, le fondement juridique, les seules données nécessaires, les lecteurs et les durées. Si le traitement révèle notamment des opinions politiques ou une appartenance syndicale, instruire aussi les conditions de l’article 9. L’exception applicable à certains organismes sans but lucratif comporte des conditions particulières pour les communications externes. [RGPD, articles 5, 6 et 9](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre2)
- Prévoir l’information avant publication, le point de contact et le traitement des demandes de rectification et d’effacement, y compris les motifs et exceptions applicables, les copies détenues et les limites techniques. La démission et le masquage ne traitent pas à eux seuls ces demandes. [RGPD, articles 12 à 19](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre3)
- Examiner les accès par défaut, les responsabilités entre communautés et hébergeurs, les sauvegardes et la gestion d’incident. Documenter l’évaluation du risque et conduire une analyse d’impact avant le traitement s’il est susceptible d’engendrer un risque élevé. [RGPD, chapitre IV](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4) · [CNIL, analyse d’impact](https://www.cnil.fr/fr/ce-quil-faut-savoir-sur-lanalyse-dimpact-relative-la-protection-des-donnees-aipd)

Ces questions nécessitent le contexte du déploiement et une validation juridique. Cet audit de conception ne conclut ni à la conformité ni à une infraction.

<a id="i7"></a>

## I7 · Suspension, démission et mandats

**Ce qui est acquis.** La démission confirmée révoque la clé, retire les jetons et les bulletins des scrutins ouverts et préserve les résultats clos. La suspension de cotisation maintient la lecture et la contribution, suspend les mandats et exclut le membre des nouveaux scrutins. [38a, l. 54–61][src-38a-54-61] · [40, l. 53–60][src-40-53-60]

**Ce qui reste à décrire.** Pour un vote présent avant expiration, définir si le bulletin reste compté, si la personne peut le remplacer et si elle demeure au dénominateur. Décliner la règle pour un jeton déjà affecté, un jugement permanent, le tirage au sort et une cosignature attendue. Cumuler indépendamment cotisation et sanction. Le renouvellement de l’une ne doit pas lever l’autre. Spécifier le mandat permettant à l’application de paiement d’écrire, son remplacement et la correction d’un paiement annulé. [40, l. 81][src-40-81]

Le départ de la communauté révoque la clé avant les sorties de groupes. La notation de 45 suppose des écrits signés dans les deux sens. Prévoir que les autres puissent apprécier le travail accompli sans attendre une signature devenue impossible. Un ancien membre ne doit pas retrouver de droits par une file d’attente restée ouverte. [38a, l. 56–58][src-38a-56-58] · [15, l. 56–57][src-15-56-57] · [45, l. 47–55][src-45-47-55]

<a id="a4"></a>

## A4 · La copie peut étendre le cercle des lecteurs

Une candidate en attente ne peut pas lire les arguments. Après refus, 44 lui permet de repartir d’une copie. 22 autorise tout membre à copier l’historique complet avec messages et votes. 24 garde le fil dans les copies. L’observateur, lui, peut déjà argumenter. Les droits dépendent donc à la fois du rôle et de l’état de candidature. [15, l. 55][src-15-55] · [44, l. 55][src-44-55] · [22, l. 46–56][src-22-46-56] · [24, l. 50][src-24-50] · [Glossaire, l. 153][src-G-153]

**Arbitrage à rendre explicite.** Soit ces discussions sont communes à tous les membres et l’interdiction en 15 doit être revue, soit la duplication remet uniquement le texte accessible, sa version, sa provenance et les crédits autorisés. Je recommande la seconde option pour les groupes à accès limité. Distinguer en outre anciens scrutins archivés et scrutins actifs du nouveau groupe.

Le lien de 07 est directionnel et limité aux documents publiés. Le retrait doit interrompre les livraisons futures. Prétendre rappeler les copies déjà distribuées serait incohérent avec le modèle. Vérifier aussi l’absence de propagation implicite de A vers C lorsque B est liée à C. Toute nouvelle communauté fondée par copie demande le même examen [I1](04-architecture.md#i1). [07, l. 54–60][src-07-54-60] · [01b, l. 55–65][src-01b-55-65]

[src-02-53-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-02-rejoindre-une-communaut%C3%A9.md?plain=1#L53-L58
[src-G-33-45]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L33-L45
[src-G-97-108]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L97-L108
[src-51-35-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2051%20Faire%20v%C3%A9rifier%20un%20scrutin%20par%20un%20tiers.md?plain=1#L35-L51
[src-02-56-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-02-rejoindre-une-communaut%C3%A9.md?plain=1#L56-L58
[src-03a-47-59]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03a-admettre-un-candidat-en-mode-l%C3%A9ger.md?plain=1#L47-L59
[src-03b-48-61]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L48-L61
[src-01b-58-60]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-01b-fonder-une-communaut%C3%A9-%C3%A0-partir-d-une-communaut%C3%A9-existante.md?plain=1#L58-L60
[src-03b-58-59]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L58-L59
[src-38a-49]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38a-quitter-la-communaut%C3%A9.md?plain=1#L49
[src-38a-60]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38a-quitter-la-communaut%C3%A9.md?plain=1#L60
[src-G-93]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L93
[src-03b-59-69]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L59-L69
[src-G-99-101]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L99-L101
[src-03b-65-68]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L65-L68
[src-03a-49-60]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03a-admettre-un-candidat-en-mode-l%C3%A9ger.md?plain=1#L49-L60
[src-04a-53-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-04a-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-l%C3%A9ger.md?plain=1#L53-L58
[src-P-220-223]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L220-L223
[src-04b-48-64]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md?plain=1#L48-L64
[src-27b-46-60]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-27b-%C3%A9changer-des-messages-priv%C3%A9s-entre-un-candidat-et-ses-v%C3%A9rificateurs.md?plain=1#L46-L60
[src-02-55]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-02-rejoindre-une-communaut%C3%A9.md?plain=1#L55
[src-03b-70]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L70
[src-04b-62-65]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md?plain=1#L62-L65
[src-03c-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L51
[src-03b-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L56
[src-03b-63-64]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L63-L64
[src-27b-54-59]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-27b-%C3%A9changer-des-messages-priv%C3%A9s-entre-un-candidat-et-ses-v%C3%A9rificateurs.md?plain=1#L54-L59
[src-27b-55-61]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-27b-%C3%A9changer-des-messages-priv%C3%A9s-entre-un-candidat-et-ses-v%C3%A9rificateurs.md?plain=1#L55-L61
[src-27b-87]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-27b-%C3%A9changer-des-messages-priv%C3%A9s-entre-un-candidat-et-ses-v%C3%A9rificateurs.md?plain=1#L87
[src-03b-65-71]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L65-L71
[src-A-354]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L354
[src-27a-53-57]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-27a-envoyer-un-message-priv%C3%A9-%C3%A0-un-autre-membre-de-la-communaut%C3%A9.md?plain=1#L53-L57
[src-03c-72-73]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L72-L73
[src-38b-68-70]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38b-quitter-la-communaut%C3%A9-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L68-L70
[src-39-43-49]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2039%20G%C3%A9rer%20son%20profil.md?plain=1#L43-L49
[src-G-96-104]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L96-L104
[src-30a-60-61]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30a-prioriser-un-probl%C3%A8me.md?plain=1#L60-L61
[src-30b-53]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30b-porter-un-jugement-sur-une-proposition-d-action.md?plain=1#L53
[src-45-92]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-45-appr%C3%A9cier-le-comportement-coop%C3%A9ratif-de-ses-pairs-%C3%A0-la-sortie-d-un-groupe.md?plain=1#L92
[src-38a-54-61]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38a-quitter-la-communaut%C3%A9.md?plain=1#L54-L61
[src-40-53-60]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-40-suspendre-et-r%C3%A9tablir-les-droits-d-un-membre.md?plain=1#L53-L60
[src-40-81]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-40-suspendre-et-r%C3%A9tablir-les-droits-d-un-membre.md?plain=1#L81
[src-38a-56-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38a-quitter-la-communaut%C3%A9.md?plain=1#L56-L58
[src-15-56-57]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-15-rejoindre-ou-quitter-un-groupe-de-travail.md?plain=1#L56-L57
[src-45-47-55]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-45-appr%C3%A9cier-le-comportement-coop%C3%A9ratif-de-ses-pairs-%C3%A0-la-sortie-d-un-groupe.md?plain=1#L47-L55
[src-15-55]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-15-rejoindre-ou-quitter-un-groupe-de-travail.md?plain=1#L55
[src-44-55]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-44-admettre-ou-exclure-un-participant-par-un-vote-du-groupe.md?plain=1#L55
[src-22-46-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-22-dupliquer-le-contenu-g%C3%A9n%C3%A9r%C3%A9-par-un-groupe-de-travail.md?plain=1#L46-L56
[src-24-50]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2024%20Discuter%20d%27un%20contenu.md?plain=1#L50
[src-G-153]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L153
[src-07-54-60]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-07-relier-deux-communaut%C3%A9s.md?plain=1#L54-L60
[src-01b-55-65]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-01b-fonder-une-communaut%C3%A9-%C3%A0-partir-d-une-communaut%C3%A9-existante.md?plain=1#L55-L65
