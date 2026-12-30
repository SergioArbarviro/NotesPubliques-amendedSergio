---
statut: "brouillon"
para: "projet"
domaines:
  - "recherche"
auteurs:
  - "Michaël Launay"
  - "Sergio Arbarviro"
confidentialite: "publique"
publication:
  - "notes-publiques"
rag: true
titre: "rKA Glossaire métier"
type: "document"
themes:
  - "genie-logiciel"
  - "glossaire"
  - "democratie"
  - "decentralisation"
  - "kuneagi"
resume: "Glossaire métier de reteKuneAgi : communauté, membre, problème, proposition d'action, amendement, scrutin, bulletin, mention, jeton, agent et les autres termes du domaine. Les définitions incluent les fractions entières, les assiettes, les vues, les dossiers de calcul, la mention majoritaire, le classement majoritaire et la règle R."
schema_version: 1
uid: "01M7AK890X92K64Q31SK54M489"
date_creation: "2026-11-13"
langue: "fr"
date_modification: "2026-12-30"
metadata_verifiees: false
---

- **Kunereti** : Outil de délibération et d'innovation participative réparti, sans serveur central. Il reprend les règles de Nova-Ideo et de KuneAgi et les fait reposer sur des dépôts de fichiers signés. Le projet s'est d'abord appelé « KuneAgi V2 ».
- **reteKuneAgi** : Outil de démocratie délibérative réparti, appliquant certaines des règles de fonctionnement de Kunereti au cas particulier de l’élaboration et de la sélection des actions d’un collectif, décrit dans le présent document.
- **KuneAgi, Nova-Ideo** : Les logiciels serveurs dont Kunereti reprend les concepts. Nova-Ideo date de 2014 ; KuneAgi en est la variante de la coopérative Cosmopolitical. Ils restent en service.
- **Communauté** : L'ensemble des membres qui décident ensemble, démocratiquement, de leurs actions collectives en étant régulés par une même charte. Techniquement, un dépôt de communauté et son QR code. Le dépôt contient :
  1. la charte,
  2. les clefs racines,
  3. la liste des membres, identifiés chacun par leur pseudonyme, leur clef publique, leur note de comportement coopératif, la date de dernière mise à jour de leur note de comportement coopératif, et :
     - dans le cas d’une admission robuste:
       - le hashcode de son triplet identifiant,
       - les attestations signées des vérificateurs de son identité,
       - et la date à laquelle il a quitté la communauté,
     - dans le cas de l’activation de l’Annuaire Distribué, la liste des pseudonymes de ses N membres “aval” et des pseudonymes de ses N membres “amont”, chacun de ces membres étant numéroté de 1 à N (avec N = le nombre de membres “amont”, et donc aussi de membres “aval”, pour chaque membre dans l’Annuaire Distribué, défini dans la charte)
  4. la liste des groupes de travail, créés, actifs et clos,
  5. pour chaque membre, la liste des messages privés qui lui sont destinés,
  6. la liste des Propositions d’Action sélectionnées, avec leur Problème correspondant
  7. la liste des liens vers les dépôts des communautés auxquelles elle ouvre ses contenus en lecture.
- **Charte** : Le texte et les règles de la communauté, décrite ci-dessous. Elle se modifie par un vote :
  - les principes de base gouvernant les contenus acceptables: périmètre fonctionnel, institutionnel, géographique, etc… orientations politiques ou philosophiques des actions que la communauté se propose d’engager,
  - les conditions pour être membre,
  - les modèles de documents de Problème et de Proposition d’Action (ces modèles de documents sont découpés en sections),
  - la liste des étiquettes,
  - les paramètres quantitatifs donnés ci-dessous :

