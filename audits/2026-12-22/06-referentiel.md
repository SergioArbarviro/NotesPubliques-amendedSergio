# Référentiel, évolution des constats et contrôles

[Retour au bilan](README.md) · [Matrice des 45 parcours](05-recette.md) · [Audit initial du 16](../2026-12-16/README.md) · [Suivi du 19 sur sa branche](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/fbad5f7bc98aa49599d2a3e84f047d40875e98a6/audits/2026-12-19/04-suivi-du-16.md)

<a id="d1"></a>

## D1 · Quelle version remettre à une équipe de développement ?

**Référence auditée.** [Branche master, révision 2e09c76 du 21 décembre 2026 à 23 h 07, heure de Paris](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/tree/2e09c7633918a1cfa026f7e8532349eecc970d92). Le guide désigne l’analyse, le glossaire et les fiches rKA ou KR du dossier consolidé. La présentation, citée par l’analyse, sert à comparer la promesse et les règles. Les 144 fichiers de « Travail - ne pas utiliser » ne complètent aucune règle manquante. Les anciens audits fournissent des points de comparaison. [Guide, l. 1–4][src-R-1-4] · [Analyse, l. 34–48][src-A-34-48]

La référence locale `origin/reteKuneAgi` s’arrête à `083c670`, le 16 décembre. Cette révision est un ancêtre de `master`, qui contient les fiches consolidées plus récentes. C’est pourquoi l’audit porte sur `master`. La comparaison est établie sur les objets Git disponibles localement.

La révision contient 202 fichiers suivis, dont 48 dans le consolidé, 144 dans le travail préparatoire, huit dans l’audit du 16, un README racine et un marqueur de publication. Les 201 documents sont en Markdown. Le projet se déclare non implémenté. Aucun comportement d’un logiciel déployé n’a été observé. [Analyse, l. 38–39][src-A-38-39]

### Ce qui a changé

Le [différentiel des deux révisions](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/compare/3641ec5281d7e12929519b99ffc688e68ee26dc1...2e09c7633918a1cfa026f7e8532349eecc970d92) couvre 27 commits et 16 fichiers, tous dans le consolidé. Les 1 012 lignes ajoutées et 43 retirées correspondent au bilan net entre ces versions.

| Mesure | Révision du 18 à 23 h 53, audit du 19 | Révision du 21 à 23 h 07, audit du 22 |
| --- | ---: | ---: |
| Documents dans le consolidé | 37 | 48 |
| Scénarios de l’analyse | 45 | 45 |
| Fiches rKA | 23 | 34 |
| Fiches KR | 10 | 10 |
| Parcours dotés d’une fiche | 33 | **44** |
| Parcours avec résumé seul | 12 | **1** |
| En-têtes YAML lisibles | 36 | 47 |
| Renvois doubles crochets sans cible locale | 24 sur 60 | 24 sur 71 |

**Onze ajouts** couvrent les échanges privés (27a, 27b), le signalement et la traduction (28, 29), la priorité et la sélection (30a, 30b, 31), les appréciations, l’inactivité et la conformité (45, 46a, 46b, 47). **Cinq modifications** concernent l’analyse, le glossaire et les fiches 15, 41 et 44. La seule fiche manquante dans le catalogue est 52. Les numéros 6 et 34, évoqués dans les audits pour les mandats et les recours, ne s’ajoutent pas au dénominateur de 45. [Analyse, l. 396–420][src-A-396-420] · [33, l. 51][src-33-51]

### Navigation et autorité des textes

- Les 44 fiches ont chacune les rubriques résumé, acteurs, prérequis, étapes et diagramme de séquence. Dix lignes « Fiche » de l’analyse sont des liens wiki directs vers KR. Les 35 autres sont du texte, dont la ligne de 52 sans fichier correspondant. La [matrice](05-recette.md) fournit un chemin cliquable pour chaque numéro.
- Les 24 occurrences sans cible correspondent à **15 noms distincts**. Dix retours pointent vers « KR Analyse ». Douze renvois historiques KR restent non résolus dans le tableau de l’analyse. Les deux autres visent « MU Analyse par chat GPT » et « reteKuneAgi ». Liens externes au dossier et renvois historiques peuvent être intentionnels. Les qualifier ou les remplacer par des liens de provenance explicites. [Analyse, l. 34–46][src-A-34-46] · [Analyse, l. 443–456][src-A-443-456]
- La présentation contient dix références de croquis échappées, comptées séparément des doubles crochets actifs. L’analyse en annonce quatorze. Aucune illustration de cette série n’est livrée dans le consolidé. Revoir la promesse et joindre des versions accessibles ou des liens stables si ces écrans doivent guider la conception. [Analyse, l. 45][src-A-45] · [Présentation, l. 212][src-P-212] · [Présentation, l. 456][src-P-456]
- L’analyse cite un dépôt de contenus, la présentation dessine un dépôt d’idées, 01a et 14a utilisent le dépôt de communauté puis un dépôt par groupe. Le glossaire évoque cinq agents dont un curateur, contre quatre dans le tableau de la présentation. Établir la liste des dépôts et agents du profil rKA. [Analyse, l. 426][src-A-426] · [Présentation, l. 530–544][src-P-530-544] · [01a, l. 53][src-01a-53] · [14a, l. 59][src-14a-59] · [Glossaire, l. 147][src-G-147] · [Présentation, l. 618–623][src-P-618-623]

