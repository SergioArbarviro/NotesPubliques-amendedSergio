# Audit rKA 02-identites : analyse des réponses

**Objet :** examiner les réponses apportées à la fiche Astra `02-identites.md`, relever leurs manques ou erreurs, expliquer en langage clair les observations incomprises et comparer les solutions possibles.

**Date de l’analyse :** 29 décembre 2026.  
**Portée :** analyse de la spécification seulement. Aucun texte de rKA n’a été modifié et rien n’a été publié sur GitHub.

## Question

Les réponses de Laurent lèvent-elles les objections de la fiche `02-identites.md` ? Lorsque la réponse indique ne pas comprendre l’objection, que demande précisément l’audit et quelle solution serait la plus cohérente avec le reste de rKA ?

## Synthèse exécutive

1. **Plusieurs réponses affirmant que la contradiction n’existe pas sont contredites par les textes actuels.** C’est notamment le cas du contrôle d’unicité du scénario 02, de l’impossibilité alléguée d’un second compte après une réadmission par la voie A, du rôle du scénario 46a et de l’existence d’un observateur dans le Glossaire.
2. **Le point le plus structurant est I2.** Si une candidate clone avant son admission un dépôt public qui contient aussi des contenus réservés aux membres, masquer ces contenus dans l’interface ne les rend pas confidentiels. Il faut choisir une architecture de dépôts et spécifier qui reçoit quels fichiers, quelles versions, quel historique et quels exports.
3. **La réadmission robuste nécessite un invariant explicite :** au plus un compte actif par hashcode. Les voies A et B, telles qu’elles sont actuellement écrites, permettent une succession A puis B sur deux enregistrements différents.
4. **La reprise 04b est améliorée, mais pas encore amorçable de bout en bout.** Générer les nouvelles clés localement ne dit pas comment les vérificateurs authentifient et utilisent la nouvelle clé publique avant la transition finale. La part locale perdue de l’Annuaire Distribué doit également être reconstruite.
5. **La réponse RGPD doit être reformulée.** Le chiffrement et le pseudonymat réduisent les risques, mais ne transforment pas les données en données anonymes et ne démontrent pas, à eux seuls, la conformité au RGPD. La CNIL distingue explicitement pseudonymisation et anonymisation. ([CNIL, Identifier les données personnelles](https://www.cnil.fr/fr/identifier-les-donnees-personnelles), [CNIL, L’anonymisation de données personnelles](https://www.cnil.fr/fr/technologies/lanonymisation-de-donnees-personnelles))
6. **Certaines réponses sont partiellement ou totalement fondées.** Les 180 jours avec terme inclus forment une règle cohérente si c’est le choix voulu ; ne plus noter un démissionnaire est défendable ; les copies déjà distribuées ne peuvent pas être rappelées ; et un lien entre communautés ne doit pas être transitif automatiquement.
7. **La priorité n’est donc pas d’ajouter des assertions générales, mais de trancher des règles testables :** machine d’état des candidatures, unicité active, distribution des clés, rétention des données, bulletins lors d’une suspension et périmètre des copies.

### Appréciation globale, point par point

| Point | Appréciation de la réponse | Motif principal |
|---|---|---|
| I2, périmètre des dépôts | Insuffisante | Un choix de visibilité général ne définit pas les octets, l’historique, les métadonnées et les exports ; le masquage n’est pas du chiffrement. |
| I3.1, contrôle initial | À corriger | Le scénario 02 actuel contrôle bien le pseudonyme et le hashcode. |
| I3, quarantaine | Partielle | La borne actuelle est cohérente si le terme est inclus, mais B n’utilise pas une inégalité large. |
| I3.2, retour après réadmission | À corriger | A n’implique pas l’absence du hashcode dans tous les enregistrements ; A puis B peut créer deux comptes actifs. |
| I3.3, identité civile | Partielle | Le risque est assumé explicitement, mais la prise de compte, les anciens noms et le recours ne sont pas traités. |
| I3.4, mode léger | Insuffisante | Le scénario 46a évince d’un groupe, pas de la communauté ; la preuve d’humanité reste indéfinie. |
| I4, perte des clés en mode robuste | Partielle | La génération anticipée aide, mais la distribution authentifiée de la nouvelle clé et la part locale restent à spécifier. |
| I5, traces et confidentialité | Insuffisante | Le transit chiffré est clarifié, mais les contradictions de conservation, de suppression et de métadonnées subsistent. |
| RGPD | À reformuler | « Pseudonymat donc conformité pleine » est une conclusion non démontrable. |
| I7, suspension et départ | Partielle | L’expression incomprise désigne un cas précis ; le choix sur la notation doit être propagé et les files d’attente traitées. |
| A4, copie et liens | Insuffisante, avec un point juste sur 07 | Les droits de copie restent contradictoires ; le retrait d’un lien ne peut pas garantir l’impossibilité de tout nouveau téléchargement. |

## Méthode et limites

Trois états ont été distingués :

- **le snapshot audité**, identifié par le commit `2e09c7633918a1cfa026f7e8532349eecc970d92`, auquel renvoient les liens de lignes de la fiche Astra ;
- **les réponses en italique**, telles qu’elles figurent dans la fiche 02-identites. ([Fiche Astra 02-identites](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/master/audits/2026-12-22/02-identites.md))
- **la version `master` consultée le 29 décembre 2026**, utilisée pour vérifier si un amendement ultérieur lève réellement l’objection.

Chaque réponse a été évaluée selon quatre critères : exactitude factuelle, couverture de toute l’observation, caractère opposable dans une spécification et possibilité d’écrire un test de recette. Les recommandations sont distinguées des faits : lorsqu’une solution est proposée ici, il s’agit d’un arbitrage recommandé, pas d’une règle déjà présente dans rKA.

Limites : cette analyse ne vérifie pas une implémentation logicielle, ne préjuge pas des prochains commits et ne constitue pas un avis juridique. Les questions RGPD dépendent du déploiement réel, des responsables de traitement et des prestataires.

## I2 · Le périmètre du dépôt public reste indéterminé

### Ce que la réponse établit utilement

La réponse propose une règle simple : le contenu a la visibilité du dépôt, sauf exceptions explicitement chiffrées ou masquées. C’est un début de politique de publication. Elle ne suffit toutefois pas à répondre à l’audit, qui demande quelles données chaque destinataire **reçoit réellement**.

### Faiblesses et erreurs

1. **Le clone avant admission est un accès aux octets, pas seulement un droit d’affichage.** Le scénario 02 actuel clone le dépôt avant l’admission, puis interdit à la candidate de lire les contenus non publics. Si le dépôt cloné est public et contient ces contenus en clair, une personne peut les lire avec Git ou un autre client, indépendamment de l’interface rKA. ([Scénario 02, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-02-rejoindre-une-communaut%C3%A9.md))
2. **Un contenu masqué n’est pas chiffré.** Le scénario 28 dit expressément que masquer n’efface pas, que le contenu reste dans l’historique et que son auteur conserve sa visibilité. La réponse I2 le range donc à tort parmi les contenus spécifiquement chiffrés. ([Scénario 28, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-28-signaler-un-contenu-et-le-faire-juger.md))
3. **Le chiffrement ne fait pas disparaître les autres traces.** Un message chiffré laisse un fichier chiffré, une signature, une destination, une date, une taille et éventuellement d’autres métadonnées. Ces éléments peuvent rester dans l’historique même après suppression du fichier dans la version courante. ([Scénario 27a, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-27a-envoyer-un-message-priv%C3%A9-%C3%A0-un-autre-membre-de-la-communaut%C3%A9.md))
4. **La réponse ne distingue toujours pas quatre droits :** afficher dans l’application, posséder les octets, lire l’historique et redistribuer ou exporter. Elle ne couvre pas non plus les index, anciennes versions, pièces jointes et exports d’audit.

### Explication en langage clair

Imaginons un coffre numérique public. L’application peut refuser d’afficher une porte à Chloé, mais si Chloé possède une copie du coffre et sait l’ouvrir avec Git, l’interdiction d’affichage ne protège pas ce qui se trouve derrière la porte. Pour être confidentiel, un contenu doit soit ne pas se trouver dans le dépôt qu’elle clone, soit être chiffré pour d’autres destinataires, sans clé accessible à Chloé, avec un traitement explicite des métadonnées et de l’historique.

### Solutions possibles

| Architecture | Fonctionnement | Avantage | Limite |
|---|---|---|---|
| Dépôt public minimal | Le dépôt clonable ne contient que notice, charte et contenus réellement publics ; les données de membres sont ailleurs. | Plus simple à rendre sûr avant admission. | Plusieurs dépôts ou canaux à synchroniser. |
| Dépôt unique restreint | Une notice publique séparée permet la candidature ; le clone complet n’est possible qu’après admission. | Conserve un dépôt de communauté unique. | Amorçage plus complexe et contrôle strict de la forge. |
| Hybride, recommandé pour un déploiement avec données réelles | Notice publique minimale, dépôt de membres restreint et canal temporaire séparé pour la vérification. | Sépare clairement publicité, admission et confidentialité des pièces. | Architecture et matrice de droits plus longues à spécifier. |

Quelle que soit l’option, la matrice proposée par l’audit est une bonne base. Elle doit être complétée par les colonnes **fichier ou catégorie**, **version courante**, **historique**, **métadonnées et index**, **export** et **redistribution**. Pour un tiers auditeur, il faut aussi distinguer le recomptage de bulletins publiés de la vérification des habilitations : des pseudonymes seuls ne prouvent pas l’unicité des personnes.

**Avis :** pour un prototype, manipuler des identités fictives et commencer par un dépôt public minimal est le choix le moins risqué. Si des données réelles sont envisagées, l’architecture hybride et une matrice de recette sont préférables à une phrase générale sur la publicité du dépôt.

## I3.1 · Une candidature nouvelle et une reprise suivent des règles opposées

### La réponse est factuellement inexacte

Le scénario 02 actuel, étape 7, demande bien : « preuve d’humanité, unicité du pseudonyme et, en mode robuste, unicité du hashcode ». L’affirmation selon laquelle aucune vérification du pseudonyme n’aurait lieu dans le scénario 02 ne correspond donc ni au snapshot cité ni à la version actuelle consultée. ([Scénario 02, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-02-rejoindre-une-communaut%C3%A9.md))

Le scénario 03b répète ensuite le dépôt et les propositions A/B. Or B accepte précisément un pseudonyme et un hashcode déjà présents dans le même enregistrement. Le contrôle générique d’unicité de 02 peut donc refuser une reprise que B doit autoriser. ([Scénario 03b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md))

### Explication en langage clair

Deux portiers appliquent des règles différentes au même dossier. Le premier dit : « ce pseudonyme ou ce hashcode existe déjà, je refuse ». Le second dit : « s’ils existent dans le même ancien enregistrement, c’est justement une reprise, j’accepte ». Tant que les deux portiers existent, la contradiction demeure.

### Solution recommandée

- Limiter 02 à la recevabilité technique : schéma, signature, clé racine et création de la fiche `applied`.
- Confier le choix A/B à 03a ou 03b, sous forme de **transition de la même fiche**, sans second dépôt initial.
- Refaire les contrôles d’unicité et de concurrence à la fusion finale, car l’état du dépôt peut avoir changé pendant la vérification.

Une alternative est de faire appliquer à 02 exactement les mêmes règles A/B que 03b. C’est possible, mais cela duplique la logique et augmente le risque de divergence. La première option est plus simple à tester.

## I3 · La quarantaine et sa borne exacte

### Ce qui est maintenant cohérent

La version actuelle retient 180 jours. A exclut les hashcodes des membres actifs et des départs depuis une durée **inférieure ou égale** à 180 jours ; B exige une durée **strictement supérieure** à 180 jours. À exactement 180 jours, les deux voies sont donc fermées. ([Scénario 03b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md), [Scénario 38a, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38a-quitter-la-communaut%C3%A9.md))

Ce n’est pas une contradiction si la règle voulue est : **« la réadmission est interdite jusqu’au terme inclus, puis possible après ce terme »**. En revanche, la réponse disant que les amendements utilisent des « inégalités larges » est inexacte pour B, qui utilise une inégalité stricte.

### Ce qu’il reste à écrire

- L’instant de départ : date et heure de la transition de démission effectivement fusionnée.
- Le fuseau et la convention de durée : 180 périodes de 24 heures ou une autre règle de calendrier.
- La source de temps opposable dans un système distribué, point que les scénarios actuels laissent encore ouvert.
- Une règle unique formulée dans le Glossaire et reprise sans variation dans 03b et 38a.

**Tests minimaux :** à 179 jours et 23 h 59 min 59 s, à exactement 180 jours et juste après. Le choix de 180 jours supprime la difficulté des « six mois calendaires » et des fins de mois, mais pas celle de l’horloge.

## I3.2 · Retour après une première réadmission

### Pourquoi l’argument de la réponse ne tient pas

La réponse affirme que A implique que le hashcode est absent de tous les enregistrements. Or A ne vise que les membres actifs et les départs récents. Un ancien enregistrement hors quarantaine peut donc subsister. Le scénario 38a actuel dit même qu’après le délai Bob peut revenir soit sur son ancien enregistrement par B, soit avec un nouveau pseudonyme et une nouvelle identité par A. ([Scénario 38a, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38a-quitter-la-communaut%C3%A9.md))

### Exemple de double compte

1. Bob possède l’enregistrement `P`, avec le hashcode `H`, et démissionne.
2. Juste après le terme des 180 jours, Bob utilise A avec un nouveau pseudonyme `Q`. A est accepté, car `H` n’appartient plus à un membre actif ni à un départ récent. L’ancien enregistrement `P` existe toujours.
3. Bob, ou une personne capable de produire le même triplet, utilise ensuite B sur `P`. B redevient possible puisque la quarantaine est dépassée et que le couple pseudonyme/hashcode correspond.
4. Sans clôture de l’autre possibilité, `P` et `Q` peuvent devenir deux comptes actifs pour le même hashcode.

### Solution recommandée

Poser l’invariant : **« à tout instant, au plus un enregistrement actif par hashcode »**. Lors d’une admission par A, clôturer toutes les autres possibilités de reprise associées à ce hashcode. Lors d’une admission par B, clôturer les candidatures A concurrentes. Conserver les anciens enregistrements pour l’historique ne doit pas laisser leurs transitions de réactivation ouvertes.

Les contrôles doivent être refaits à la fusion finale. Tests prioritaires : A puis B séquentiels, A et B simultanés sur deux répliques, même hashcode avec deux pseudonymes et deux fusions concurrentes.

## I3.3 · Identité civile et collision du triplet

### Le risque ne se limite pas à deux comptes

Le scénario le plus grave est une **prise de compte** lors d’une reprise. Une personne qui connaît le pseudonyme public et produit le même triplet obtient le même hashcode. Si elle présente sa propre pièce d’identité portant exactement les mêmes nom, prénoms et date de naissance, les vérificateurs peuvent constater une concordance trompeuse entre le triplet déclaré et le document présenté. En 04b, une validation de la reprise fondée sur cette concordance pourrait alors révoquer l’ancienne clé et transférer le compte. ([Scénario 04b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md), [Scénario 03b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md))

Dire que le cas est « extrêmement peu probable » est un choix de risque possible pour une version 1, mais la probabilité dépend de la population et n’est pas démontrée par la variété européenne des prénoms. L’impact justifie au minimum une procédure d’ambiguïté et un recours.

### Les autres lacunes de la réponse

- Demander tous les noms figurant sur le document **actuel** ne couvre pas nécessairement tous les anciens noms légaux.
- Un changement de nom après l’inscription peut faire échouer 04b ou 01b, puisque le triplet doit être fourni à nouveau.
- L’ordre des noms, les prénoms composés, les accents, la transcription latine et le format de date ne sont pas normalisés.
- Le hash d’un triplet à faible entropie n’est pas un secret : une personne qui connaît ou devine les champs peut le recalculer. Le hachage ne démontre ni unicité ni anonymat.

### Solutions possibles

| Niveau | Mesures | Avis |
|---|---|---|
| Minimum pour la v1 | Documenter la normalisation, la limitation assumée, l’arbitrage humain et l’appel ; ne jamais transférer un compte sur la seule correspondance du hash. | Indispensable, mais laisse un risque de prise de compte. |
| Reprise plus sûre | Notification sur l’ancien canal, délai avant révocation et possibilité d’opposition ; attestations liant explicitement le dossier et la nouvelle clé. | Recommandé pour 04b. |
| Modèle d’identité plus robuste | Conserver les anciens noms et alias, ou utiliser un identifiant interne stable qui ne dépende pas uniquement du nom civil actuel. | À étudier si les changements de nom et les homonymes doivent être couverts. |

**Avis :** la limitation de la v1 peut être acceptée si elle est écrite comme telle. En revanche, « le triplet est suffisant donc le risque n’existe pratiquement pas » ne constitue pas une spécification de sécurité suffisante.

## I3.4 · Mode léger et perte des clés

### Le renvoi au scénario 46a est hors sujet

La réponse dit que les droits de l’ancien compte sont conservés jusqu’à sa résiliation pour inactivité par 46a. Or 46a évince un participant **d’un groupe de travail** et précise qu’il **reste membre de la communauté**. Il ne résilie donc pas l’ancien compte communautaire et ne retire pas nécessairement ses jetons, votes ou droits dans les quorums. ([Scénario 46a, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-46a-constater-l-inactivit%C3%A9-d-un-participant-dans-un-groupe.md))

Le scénario 04a indique au contraire que le nouveau compte reçoit de nouveaux jetons tandis que l’ancienne fiche demeure. Les deux comptes peuvent donc coexister avec des droits communautaires. ([Scénario 04a, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-04a-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-l%C3%A9ger.md))

### La preuve d’humanité reste ouverte

Les scénarios 02 et 03a laissent encore la forme exacte de la preuve à trancher. Le délai de dix secondes limite la répétition des essais ; il ne définit ni les critères de validation ni une alternative accessible. ([Scénario 03a, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03a-admettre-un-candidat-en-mode-l%C3%A9ger.md))

### Arbitrages possibles

1. **Assumer une démocratie par comptes.** Écrire qu’une voix vaut par compte et non par personne, puis définir une inactivité ou résiliation **communautaire** spécifique et le sort des droits de l’ancien compte.
2. **Limiter le nouveau compte.** Lui permettre la lecture et la contribution, mais pas de poids dans les votes tant que l’ancien compte n’est pas résolu, avec une procédure communautaire et un recours pour éviter un blocage permanent.
3. **Réserver le mode robuste aux décisions exigeant « une personne, une voix ».** Le mode léger reste alors un mode au niveau de garantie réduit, adapté à un prototype ou à des enjeux limités. C’est l’option la plus claire.
4. **Révoquer automatiquement l’ancien compte sur déclaration de perte.** À écarter : le pseudonyme étant public, une telle règle serait usurpable, comme 04a le reconnaît lui-même.

Dans tous les cas, il faut spécifier les jetons, bulletins, mandats, sièges, relations d’annuaire et dénominateurs de quorum des deux comptes. L’audit a raison de demander de ne promettre aucune unicité individuelle en mode léger.

## I4 · Bob ne peut pas commencer la vérification après la perte de ses clés

### L’amendement résout une partie du problème

Générer les nouvelles clés dès l’étape 1 de 04b est une amélioration réelle : Bob peut désormais signer sa demande et posséder une clé de chiffrement avant la vérification. ([Scénario 04b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md))

Mais 27b suppose que la clé publique de chiffrement du candidat est **déjà connue des vérificateurs**, tandis que 04b ne publie la nouvelle clé dans la fiche qu’après le succès, lors de la transition finale. Il manque donc le protocole qui permet aux vérificateurs d’obtenir et d’authentifier cette nouvelle clé avant de lui chiffrer leurs réponses. ([Scénario 04b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md), [Scénario 27b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-27b-%C3%A9changer-des-messages-priv%C3%A9s-entre-un-candidat-et-ses-v%C3%A9rificateurs.md))

### Explication en langage clair

Bob peut fabriquer une nouvelle serrure et une nouvelle clé, mais les vérificateurs doivent savoir **quelle serrure est bien celle de la demande de Bob**. S’ils utilisent une clé annoncée sans vérification, un usurpateur peut substituer la sienne. S’ils ne l’utilisent pas, Bob ne peut pas lire leurs réponses. La génération locale ne résout pas cette distribution authentifiée.

### Solution recommandée : une identité de dossier temporaire

Même si l’interface reste simple, la spécification gagne à introduire un objet technique de dossier de reprise contenant :

- l’identifiant de la demande et le lien avec l’ancien compte ;
- la nouvelle clé publique ou son empreinte ;
- l’état `en_vérification`, `acceptée`, `refusée` ou `annulée` ;
- les attestations des vérificateurs, liant chacune la demande et la nouvelle clé ;
- la transition finale datée qui active la nouvelle clé et révoque l’ancienne en une seule écriture.

Il faut encore préciser : l’échec et le point de départ des 60 jours, les dossiers concurrents, l’appareil retrouvé pendant la vérification et les opérations signées avant ou après la date de révocation. Tant que la procédure n’a pas réussi, l’ancien compte reste inchangé.

La contradiction documentaire doit aussi être corrigée : 04b étape 1 dit que le triplet n’est pas transmis au dépôt, alors que l’étape 5 utilise 27b, qui y dépose son chiffré. Il faut écrire « non transmis **en clair** » et décrire séparément le chiffré courant et l’historique.

### L’observation sur l’Annuaire Distribué n’est que partiellement traitée

L’étape 9 de 04b met à jour les copies des membres aval. Elle ne reconstruit pas la **part locale perdue de Bob**, qui contient les clés publiques de ses membres amont et les adresses de courriel de ses membres aval selon 03c. Les relations de l’image commune peuvent rester inchangées tandis que les données locales nécessaires à Bob ont disparu. ([Scénario 03c, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md))

Il faut donc ajouter une resynchronisation authentifiée de la part locale de Bob après reprise. Enfin, le renvoi à 03b doit exclure expressément une nouvelle attribution des sept jetons de l’étape 11 : 04b récupère les anciens droits, il ne crée pas une nouvelle dotation.

## I5 · Le dossier de vérification laisse plusieurs traces

### A. Triplet, messages et suppression

La réponse retient à juste titre que le triplet et le courriel transitent chiffrés. Mais les textes actuels restent contradictoires :

- 02 et 04b disent que le triplet n’est « pas transmis au dépôt ». ([Scénario 02, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-02-rejoindre-une-communaut%C3%A9.md), [Scénario 04b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md))
- 03b étape 4 dit qu’il n’est pérenne que sous forme de hashcode. ([Scénario 03b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md))
- 03b étape 13(c) et 27b reconnaissent que les messages chiffrés contenant le triplet demeurent dans l’historique Git. ([Scénario 03b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md), [Scénario 27b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-27b-%C3%A9changer-des-messages-priv%C3%A9s-entre-un-candidat-et-ses-v%C3%A9rificateurs.md))

Il faut distinguer au minimum : texte en clair local, hashcode dans la fiche, chiffré dans la version courante, chiffré dans l’historique Git, copies sur les appareils et copies externes par courriel. Supprimer un fichier de la version courante n’efface ni l’historique ni les appareils.

La clôture par horloge termine la procédure, mais **ne supprime rien**. Comme 27b confie la suppression à l’application de Chloé, une candidate qui ne se reconnecte jamais peut laisser le chiffré dans la version courante sur les autres répliques. Il faut confier le retrait de la version courante à la transition contrôlée ou à toute application qui synchronise, puis spécifier séparément la rétention de l’historique.

Le texte 27b actuel contient aussi une contradiction interne : il dit que le chiffrement pour Chloé lui permet de relire le message, puis que ce message n’est pas visible par elle. Il faut choisir. Pour empêcher des triplets différents selon les vérificateurs, un message **visible mais immuable** suffit ; il n’est pas nécessaire de le cacher.

### B. Pièces d’identité et notion de « responsable »

La réponse aux pièces d’identité écarte trop vite plusieurs demandes légitimes :

- **Champs :** « ceux du triplet » ne liste pas précisément les zones à conserver ou à masquer sur la pièce, comme le numéro du document, la photo, l’adresse ou la signature.
- **Copies :** affirmer qu’il n’y a pas d’autres copies est intenable avec un courriel envoyé. Le fournisseur, les serveurs, sauvegardes, téléchargements et transferts peuvent en créer. On peut seulement affirmer que rKA n’en crée pas d’autre intentionnellement et définir les responsabilités de chacun.
- **Durées :** la destruction par chaque vérificateur doit être rattachée à son attestation et à sa propre échéance, pas seulement à la clôture collective du scrutin.
- **Responsables :** le terme ne désignait pas nécessairement un « responsable de traitement » au sens juridique. Il demandait simplement **qui conserve, qui doit effacer et qui répond de chaque copie** : candidate, chaque vérificateur, fournisseur de courriel et communauté.

L’argument selon lequel rKA ne peut pas prouver un effacement externe est correct. En revanche, il est possible de demander une attestation signée : « je certifie avoir détruit la copie reçue à telle date », sans joindre la pièce, avec accusé de réception par la candidate. Ce document prouve une déclaration, pas une destruction technique. Une alternative est un canal externe à durée limitée avec des engagements de suppression du fournisseur, sans prétendre à une garantie absolue.

**Avis :** pour le prototype, identités fictives. Pour une communauté réelle, la solution la plus propre est un canal hors historique partagé, à durée limitée, avec champs minimaux et attestations de destruction. Si le chiffré du triplet doit rester dans Git, ce choix et sa durée de rétention doivent être assumés et analysés explicitement.

### C. Métadonnées des messages et de l’annuaire

La liste de la réponse, existence, date, destinataire et taille, omet l’expéditeur. Or 03c et 38b utilisent encore l’expéditeur pour suivre les échanges. Les signatures permettent également au destinataire d’authentifier l’auteur. Il faut donc préciser la visibilité **par acteur**, et pas seulement une liste globale. ([Scénario 03c, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md), [Scénario 38b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38b-quitter-la-communaut%C3%A9-lorsque-l-annuaire-distribu%C3%A9-est-actif.md))

| Acteur | Informations à spécifier |
|---|---|
| Forge et autres membres | Fichier chiffré, historique, destination, date, taille, signature et métadonnées Git éventuellement visibles. |
| Expéditeur et destinataire | Contenu déchiffré, identité signée, dates locales et copies conservées. |
| Application de suivi de l’annuaire | Expéditeur, destinataire, date et état d’envoi utilisé pour les relances. |
| Parts locales | Clés publiques et adresses de courriel, avec leurs règles de conservation et de reconstruction. |

Un envoi visible dans le dépôt prouve un dépôt ou un envoi, pas la réception, la lecture ou la mise à jour d’une part locale. Les scénarios 03c et 38b le reconnaissent déjà. Si ces derniers états sont nécessaires, ils demandent des accusés signés distincts, sans les confondre avec une preuve technique d’exécution locale.

### D. Profil et anciennes actions attribuables

La modification de 39 supprime un cas particulier de divulgation, mais ne règle pas le problème général. Le profil actuel publie toujours texte, avatar, langues, rôles et groupes ; 30a rend les jetons et leurs déplacements attribuables au pseudonyme ; 30b rend les jugements signés consultables ; 45 conserve des appréciations signées même lorsque la note décroît. ([Scénario 39, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2039%20G%C3%A9rer%20son%20profil.md), [Scénario 30a, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30a-prioriser-un-probl%C3%A8me.md), [Scénario 30b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30b-porter-un-jugement-sur-une-proposition-d-action.md), [Scénario 45, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-45-appr%C3%A9cier-le-comportement-coop%C3%A9ratif-de-ses-pairs-%C3%A0-la-sortie-d-un-groupe.md))

Une personne qui publie son nom, un avatar reconnaissable ou un texte autobiographique peut donc relier son pseudonyme à des actes historiques. La décroissance de la note n’efface pas les appréciations. Il faut un avertissement avant publication et employer **pseudonymat**, non anonymat. La phrase de 39 selon laquelle « la communauté ne connaît aucun courriel » est également trop large avec la vérification et l’annuaire ; il faut au minimum préciser de quel dépôt, de quel acteur et de quelle forme, claire ou chiffrée, il est question.

## RGPD · Pourquoi la réponse est trop affirmative

### Explication en langage clair

- **Anonymat :** il n’est plus raisonnablement possible de rattacher les données à une personne.
- **Pseudonymat :** le nom direct est remplacé par un pseudonyme ou une empreinte, mais des informations supplémentaires permettent encore le rattachement. Les données restent personnelles.

La CNIL indique explicitement que la pseudonymisation est réversible et que les données pseudonymisées restent soumises au RGPD. Elle demande aussi d’examiner individualisation, corrélation et inférence avant de qualifier des données d’anonymes. ([CNIL, Identifier les données personnelles](https://www.cnil.fr/fr/identifier-les-donnees-personnelles), [CNIL, L’anonymisation de données personnelles](https://www.cnil.fr/fr/technologies/lanonymisation-de-donnees-personnelles))

La réponse « les dépôts ne conservent aucune donnée identifiante » est en outre contredite par les messages chiffrés contenant triplet et adresses de courriel, conservés dans l’historique selon 03b et 27b. ([Scénario 03b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md), [Scénario 27b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-27b-%C3%A9changer-des-messages-priv%C3%A9s-entre-un-candidat-et-ses-v%C3%A9rificateurs.md)) Le hashcode, les pseudonymes, votes, jetons, notes et métadonnées peuvent rester rattachables à une personne.

### Ce que l’audit demandait réellement

Il ne demandait pas de déclarer rKA illégal. Il demandait de ne pas déclarer non plus le RGPD « pleinement respecté » sans examiner le déploiement : finalités, bases juridiques, responsables et prestataires, minimisation, durées, information et droits des personnes, sécurité, incidents et analyse d’impact lorsque le risque élevé l’exige. Les votes et discussions peuvent aussi révéler des opinions politiques ou philosophiques, ce qui appelle un examen particulier de l’article 9 selon le contexte. ([RGPD, articles 5, 6 et 9](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre2), [RGPD, chapitre IV](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4), [CNIL, AIPD](https://www.cnil.fr/fr/ce-quil-faut-savoir-sur-lanalyse-dimpact-relative-la-protection-des-donnees-aipd))

La démission et le masquage ne valent pas effacement de l’historique et des copies. Les droits d’accès, de rectification et d’effacement, leurs exceptions et les limites techniques doivent être examinés séparément. ([RGPD, articles 12 à 19](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre3))

**Formulation recommandée :** « Le dispositif réduit l’exposition directe des identités, mais il traite des données personnelles pseudonymisées et conserve certaines données chiffrées dans l’historique. Une analyse RGPD dépendante du déploiement reste nécessaire. »

## I7 · Suspension, démission et mandats

### Ce que signifie « vote présent avant expiration »

L’expression ne désigne pas seulement « un scrutin non clos ». Elle décrit cette séquence :

1. Alice est éligible et dépose son bulletin lundi.
2. Sa cotisation expire mercredi.
3. Le scrutin clôture vendredi.

La question est alors : le bulletin du lundi reste-t-il compté, Alice peut-elle le remplacer après mercredi, et demeure-t-elle au dénominateur ou au quorum ? Le scénario 40 actuel refuse les nouveaux bulletins après expiration et exclut le membre des nouveaux scrutins, mais ne répond pas clairement à ces trois questions. ([Scénario 40, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-40-suspendre-et-r%C3%A9tablir-les-droits-d-un-membre.md))

**Règle par défaut recommandée :** corps électoral figé à l’ouverture, éligibilité vérifiée au dépôt, bulletin antérieur conservé, aucun nouveau bulletin ni remplacement après suspension et dénominateur inchangé. Une démission ou une sanction peut faire l’objet d’une exception explicite, comme le retrait des bulletins des scrutins ouverts prévu par 38a. L’alternative consistant à retirer rétroactivement tous les bulletins d’une suspension doit, si elle est choisie, définir le recalcul du quorum et du résultat.

Il faut décliner la même règle pour un jeton déjà alloué, un jugement permanent et un tirage en cours. Si les cosignatures ont bien été supprimées depuis le snapshot, ce point particulier est sans objet dans la version actuelle.

### Cumul cotisation et sanction

La phrase « une sanction suit le même chemin » ne suffit pas à garantir l’indépendance des deux motifs. Recommandation : deux champs et deux dates distincts, avec vote seulement si la cotisation **et** l’absence de sanction sont valides. Renouveler l’une des deux conditions ne modifie pas l’autre.

Le mandat de l’application de paiement reste lui aussi explicitement ouvert dans la discussion de 40. Il faut définir la clé autorisée, son périmètre limité à l’écriture de paiement, son remplacement et sa révocation. Un paiement annulé appelle une écriture compensatrice signée référençant l’original, pas une suppression de l’historique. ([Scénario 40, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-40-suspendre-et-r%C3%A9tablir-les-droits-d-un-membre.md))

### Départ et notation

Ne plus demander de notation réciproque lors d’une démission de la communauté est défendable : exiger la signature d’une clé révoquée serait incohérent. Mais l’exception doit être propagée. Le scénario 15 continue de prévoir une notation pour tout départ, quelle qu’en soit la raison, et 45 généralise l’appréciation réciproque à chaque sortie. ([Scénario 15, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-15-rejoindre-ou-quitter-un-groupe-de-travail.md), [Scénario 45, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-45-appr%C3%A9cier-le-comportement-coop%C3%A9ratif-de-ses-pairs-%C3%A0-la-sortie-d-un-groupe.md))

Deux rédactions sont possibles : supprimer la notation pour la démission partout, ou autoriser une notation unilatérale des participants restants sans signature du démissionnaire. Il faut choisir et appliquer le même choix dans 15, 38a, 44 et 45.

Enfin, la réponse ne traite pas les files d’attente et admissions en attente. La démission doit annuler ou marquer comme caduques toutes ces demandes, avec contrôle du statut actif à la fusion, afin qu’une demande signée avant le départ ne rende pas des droits ultérieurement.

## A4 · La copie peut étendre le cercle des lecteurs

### Les droits ne sont pas encore clairs

L’affirmation « il n’existe pas d’observateur » est contredite par le Glossaire actuel, qui définit encore un Observateur lisant et argumentant sans voter. Surtout, supprimer ce rôle ne résoudrait pas le problème principal. ([Glossaire métier, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md))

La succession actuelle est la suivante :

- 15 interdit à une personne en attente de consulter les arguments du groupe. ([Scénario 15, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-15-rejoindre-ou-quitter-un-groupe-de-travail.md))
- 44 permet à une candidate refusée de partir d’une copie du dépôt du groupe. ([Scénario 44, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-44-admettre-ou-exclure-un-participant-par-un-vote-du-groupe.md))
- 22 autorise maintenant tout membre, participant ou non, ainsi que le membre d’une communauté liée, à copier texte, amendements, messages et scrutins avec tout l’historique. ([Scénario 22, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-22-dupliquer-le-contenu-g%C3%A9n%C3%A9r%C3%A9-par-un-groupe-de-travail.md))

Une personne à qui la lecture est refusée peut donc obtenir une copie après refus, et tout membre peut contourner la restriction de participation. La version actuelle élargit le cercle des copies au lieu de le restreindre.

### Arbitrage recommandé

| Option | Conséquence | Avis |
|---|---|---|
| Discussions ouvertes à tous les membres | Supprimer l’interdiction de 15 et assumer une forte transparence. | Cohérent, mais incompatible avec des groupes à accès limité. |
| Groupes restreints et export sélectif, recommandation de l’audit | Copier seulement le contenu et l’historique que le demandeur est autorisé à lire, avec version, provenance et crédits. | Recommandé si la restriction de 15 est conservée. |

Dans la seconde option, « dupliquer un contenu » ne doit pas signifier « cloner tout le dépôt ». Exclure par défaut messages privés, bulletins, données de membres et scrutins actifs. Distinguer les anciens scrutins archivés des scrutins actifs. Le fait que 22 ne réactive pas les anciens scrutins est correct, mais leurs bulletins restent lisibles dans l’historique copié : leur inclusion doit donc être décidée explicitement.

### Retrait du lien 07 et transitivité

La réponse est juste sur deux points : les copies déjà distribuées ne peuvent pas être rappelées, et une autorisation nominative liée à la clé racine n’est pas automatiquement transférable. Elle est en revanche trop forte lorsqu’elle affirme que le retrait empêche toute lecture nouvelle ou tout téléchargement nouveau. ([Scénario 07, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-07-relier-deux-communaut%C3%A9s.md))

Le retrait peut ordonner aux applications conformes de cesser les synchronisations et livraisons futures. Il ne peut pas garantir qu’un pair, une forge ou un clone déjà en sa possession ne permettra plus jamais un téléchargement, y compris d’un contenu publié avant le retrait mais pas encore reçu. La spécification doit énoncer cette limite.

La distinction faite entre absence de propagation automatique A vers C et republication volontaire de Y par B est pertinente. Il faut simplement préciser que C reçoit alors Y et son historique autorisé, pas tout le dépôt de A, et que B ne peut transmettre que les droits qu’elle détient. Une nouvelle communauté fondée par copie intégrale dans 01b demande le même examen, car les messages privés et tout l’historique y sont également dupliqués. ([Scénario 01b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-01b-fonder-une-communaut%C3%A9-%C3%A0-partir-d-une-communaut%C3%A9-existante.md))

## Questions ouvertes à trancher

1. **Architecture I2 :** dépôt public minimal, dépôt unique restreint ou architecture hybride ? Quel contenu une candidate reçoit-elle réellement avant admission ?
2. **Unicité :** après une réadmission par A, l’ancien enregistrement B est-il définitivement clos ? Quelle transition matérialise cette clôture ?
3. **Mode léger :** la communauté accepte-t-elle une démocratie par comptes, limite-t-elle le nouveau compte ou réserve-t-elle « une personne, une voix » au mode robuste ?
4. **Identité civile :** quel risque de collision est accepté en v1, et quelles notification, opposition et voie d’appel accompagnent une reprise ?
5. **Conservation :** le chiffré du triplet et des courriels peut-il rester indéfiniment dans Git ? Sinon, quel canal hors historique et quelle durée de rétention sont choisis ?
6. **Copie A4 :** les discussions sont-elles communes à tous les membres ou restreintes avec export sélectif ?
7. **Suspension I7 :** un bulletin déposé avant expiration reste-t-il compté, et le dénominateur reste-t-il figé ?
8. **Déploiement RGPD :** quelles communautés, quels responsables, quels prestataires et quelles finalités devront faire l’objet de l’analyse juridique et, si nécessaire, d’une AIPD ?

## Recommandations et tests prioritaires

### Avant tout prototype avec des identités réelles

1. **Choisir et écrire la matrice I2** par destinataire, fichier, version, historique, métadonnées, export et redistribution.
2. **Réécrire la machine d’état des candidatures** autour d’une seule fiche et d’un invariant « au plus un compte actif par hashcode ».
3. **Compléter 04b** avec la distribution authentifiée de la nouvelle clé, la transition atomique, la reconstruction de la part locale et l’absence de nouvelle dotation.
4. **Retirer l’affirmation de conformité RGPD pleine** et utiliser des identités fictives tant que l’analyse du déploiement n’est pas faite.

### Puis, avant de figer la recette

5. Définir la rétention et la suppression du courant, de l’historique, des appareils et des copies externes.
6. Choisir entre discussions ouvertes et export sélectif, puis aligner 15, 22, 44, 07, 01b et le Glossaire.
7. Compléter les règles de suspension, le mandat de paiement et les exceptions de démission dans toutes les fiches concernées.
8. Ajouter l’avertissement de réidentification du profil et employer systématiquement « pseudonymat » lorsque c’est le mécanisme réel.

### Scénarios de test minimaux

- Clone par une non-admise : inventaire exact de tous les octets et de tout l’historique reçus.
- Quarantaine : veille, terme exact à 180 jours et instant suivant.
- Réadmission : A puis B, B puis A et deux fusions concurrentes pour le même hashcode.
- Mode léger : ancien et nouveau comptes simultanés, avec calcul explicite des quorums.
- Reprise 04b : le vérificateur doit pouvoir chiffrer sa réponse avant la publication finale de la nouvelle clé, sans pouvoir être trompé par une clé substituée.
- Candidate hors ligne à la clôture : le retrait du courant ne dépend pas de sa reconnexion ; l’historique est traité selon une règle séparée.
- Copie après refus : vérifier qu’aucun contenu interdit, message privé, bulletin ou scrutin actif n’est exporté.
- Suspension pendant un scrutin : bulletin antérieur, tentative de remplacement et dénominateur.
- Retrait d’un lien 07 : arrêt des livraisons conformes, sans prétendre effacer les copies existantes.

## Notes de sources

| Source | Crédibilité | Dernière mise à jour |
|---|---|---|
| [Fiche Astra 02-identites et réponses](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/master/audits/2026-12-22/02-identites.md) | 3/5 | - |
| [Scénario 02, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-02-rejoindre-une-communaut%C3%A9.md) | 4/5 | - |
| [Scénario 03a, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03a-admettre-un-candidat-en-mode-l%C3%A9ger.md) | 4/5 | - |
| [Scénario 03b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md) | 4/5 | - |
| [Scénario 03c, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md) | 4/5 | - |
| [Scénario 04a, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-04a-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-l%C3%A9ger.md) | 4/5 | - |
| [Scénario 04b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md) | 4/5 | - |
| [Scénario 27a, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-27a-envoyer-un-message-priv%C3%A9-%C3%A0-un-autre-membre-de-la-communaut%C3%A9.md) | 4/5 | - |
| [Scénario 27b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-27b-%C3%A9changer-des-messages-priv%C3%A9s-entre-un-candidat-et-ses-v%C3%A9rificateurs.md) | 4/5 | - |
| [Scénario 38a, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38a-quitter-la-communaut%C3%A9.md) | 4/5 | - |
| [Scénario 40, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-40-suspendre-et-r%C3%A9tablir-les-droits-d-un-membre.md) | 4/5 | - |
| [Scénario 46a, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-46a-constater-l-inactivit%C3%A9-d-un-participant-dans-un-groupe.md) | 4/5 | - |
| [Scénario 22, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-22-dupliquer-le-contenu-g%C3%A9n%C3%A9r%C3%A9-par-un-groupe-de-travail.md) | 4/5 | - |
| [Scénario 01b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-01b-fonder-une-communaut%C3%A9-%C3%A0-partir-d-une-communaut%C3%A9-existante.md) | 4/5 | - |
| [Scénario 07, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-07-relier-deux-communaut%C3%A9s.md) | 4/5 | - |
| [Scénario 15, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-15-rejoindre-ou-quitter-un-groupe-de-travail.md) | 4/5 | - |
| [Scénario 28, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-28-signaler-un-contenu-et-le-faire-juger.md) | 4/5 | - |
| [Scénario 30a, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30a-prioriser-un-probl%C3%A8me.md) | 4/5 | - |
| [Scénario 30b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30b-porter-un-jugement-sur-une-proposition-d-action.md) | 4/5 | - |
| [Scénario 38b, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38b-quitter-la-communaut%C3%A9-lorsque-l-annuaire-distribu%C3%A9-est-actif.md) | 4/5 | - |
| [Scénario 39, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2039%20G%C3%A9rer%20son%20profil.md) | 4/5 | - |
| [Scénario 44, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-44-admettre-ou-exclure-un-participant-par-un-vote-du-groupe.md) | 4/5 | - |
| [Scénario 45, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-45-appr%C3%A9cier-le-comportement-coop%C3%A9ratif-de-ses-pairs-%C3%A0-la-sortie-d-un-groupe.md) | 4/5 | - |
| [Glossaire métier, version master](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md) | 4/5 | - |
| [CNIL, Identifier les données personnelles](https://www.cnil.fr/fr/identifier-les-donnees-personnelles) | 5/5 | 27 janvier 2020 |
| [CNIL, L’anonymisation de données personnelles](https://www.cnil.fr/fr/technologies/lanonymisation-de-donnees-personnelles) | 5/5 | 19 mai 2020 |
| [RGPD, chapitre II](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre2) | 5/5 | 23 mai 2018, rectificatif |
| [RGPD, chapitre III](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre3) | 5/5 | 23 mai 2016 |
| [RGPD, chapitre IV](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4) | 5/5 | - |
| [CNIL, Analyse d’impact relative à la protection des données](https://www.cnil.fr/fr/ce-quil-faut-savoir-sur-lanalyse-dimpact-relative-la-protection-des-donnees-aipd) | 5/5 | 18 octobre 2017 |

**Réserves :** les scénarios rKA sont des sources primaires pour la spécification, mais plusieurs sont encore marqués comme brouillons et la branche `master` évolue. La fiche Astra est la source primaire des objections et des réponses analysées, mais ses interprétations techniques ont été revérifiées plutôt que tenues pour acquises. Les pages CNIL fondent les distinctions générales ; elles ne remplacent pas une analyse juridique du déploiement.