| Paramètre Quantitatif                                                                                                                   | Valeur par défaut                                                                                                                               |
|-----------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| Mode d’admission                                                                                                                        | Léger                                                                                                                                           |
| Utilisation de l’Annuaire Distribué                                                                                                     | Faux                                                                                                                                            |
| Nombre de membres “amont” (et donc aussi de membres “aval”) pour chaque membre dans l’Annuaire Distribué                                | 5                                                                                                                                               |
| Durée minimale entre deux procédures de réinscription                                                                                   | 60 jours                                                                                                                                        |
| Nombre maximal de contenus qu’un membre peut publier par période glissante de 7 jours                                                   | 7                                                                                                                                               |
| Participants d'un groupe, au plus                                                                                                       | 12                                                                                                                                              |
| Quorum de groupe: nombre minimal de Participants pour qu'un groupe soit actif                                                           | 3, sous forme de `minimum_absolu`, pas de fraction                                                                                             |
| Groupes par membre, et listes d'attente par membre                                                                                      | 5 ; les listes d'attente ne sont pas plafonnées                                                                                                 |
| Nombre de vérificateurs d'identité; délai                                                                                               | 3; 10 jours                                                                                                                                     |
| Nombre de modérateurs avant publication de la version initiale du contenu et appel à la création du groupe de travail; délai pour voter | 3; 10 jours                                                                                                                                     |
| Nombre de contrôleurs de conformité après accord du groupe de travail sur le contenu à publier; délai pour voter                        | 3; 10 jours                                                                                                                                     |
| Nombre de membres du jury pour juger de la validité du signalement d’un contenu; délai pour voter                                       | 3; 10 jours                                                                                                                                     |
| Nombre maximal de signalements de contenus par periode glissante de 7 jours                                                             | 7                                                                                                                                               |
| Options sur les durées d’itération dans les groupes de travail : durée de la période de modification ; durée du vote                    | 1. 1 heure; 10 minutes                                                                                                                          | \
|                                                                                                                                         | 2. 4 heures; 30 minutes                                                                                                                         | \
|                                                                                                                                         | 3. 23 heures; 1 heure                                                                                                                           | \
|                                                                                                                                         | 4. 10 jours; 3 jours                                                                                                                            | \
|                                                                                                                                         | 5. 30 jours; 7 jours                                                                                                                            |
| Durées par défaut de la première itération                                                                                              | 10 jours; 3 jours                                                                                                                               |
| Durée d'un vote du groupe                                                                                                               | Choisie par le groupe à chaque itération, parmi les options ci-dessus                                                                           |
| Majorité qualifiée                                                                                                                      | Fraction inclusive `2/3` des voix exprimées, selon le scénario 44                                                                              |
| Valeurs possibles des mentions pour le Jugement Majoritaire, de la plus favorable à la moins favorable                                  | 1. Excellent                                                                                                                                    | \
|                                                                                                                                         | 2. Très bien                                                                                                                                    | \
|                                                                                                                                         | 3. Bien                                                                                                                                         | \
|                                                                                                                                         | 4. Assez bien                                                                                                                                   | \
|                                                                                                                                         | 5. Passable                                                                                                                                     | \
|                                                                                                                                         | 6. Insuffisant                                                                                                                                  | \
|                                                                                                                                         | 7. À rejeter                                                                                                                                    |
| Valeurs numériques de trois conditions cumulatives pour qu’une Proposition d’Action soit sélectionnée                                   | 1. Nombre de Jetons de Priorité reçus par le Problème, supérieur ou égal à la fraction inclusive `1/5` de `M`                                  | \
|                                                                                                                                         | 2. Mention majoritaire de la Proposition d’Action, calculée par médiane inférieure sur le profil adapté par R, supérieure ou égale à: “Bien”                                                                 | \
|                                                                                                                                         | 3. Nombre de jugements réels reçus par la Proposition d’Action, supérieur ou égal à la fraction inclusive `1/5` de `M`                       | \
|                                                                                                                                         | Dans les conditions 1 et 3, `M` est le nombre de membres susceptibles de voter, hors membres suspendus. Les mentions synthétiques de R sont exclues du quorum. Voir le scénario 31a. |
| Durée maximale d’inactivité d'un participant avant éviction de son groupe de travail                                                    | 30 jours                                                                                                                                        |
| Durée maximale d’inactivité d’un groupe de travail avant clôture                                                                        | 45 jours                                                                                                                                        |
| Durée au terme de laquelle l’Équipe de mise en œuvre d’une Proposition d’Action doit être constituée                                    | 7 jours                                                                                                                                         |
| Durée de demi-vie de la note de Comportement Coopératif (= durée au terme de laquelle cette  note est divisée par 2)                    | 180 jours                                                                                                                                       |
| Avertissement avant une échéance                                                                                                        | À fixer                                                                                                                                         |
| Quarantaine après un départ                                                                                                             | 180 jours                                                                                                                                       |
| Jetons de Priorité par membre                                                                                                           | 7                                                                                                                                               |