**Priorité documentaire proposée.** Établir un contrat versionné pour les règles obligatoires et un dictionnaire de paramètres pour les choix permis à la charte. Générer les tableaux de valeurs depuis cette source. Les scénarios doivent citer le contrat testé et afficher les paramètres de l’exemple. Réserver la présentation et les repères historiques aux explications. Aujourd’hui, aucune règle générale ne permet de résoudre une contradiction par la seule date du fichier.

<a id="d2"></a>

## D2 · Ce qui peut être lu automatiquement

Le fichier de consignes est le seul sans en-tête. Les 47 autres en-têtes sont lisibles avec PyYAML et ont 47 identifiants distincts. Tous portent le statut de brouillon. Seule la présentation porte `metadata_verifiees: true`. Ce champ indique l’état des métadonnées et ne tient pas lieu de validation métier.

| Point contrôlé | Résultat et action proposée |
| --- | --- |
| Identifiants | Si les UID des notes doivent suivre la [spécification ULID](https://github.com/ulid/spec#canonical-string-representation), 02 contient 25 caractères et 03c se termine par un L exclu de l’alphabet. Clarifier ce choix avant de modifier des identifiants référencés. [02, l. 22][src-02-22] · [03c, l. 23][src-03c-23] · [Présentation, l. 742][src-P-742] |
| Exemple d’amendement | Le YAML se lit mais `ideas` est une chaîne. Les barres obliques inverses restent dans `base\_digest`, `conflicts\_with` et `to\_vote`. Spécifier les types attendus et retirer les échappements d’édition du bloc de code. [Présentation, l. 551–568][src-P-551-568] |
| Exemple de processus | Le parseur échoue ligne 581 à l’ouverture de la liste de rôles. Traiter ces blocs comme exemples à valider par un schéma et un test de transition. [Présentation, l. 577–584][src-P-577-584] |
| Portée des données signées | La présentation cite un format de canonicalisation de l’en-tête. Le corps, les pièces, les liens, l’encodage, les versions visées et les champs calculés doivent être décrits sans ambiguïté. Fournir des fichiers de référence et le résultat attendu de deux lecteurs indépendants. [Présentation, l. 549–568][src-P-549-568] · [Présentation, l. 739–742][src-P-739-742] · [Glossaire, l. 107–116][src-G-107-116] |
| Licence et migration | La présentation annonce l’AGPL v3 pour le code et évoque la reprise de l’existant. Aucun fichier de licence autonome n’apparaît à la racine de cette révision. Clarifier séparément les droits sur documents, illustrations et contributions avant redistribution. [Présentation, l. 491][src-P-491] · [Présentation, l. 663][src-P-663] |

### Paramètres à mettre en cohérence

| Paramètre | Lecture vérifiée | Action |
| --- | --- | --- |
| Modération, examen et signalement | Dix jours pour chacun dans le glossaire. Sept jours d’examen dans une hypothèse générale. Quinze jours dans la colonne historique de 2011. | Séparer références historiques, valeurs par défaut et valeurs d’une charte particulière. [Glossaire, l. 63–67][src-G-63-67] · [Analyse, l. 432][src-A-432] · [Analyse, l. 463–473][src-A-463-473] |
| Avertissement | « À fixer » dans le glossaire, quinze jours par défaut dans les deux fiches d’inactivité. | Définir la valeur et le traitement d’un avertissement plus long que le délai lui-même. [Glossaire, l. 92][src-G-92] · [46a, l. 49][src-46a-49] · [46b, l. 49][src-46b-49] |
| Modération et notation facultatives | Le glossaire les présente comme options. 14b exige une validation préalable et 44 s’appuie sur la note. | Décrire les chemins désactivés et les conditions du contrôle final. [Glossaire, l. 156–158][src-G-156-158] · [14b, l. 49][src-14b-49] · [44, l. 53][src-44-53] |
| Durées et validité des décisions | 44 et 28 attendent une durée de validité. Le glossaire la définit sans valeur chiffrée dans le tableau. La durée du vote est tantôt choisie par le groupe, tantôt attribuée à la charte. | Distinguer vote d’amendements, vote de publication et vote d’admission ou d’exclusion. [Glossaire, l. 68–75][src-G-68-75] · [Glossaire, l. 160][src-G-160] · [21, l. 58][src-21-58] · [44, l. 48][src-44-48] · [28, l. 46][src-28-46] |
| Sélection | La ligne sur le pouvoir du comité subsiste dans la colonne rKA. La fiche 31 prévoit quatre conditions puis trois cosignatures par défaut. | Aligner les textes sur le mécanisme choisi et lever la divergence sur la borne des jetons. [V1](01-decisions.md#v1) · [Analyse, l. 484][src-A-484] · [31, l. 51–53][src-31-51-53] |

<a id="suivi"></a>

## Suivi des 25 constats du 16 décembre

Les identifiants conservent le rattachement au premier audit. **Partiel** indique qu’une partie de la réponse figure dans les textes, avec un cas résiduel. **Ouvert** indique que le mécanisme décisif manque encore. Un constat est clos seulement si les cas en conflit admettent une réponse unique dans le profil documenté. La priorité indique l’usage concerné. P0 bloque la décision ou la protection attendue dans cet usage. P1 doit être réglé avant de généraliser le parcours.

| Repère | Priorité | État au 22 | Critère restant pour clore |
| --- | --- | --- | --- |
| [D1](#d1) | P1 | Partiel | Naviguer de l’analyse à chaque fiche et résoudre les conflits de sources. |
| [D2](#d2) | P1 | Partiel | Charger les exemples et valider leurs types, états et liens. |
| [I1](04-architecture.md#i1) | P1 | Partiel | Comparer deux restaurations et identifier la continuité de la communauté. |
| [I2](02-identites.md#i2) | P0 | Ouvert | Énumérer et tester la copie publique minimale. |
| [I3](02-identites.md#i3) | P0 | Ouvert | Router A et B avant contrôle d’unicité et aligner la borne de retour. |
| [I4](02-identites.md#i4) | P0 | Partiel | Réussir le premier échange après perte totale des clés. |
| [I5](02-identites.md#i5) | P0 | Partiel | Concilier 03b et 27b sur les écritures autorisées, le transit et la conservation. |
| [I6](04-architecture.md#i6) | P0 si actif | Partiel | Préserver la capacité de joindre tous les membres après un départ. |
| [I7](02-identites.md#i7) | P1 | Partiel | Traiter un vote antérieur à deux suspensions concurrentes. |
| [G1](03-groupes.md#g1) | P0 | Partiel | Réserver partout le statut de texte soumis à la version collective validée. |
| [G2](03-groupes.md#g2) | P1 | Partiel | Départager deux promotions, fixer les scrutins sans suffrage. |
| [G3](03-groupes.md#g3) | P1 | Partiel | Accueillir sans note et reconnaître l’activité wiki. |
| [G4](03-groupes.md#g4) | P1 | Partiel | Fusionner sans original, traiter jetons et archivage des groupes clos. |
| [G5](03-groupes.md#g5) | P0 si confidentiel | Partiel | Garantir la portée de lecture promise dès le premier envoi. |
| [G6](03-groupes.md#g6) | P1 | Partiel | Recalculer traductions, synthèses et alertes selon version et droits. |
| [V1](01-decisions.md#v1) | P0 | Partiel | Obtenir un résultat identique au seuil et en présence d’une concurrente sous quorum. |
| [V2](01-decisions.md#v2) | P0 | Partiel | Gérer deux gels locaux et l’absence de la dernière cosignature. |
| [V3](01-decisions.md#v3) | P0 | Partiel | Unifier les deux vues du jugement et le solde de chaque jeton. |
| [V4](01-decisions.md#v4) | P0 | Partiel | Donner un résultat complet aux égalités, à l’original gagnant et aux recouvrements. |
| [V5](01-decisions.md#v5) | P0 | Partiel | Contester une omission et rejouer les effets d’une annulation. |
| [A1](04-architecture.md#a1) | P0 | Ouvert | Réconcilier deux actes incompatibles légaux isolément. |
| [A2](04-architecture.md#a2) | P0 | Ouvert | Déterminer la réception et la procédure de panne à l’échéance. |
| [A3](04-architecture.md#a3) | P0 | Ouvert | Remplacer le dernier titulaire et valider une évolution du vérificateur. |
| [A4](02-identites.md#a4) | P0 | Partiel | Dupliquer ou fédérer sans élargir les lecteurs de l’historique réservé. |
| [A5](04-architecture.md#a5) | P1 | Partiel | Vérifier accessibilité, travail manuel et synchronisation sur téléphone. |

**Bilan de cette grille** — 20 partiels et 5 ouverts. Les avancées de 27b, 45–46, 31 et 30a–30b font passer I5, G3, V2 et V3 d’ouvert à partiel par rapport au relevé du 19. Les onze nouvelles fiches ne ferment à elles seules aucune des 25 familles de constats. Le risque G5 est prioritaire dès que la confidentialité avant validation est revendiquée.

<a id="controles"></a>

## Reproduire les contrôles exécutés

Depuis la racine du dépôt avec les deux révisions en historique, Python 3, PyYAML et Git. Exécution de référence avec Python 3.14.4, PyYAML 6.0.3 et Git 2.53.0. Les scripts ne nécessitent aucun accès réseau.

```sh
python3 audits/2026-12-22/inventaire.py
python3 audits/2026-12-22/cas_limites.py
```

- [inventaire.py](inventaire.py) lit les deux arbres Git par identifiant complet. Il confronte les titres numérotés de l’analyse aux noms des fiches, vérifie les rubriques et les UID, résout les doubles crochets sur les noms du seul consolidé et charge séparément les deux exemples YAML. L’erreur signalée sur le processus est un résultat du contrôle. Pour les diagrammes de séquence, le script compare les participants déclarés aux émetteurs et destinataires des messages reconnus. Le rendu Mermaid reste à vérifier.
- [cas_limites.py](cas_limites.py) calcule les seuils, distingue deux ordres de traitement du quorum, modélise des copies divergentes, énumère 27 combinaisons d’avis à trois et vérifie les exemples de capacités, de notes et d’annuaire. Un essai Git crée deux versions fictives dans un répertoire temporaire, remplace le texte puis réalise un clone complet local. Aucun dépôt du projet n’est modifié.
- Dans les 27 combinaisons, dix majorités sont favorables, dix défavorables et sept à égalité, silence compris. Les sept produisent un résultat différent entre admission et publication. Ces décomptes ne sont pas des probabilités.
- Les calculs illustrent les règles telles que transcrites dans le programme. Ils ne déduisent pas automatiquement le sens des textes. Les scénarios de [recette](05-recette.md) portent sur un futur logiciel. Les performances, l’accessibilité réelle, la protection effective en exploitation et la conformité juridique restent à évaluer dans leur contexte.

[src-R-1-4]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/Readme.md?plain=1#L1-L4
[src-A-34-48]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L34-L48
[src-A-38-39]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L38-L39
[src-A-396-420]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L396-L420
[src-33-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2033%20Refuser%20une%20fusion%20ill%C3%A9gale.md?plain=1#L51
[src-A-34-46]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L34-L46
[src-A-443-456]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L443-L456
[src-A-45]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L45
[src-P-212]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L212
[src-P-456]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L456
[src-A-426]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L426
[src-P-530-544]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L530-L544
[src-01a-53]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-01a-fonder-une-communaut%C3%A9-%C3%A0-partir-de-rien.md?plain=1#L53
[src-14a-59]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-14a-cr%C3%A9er-la-premi%C3%A8re-version-d-un-probl%C3%A8me-ou-d-une-proposition-d-action.md?plain=1#L59
[src-G-147]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L147
[src-P-618-623]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L618-L623
[src-02-22]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-02-rejoindre-une-communaut%C3%A9.md?plain=1#L22
[src-03c-23]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L23
[src-P-742]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L742
[src-P-551-568]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L551-L568
[src-P-577-584]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L577-L584
[src-P-549-568]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L549-L568
[src-P-739-742]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L739-L742
[src-G-107-116]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L107-L116
[src-P-491]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L491
[src-P-663]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L663
[src-G-63-67]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L63-L67
[src-A-432]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L432
[src-A-463-473]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L463-L473
[src-G-92]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L92
[src-46a-49]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-46a-constater-l-inactivit%C3%A9-d-un-participant-dans-un-groupe.md?plain=1#L49
[src-46b-49]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-46b-constater-l-inactivit%C3%A9-d-un-groupe.md?plain=1#L49
[src-G-156-158]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L156-L158
[src-14b-49]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-14b-ouvrir-un-groupe-de-travail.md?plain=1#L49
[src-44-53]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-44-admettre-ou-exclure-un-participant-par-un-vote-du-groupe.md?plain=1#L53
[src-G-68-75]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L68-L75
[src-G-160]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L160
[src-21-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-21-clore-l-it%C3%A9ration-publier-ou-continuer.md?plain=1#L58
[src-44-48]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-44-admettre-ou-exclure-un-participant-par-un-vote-du-groupe.md?plain=1#L48
[src-28-46]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-28-signaler-un-contenu-et-le-faire-juger.md?plain=1#L46
[src-A-484]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L484
[src-31-51-53]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31-s%C3%A9lectionner-une-proposition-d-action.md?plain=1#L51-L53