- **Membre** : Personne admise dans la communauté après procédure d’admisson (légère ou robuste). Connue par un pseudonyme et des clés publiques, jamais par son identité civile.
- **Population des membres** : Ensemble des personnes ayant un enregistrement de membre, quels que soient leurs droits du moment.
- **Membres susceptibles de voter** : Membres dont la vue de calcul établit le droit de voter. Les candidats, les démissionnaires et les membres suspendus en sont exclus. Le scénario 31a utilise cette population pour `M`.
- **Corps électoral** : Liste des identifiants autorisés à participer à un scrutin ou à un calcul déterminé. Il peut être une liste de membres, une liste de participants ou une liste dérivée pour un scrutin particulier.
- **Assiette** : Ensemble à partir duquel le dénominateur `M` est calculé. Elle est déclarée séparément de la mesure `X` comptée au numérateur.
- **Fraction entière** : Seuil proportionnel écrit `numerateur/denominateur`, sous forme réduite et avec une comparaison inclusive ou stricte. Les pourcentages et les arrondis ne sont pas utilisés. La forme canonique et les calculs sont définis dans [[rKA Dossiers de calcul et seuils entiers]].
- **Vue de calcul** : Ensemble immuable et canonique de la charte, des listes, des actes et des références temporelles utilisés pour un calcul. Elle est identifiée par empreinte.
- **Dossier de calcul** : Dossier qui référence une vue par empreinte et consigne les populations, mesures, seuils et résultats rejouables. Sa structure commune est définie dans [[rKA Dossiers de calcul et seuils entiers]].
- **Fiche de membre** : Le fichier qui représente un membre dans le dépôt de communauté : son pseudonyme, ses clés publiques, son état d'admission, ses rôles. Elle ne contient aucune donnée d'identité en clair. Lorsque l’admission se fait par mode “robuste”, elle contient le hashcode du triplet identifiant du membre (prénoms, noms, date de naissance). Lorsque l’Annuaire Distribué est actif, elle contient de surcroît la liste des pseudonymes des membres “amont” et des membres “aval” du membre. Dans ce cas, le membre conserve sur son ordinateur / son téléphone, un fichier non partagé contenant : les clefs publiques de ses membres “amont” et les adresses de courriel de ses membres “aval”.
- **Candidat** : Personne qui a déposé sa candidature et n'est pas encore admise. Elle n’a pas accès aux contenus (ni en lecture, ni en écriture).
- **Triplet identifiant** : Le triplet identifiant d’une personne physique est constitué de (1) son ou ses prénoms, (2) son ou ses noms de famille, (3) sa date de naissance.
- **Admission légère** : Le processus d’admission dans lequel le système se contente de vérifier que le candidat est un humain (et non un robot).
- **Admission robuste** : Le processus d'admission hérité de KuneAgi : des membres tirés au sort vérifient qu'un candidat est une personne réelle, que le triplet identifiant qu’elle revendique est conforme à celui de ses documents d’identité officiels, et qu’il remplit les conditions fixées pour l’appartenance à la Communaute. La vérification que la personne n'a pas déjà un compte est faite par la machine, en comparant le hashcode du triplet identifiant du candidat avec la liste des hashcodes des triplets identifiants des membres existants.
- **Annuaire Distribué** : Dispositif permettant de reconstituer la communauté en cas de disparition de ses dépôts. Chaque membre conserve les adresses de courriel de 5 membres “amont” dont il peut recevoir des courriels légitimes d’activation, et de 5 membres “aval” auxquels il peut envoyer des courriels légitimes d’activation.
- **Attestation** : L'avis signé qu'un membre vérificateur dépose après avoir vérifié un candidat, ou un membre qui a perdu ses clés. L'admission se décide sur les attestations réunies ; le dépôt ne garde rien d'autre de la vérification.
- **Pseudonyme** : Le nom public d'un membre. Aucune donnée d'identité (en dehors du hashcode du triplet identifiant des membres - dans le cas d’une admission “robuste”) n'est écrite dans les dépôts.
- **Clés** : Chaque membre détient deux paires de clés, l'une pour signer, l'autre pour recevoir des messages chiffrés. La clé privée ne quitte pas son appareil. Perdre ses clés oblige à être réadmis.
- **Phrase de secours** : Suite de mots que l'application fait noter au membre quand elle crée ses clés, et qui lui permet de les retrouver sur un autre appareil. Qui a perdu à la fois son appareil et sa phrase de secours doit être réadmis par ses pairs.
- **Signature** : Preuve, vérifiable par tous, qu'un fichier a été écrit par le détenteur d'une clé et n'a pas été modifié depuis. Publier, voter, soutenir : c'est toujours signer.
- **Dépôt** : Un dossier de fichiers avec tout son historique, géré par Git, que chaque membre copie intégralement. Il existe un dépôt de communauté et un dépôt par groupe de travail.
- **Notice** : Le fichier qui présente un dépôt et en porte les règles. La notice d'un dépôt de communauté contient la charte et la liste fixe de ses étiquettes ; celle d'un dépôt de groupe de travail contient le titre et le résumé de la proposition, la liste de ses sections, la paire de durées et le mode de l'itération en cours. Elle est signée. Pour le vote du scénario 21, la paire courante est celle de l'itération qui se termine, figée par empreinte à l'ouverture des votes.
- **Forge** : Un service qui héberge des dépôts Git. La communauté en utilise au moins deux ; aucune n'est indispensable.
- **Copie personnelle (fork)** : La copie d'un dépôt qui n'appartient qu'à un membre. C'est là que vivent ses brouillons. C'est aussi le moyen de dupliquer une proposition ou de se séparer d'un groupe.
- **Synchronisation** : L'échange des nouveautés entre l'appareil d'un membre et un dépôt partagé. Rien n'arrive ni ne part en dehors d'elle.
- **En-tête (frontmatter)** : Le bloc de propriétés placé en tête de chaque fichier. Il porte le type du contenu, son identifiant, son état, ses liens et sa signature.
- **Problème** : Le texte qu'un groupe de travail co-écrit et décrivant une situation dans le monde jugée négativement, et qui demande donc à être transformée. Le Problème est divisé en sections.
- **Proposition d’Action** : Le texte qu'un groupe de travail co-écrit, et décrivant des actions susceptibles de résoudre ou d'atténuer le Problème auquel la Proposition d’Action est reliée, et donc d'atteindre un état du monde jugé meilleur. La Proposition d’Action est divisée en sections.
- **Section** : Un morceau du texte d'un Problème ou d’une Proposition d’Action, dans son propre fichier. Un amendement vise une ou plusieurs sections.
- **Groupe de travail** : Les participants qui co-écrivent un Problème ou une Proposition d’Action : douze au plus par défaut. Un groupe, une proposition, un dépôt.
- **Participant** : Membre inscrit dans un groupe de travail. Un membre participe à cinq groupes au plus par défaut.
- **Liste d'attente** : Les membres qui attendent une place dans un groupe complet.
- **Itération (cycle)** : Période de travail à durée limitée, à l'issue de laquelle le groupe vote sur les amendements au document sur lequel il travaille. Sa durée et son mode sont choisis par les participants.
- **Mode wiki** : Mode de co-écriture où chaque modification enregistrée produit une nouvelle version, sans validation.
- **Mode avec amendements** : Mode de co-écriture en parallèle : chacun modifie de son côté, puis les modifications sont mises en concurrence par le vote.
- **Amendement** : Une ou plusieurs modifications corrélées, réunies par une même intention et justifiées par leur auteur.
- **Empreinte** : Empreinte SHA-256 des octets canoniques d'un texte, d'une liste ou d'un dossier. Elle désigne la version exacte utilisée pour un vote ou un calcul. La sérialisation canonique est définie dans [[rKA Dossiers de calcul et seuils entiers]].
- **Scrutin** : La définition d'un vote : la question, les candidats, les dates, la méthode, les seuils et leurs assiettes. Elle référence par empreinte la charte, le corps électoral figé et les vues utilisées.
- **Bulletin** : Le vote d'un membre : un fichier signé, un par votant.
- **Jugement majoritaire** : Méthode de vote de Balinski et Laraki. Chaque votant attribue une mention aux candidats qu'il juge, parmi sept, de « Excellent » à « À rejeter ». Les candidats sont comparés par leur mention majoritaire et leur classement majoritaire. Le calcul, le sens du tri et les vecteurs de test sont définis dans [[rKA Jugement majoritaire : algorithme et vecteurs de test]] ; chaque scénario déclare les adaptations de profils et l'issue des égalités qui lui sont propres.
- **Mention majoritaire** : Mention obtenue par médiane inférieure dans le profil trié de la plus favorable à la moins favorable. Pour un effectif pair `n`, elle occupe la position `(n+2)/2` dans ce tri. Le pseudo-code et les exemples chiffrés figurent dans [[rKA Jugement majoritaire : algorithme et vecteurs de test]].
- **Classement majoritaire** : Comparaison lexicographique des valeurs majoritaires obtenues en retirant successivement une occurrence de la mention majoritaire de chaque profil. L'algorithme et les cas d'égalité parfaite sont définis dans [[rKA Jugement majoritaire : algorithme et vecteurs de test]].
- **Mention** : L'appréciation qu'un votant attribue à un candidat dans un scrutin au Jugement Majoritaire. Il y en a sept, de « Excellent » à « À rejeter ». Le mot est réservé à ce sens. Un candidat sans jugement n'a pas reçu de rejet réel. Une mention synthétique produite par une règle de calcul est distinguée d'un jugement réel.
- **Règle R** : Adaptation déclarée d'un scrutin à jugements partiels. Elle construit un profil adapté pour le classement et les seuils de mention que le scénario déclare calculés sur ce profil, à partir des jugements réels et de mentions synthétiques « À rejeter », sans les confondre avec des jugements réels ni les compter dans un quorum de jugements réels. Sa formule et le contenu du dossier sont définis dans [[rKA Dossiers de calcul et seuils entiers]] ; son application est déclarée par le scénario.
- **Dépouillement** : Le calcul déterministe du résultat d'un scrutin, que chacun peut refaire et doit trouver identique. Pour un Jugement Majoritaire, il applique [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et les règles locales déclarées par le scénario.
- **Scrutin scellé** : Scrutin où chaque votant ne publie d'abord que l'empreinte de son bulletin, et ne le révèle qu'après la clôture. Le scénario 05 précise que son quorum porte sur les engagements valides.
- **Quorum** : Seuil minimal requis pour qu'un calcul produise l'effet prévu. Son assiette est explicite : participants pour une activation absolue, engagements valides pour le scrutin du scénario 05, ou jugements réels pour le scénario 31a. Il peut être un entier absolu ou une fraction entière.
- **Jeton de Priorité** : Marque de priorité qu'un membre pose sur un Problème publié. Chaque membre en a sept ; quand ils sont tous posés, il faut en reprendre un pour le placer ailleurs.
- **Avis** : *Avis d'un membre tiré au sort* : la réponse signée d'un membre vérificateur, d'un modérateur, d'un contrôleur de conformité ou d'un juré ; la décision se prend à la majorité des avis exprimés.
- **Rôle** : Qualité inscrite dans la fiche d'un membre à la suite d'un vote : autorité, examinateur, membre du comité. Il n'existe pas de compte privilégié.
- **Autorité** : Membre qui administre un dépôt et y fusionne ce qui est légal. C'est un greffier : il exécute, il ne décide pas. À la suite des règles définissant la constitution de la communauté, puis des groupes, tout membre de la communauté est autorité du dépôt de la communauté; tout participant à un groupe de travail est autorité du dépôt de ce groupe de travail.
- **Vérificateur** : Deux sens à distinguer. *Membre vérificateur* : membre tiré au sort pour vérifier l'identité d'un candidat. *Vérificateur* tout court : les scripts de contrôle, hébergés hors des dépôts, qui refusent toute écriture mal formée, mal signée ou illégale.
- **Processus (workflow)** : Document qui déclare les états d'un contenu, les passages permis d'un état à l'autre, qui peut les déclencher et à quelle condition.
- **Transition** : Le passage d'un contenu d'un état à un autre. Elle est légale si la définition du processus l'autorise et si ses conditions sont réunies.
- **Tirage au sort vérifiable (tiré au sort)** : Désignation d'un membre, d'un candidat ou d'une option par un calcul que chacun peut refaire, à partir d'une graine publique dont le périmètre et la source sont consignés dans le dossier. Pour les tirages de membres, la graine est imprévisible selon les scénarios applicables. Dans Kunereti, tout tirage au sort est vérifiable : « tiré au sort » veut toujours dire cela. Le tirage entre amendements en égalité parfaite relève du scénario 20 et de [[rKA Jugement majoritaire : algorithme et vecteurs de test]].
- **Jury** : Membres tirés au sort pour trancher un signalement ou la contestation d'un scrutin.
- **Message** : Petit fichier signé qui cite l'objet dont il parle et, le cas échéant, le message auquel il répond.
- **Fil de discussion** : L'ensemble des messages qui citent le même objet.
- **Notification** : Information calculée par l'appareil du membre à partir de ce qui a changé depuis sa dernière synchronisation. Aucun serveur ne l'envoie.
- **Signalement** : Message par lequel un membre ou l'agent veilleur demande qu'un jury examine un contenu.
- **Masquer** : Décision d'un jury : le contenu n'est plus affiché, mais il reste dans l'historique.
- **Agent** : Modèle de langage muni d'une clé, d'une mission et d'un périmètre d'écriture limité, déclarés dans une fiche votée par la communauté. Cinq agents : curateur, assistant d'amendement, synthétiseur, traducteur, veilleur de modération.
- **Exécutant** : Le membre volontaire ou la tâche planifiée qui fait tourner un agent pour le compte de la communauté.
- **Objet dérivé** : Contenu produit par un agent ou par un calcul, que l'on peut effacer et recalculer : synthèse, traduction, index, mention synthétique. Il ne constitue pas un acte réel et ne compte pas dans un quorum de jugements réels. Lorsqu'une règle comme R l'utilise pour un classement, son effet est limité à ce calcul et le dossier le distingue des actes réels.
- **Synthèse** : Résumé d'un fil ou d'une itération rédigé par un agent, toujours marqué comme tel.
- **Lien de catalogue** : Référence signée d'une communauté vers une autre. La fédération est la somme de ces liens.
- **QR code** : L'image qui contient l'adresse du dépôt de communauté et l'empreinte de sa clé racine. On rejoint une communauté en le scannant.
- **Observateur** : Membre qui suit un groupe de travail sans y participer : il lit, apporte des arguments, ne vote pas.
- **Statut de membre** : Qualité qui ouvre des droits différents selon la charte, par exemple membre ordinaire et coopérateur. Un droit peut être suspendu et rétabli. Un membre suspendu est exclu des membres susceptibles de voter pour les calculs futurs, selon les scénarios 40 et 31a.
- **Quarantaine** : Délai pendant lequel une personne qui a quitté la communauté ne peut pas y être réadmise (180 jours dans KuneAgi).
- **Modération avant publication** : Option de la charte : tout nouveau contenu est relu par des membres tirés au sort, qui ne jugent que sa forme. À ne pas confondre avec le signalement, qui intervient après coup.
- **Principes** : Les valeurs et règles de fond de la communauté, auxquelles une proposition doit être conforme pour être soumise à tous.
- **Note de comportement coopératif** : Option de la charte : note tirée des appréciations (+1, 0, −1) que les participants d'un groupe se donnent quand l'un d'eux en sort, et qui s'efface avec le temps.
- **Centre d'intérêt** : Recherche mémorisée par un membre sur son appareil, sous forme de phrase logique connectant des étiquettes de la liste fixe, qui l'alerte quand un contenu nouveau y répond.
- **Durée de validité d'une décision** : Délai pendant lequel on ne peut pas remettre au vote une décision déjà prise : nouvelle demande d'entrée, d'exclusion, ou nouveau signalement.
- **Clé racine** : La clé d'origine d'une communauté, dont découle la confiance dans ses autorités.
