# Audit rKA 01-decisions : analyse des réponses

> Analyse des observations d’Astra et des réponses ajoutées par Laurent. Ce document ne modifie ni la spécification ni l’audit. Il distingue le texte audité au 22 décembre 2026, les corrections faites ensuite et les questions qui restent ouvertes dans les versions publiques consultées le 29 décembre 2026.

## 1. Question et périmètre

La demande porte sur deux résultats :

1. identifier les manques ou faiblesses des réponses apportées à la fiche `01-decisions.md` ;
2. expliquer en langage clair les observations qui semblent mal comprises, puis donner un avis argumenté sur les solutions proposées par l’audit ou sur d’autres solutions possibles.

L’analyse couvre les cinq parties V1 à V5, y compris les paragraphes qui n’ont pas reçu de réponse directe. Elle ne refait pas un audit complet de reteKuneAgi et ne préjuge pas des autres fiches thématiques.

Quatre statuts sont utilisés :

- **Résolu** : la réponse et les fiches actuelles lèvent l’ambiguïté signalée ;
- **Partiel** : le principe est clarifié, mais des cas ou des règles d’exécution restent à définir ;
- **Non répondu** : l’observation reste sans réponse ou sa réponse ne traite pas le problème posé ;
- **À clarifier** : un malentendu empêche de comparer utilement la réponse et l’observation.

## 2. Synthèse exécutive

### Les sept conclusions principales

1. **Plusieurs réponses sont de vrais progrès.** La borne inclusive des seuils, le cas X/Y/Z, la conservation du texte original, la suppression des cosignatures dans les scénarios 20 et 31a et la sélection propre à chaque Problème ne doivent pas être rouverts sans nouvelle raison.
2. **La faiblesse principale est la réponse sur les CRDT.** Un CRDT fait converger des données selon une règle de fusion. Il ne décide pas, à lui seul, quelle sélection métier fait foi, ni comment réparer des restitutions de jetons ou des engagements externes déjà produits sur des copies isolées.
3. **Le déterminisme doit être écrit dans rKA, pas seulement renvoyé à un algorithme général.** Il faut préciser la variante du Jugement Majoritaire, les entrées modifiées par la règle R, les dénominateurs, les vues de référence et le sort des égalités parfaites. Un hasard local contredit l’exigence actuelle de dépouillement déterministe.
4. **Les jetons et les jugements ont besoin d’historiques canoniques et de traitements idempotents.** « Retirer avant de réallouer » est une règle locale utile, mais insuffisante lorsque deux copies allouent simultanément le même jeton. Le couple « restitution/rejeu » est expliqué en détail dans la partie V3.
5. **Le scrutin de charte et le recours sont les deux grands angles morts.** Le scénario 05 actuel ne définit toujours pas le quorum de l’exemple, le délai de révélation ou la règle de victoire. Il demande encore une co-signature. Le glossaire conserve encore la contestation d’un scrutin dans sa définition du jury.
6. **La visibilité des votes est un arbitrage démocratique, pas un point « sans enjeu ».** Des votes publics favorisent la vérifiabilité, mais peuvent aussi créer pression sociale, conformisme ou vote stratégique. Retarder les résultats officiels n’empêche pas la lecture de bulletins déjà publics.
7. **La priorité n’est pas d’ajouter davantage de procédure générale.** Il faut d’abord écrire quelques règles décisionnelles minimales et leurs jeux d’essai : vue de référence, conflit de sélection, rejeu d’un acte, égalité parfaite, quorum de charte et bulletin omis.

### Vue d’ensemble

| Partie | Appréciation globale | Priorité |
|---|---|---|
| V1, seuils et Jugement Majoritaire | Partiel : plusieurs corrections utiles, mais dénominateurs, règle R et égalités restent à consolider | Haute |
| V2, gel, réconciliation et sélection | Non résolu sur la réconciliation et les effets distribués | Critique |
| V3, jetons et jugements | Partiel : invariants locaux présents, historique canonique et idempotence manquants | Critique |
| V4, production de la version votée | Partiel : plusieurs branches sont maintenant écrites, propagation et cas limites incomplets | Haute |
| V5, charte, preuve et recours | Non répondu sur le quorum de charte et le recours ; visibilité à arbitrer explicitement | Critique |

## 3. Méthode et limites

L’audit renvoie à un instantané précis de la spécification au 22 décembre 2026. Les réponses ont été ajoutées dans plusieurs commits, notamment les 24 et 26 décembre. La règle R a été introduite le 23 décembre, avant les premières réponses du 24 décembre : elle peut donc être utilisée pour comprendre la réponse sur l’exemple A/B, mais elle constitue aussi un changement de règle qu’il faut évaluer pour lui-même. ([Audit 01-decisions avec réponses](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/master/audits/2026-12-22/01-decisions.md), [commit introduisant la règle R](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/commit/06810e480d78004ed3e76ed07d03a953a67827fd.patch), [dernier commit de réponses analysé](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/commit/4335170dcd4baaa8d6d5d68f93b4034185f1c0f1.patch))

Les fiches publiques de la branche `master` ont été consultées pour vérifier ce qui est réellement écrit aujourd’hui. Cette précaution évite deux écueils : reprocher une absence déjà corrigée, ou considérer qu’une réponse dans l’audit a été propagée partout alors qu’elle ne l’a pas été.

Pour expliquer la médiane et les CRDT, le rapport utilise aussi des références techniques secondaires. Ces références éclairent les concepts ; elles ne décident pas des choix propres à rKA. La page originale du PNAS n’a pas pu être lue automatiquement ; je n’ai donc pas utilisé son contenu pour affirmer le détail de l’algorithme. ([Article PNAS, accès non lisible](https://www.pnas.org/content/104/21/8720)) Le détail de la médiane inférieure s’appuie sur une référence secondaire, et non sur une lecture directe de l’article. ([Jugement majoritaire, référence secondaire](https://fr.wikipedia.org/wiki/Jugement_majoritaire))

## 4. Analyse détaillée

## V1 · Seuils et Jugement Majoritaire

### 4.1 Borne inclusive des seuils

**Statut : résolu sur la borne, partiel sur le dénominateur.**

**Observation de l’audit, en langage clair.** Avec 100 membres, « strictement plus de 20 % » exige 21 jetons, tandis que « au moins 20 % » en accepte 20. Ce n’est pas une différence de calcul informatique, mais deux règles démocratiques différentes. Votre réponse et le glossaire actuel retiennent la seconde lecture, avec `supérieur ou égal à 20 %`. La contradiction initiale est donc levée. ([Audit 01-decisions](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/master/audits/2026-12-22/01-decisions.md), [Glossaire métier actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md))

**Manque restant.** La réponse ne définit pas `M`, le « nombre total des membres ». Faut-il compter les membres suspendus sans droit de vote, les observateurs, les démissionnaires dont la sortie est en cours, et à quel instant ? Le scénario 40 exclut déjà une membre suspendue du corps électoral des nouveaux scrutins, et le scénario 38a écarte les bulletins d’un démissionnaire des scrutins ouverts. Ces éléments sont utiles, mais ils ne définissent pas encore la population de référence d’une sélection permanente dont le constat peut être fait sur des copies différentes. ([Scénario 40 actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-40-suspendre-et-r%C3%A9tablir-les-droits-d-un-membre.md), [scénario 38a actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38a-quitter-la-communaut%C3%A9.md))

**Avis et solution recommandée.** Distinguer trois notions : population des membres, corps électoral éligible et vue utilisée pour un calcul. Pour un seuil de 20 %, écrire la comparaison en entiers, `5 × jetons ≥ M`, afin d’éviter les arrondis. Pour une charte quelconque, utiliser une fraction entière `numérateur/denominateur`. Surtout, faire référence à une liste de membres et à une charte identifiés par leur empreinte dans le dossier de calcul. Les actes arrivés après cette vue restent en attente pour la vue suivante. Ce choix est plus reproductible que « le total des membres au moment où chaque application fait son calcul ».

### 4.2 Exemple A/B et règle R

**Statut : résultat cohérent sous une lecture, mais la phrase « quel que soit l’ordre » est trop forte et le quorum reste à préciser.**

**Explication concrète.** Dans l’exemple, A reçoit 19 « Excellent » et B reçoit 20 « Bien », avec un quorum de 20 jugements. La règle R actuelle prend le plus grand nombre de jugements reçus par une action concurrente, ici 20, et ajoute à A une abstention comptée comme « À rejeter ». Le profil retenu pour A est donc de 19 « Excellent » et 1 « À rejeter » ; sa médiane inférieure reste « Excellent ». B reste à « Bien ». A gagne donc le classement. Si le quorum compte uniquement les jugements réels, comme votre réponse semble l’indiquer, A ne l’atteint pas avec 19 jugements, tandis que B l’atteint sans arriver en tête. Aucune action ne satisfait alors toutes les conditions et le scrutin continue. Si les mentions synthétiques de la règle R comptaient aussi pour le quorum, A pourrait au contraire être sélectionnée. Cette distinction doit donc être écrite. ([Scénario 31a actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31a-s%C3%A9lectionner-une-proposition-d-action.md), [référence sur le Jugement Majoritaire](https://fr.wikipedia.org/wiki/Jugement_majoritaire))

**Faiblesse de la réponse.** L’audit ne proposait pas seulement de vérifier les conditions dans un autre ordre. Il proposait de **filtrer d’abord les actions au quorum**, puis de classer les restantes. Dans cette variante, A peut être exclue avant le classement et B peut gagner. Les deux algorithmes ne sont donc pas équivalents. Votre conclusion « le scrutin continue » est cohérente avec le scénario 31a actuel si le quorum y compte les jugements réels et si toutes les actions concurrentes sont classées, mais pas avec toutes les lectures possibles de l’ancien texte.

**Avis sur la règle R.** Elle résout une ambiguïté réelle, mais ce n’est pas une simple clarification de Balinski et Laraki : transformer des absences ou abstentions en mentions « À rejeter » modifie le pouvoir des participants et le résultat de certains scrutins. Si c’est le choix volontaire de rKA, il faut l’assumer comme une règle spécifique, la justifier et la tester. Sinon, il faut distinguer abstention, absence de jugement et rejet.

**Rédaction recommandée.** Écrire l’algorithme dans l’ordre : (1) figer la vue des actions publiées et conformes ; (2) compter les jugements réels de chaque action ; (3) appliquer la règle R au classement de toutes ces actions, si c’est le choix retenu ; (4) vérifier ensuite que l’action classée première satisfait aussi le quorum de jugements réels, la médiane requise, le seuil de jetons et l’absence de désélection ; (5) si elle ne les satisfait pas toutes, ne sélectionner personne et laisser le vote ouvert. Préciser le cas d’une action sans aucun jugement et celui où toutes les actions en ont zéro.

### 4.3 Médiane avec un effectif pair

**Statut : réponse exacte sur le fond si la variante originale est bien celle retenue, référence insuffisante dans rKA.**

**Explication en langage clair.** Avec 20 jugements, il n’y a pas une seule position centrale, mais deux : les positions 10 et 11. Dans la règle de Balinski et Laraki décrite par la référence consultée, on retient la **médiane inférieure**, donc la position 10. Pour 10 « Assez bien » et 10 « Bien », le résultat est ainsi « Assez bien », et non « Bien ». Le départage entre candidats ayant la même mention majoritaire se fait ensuite par retraits successifs de votes médians. ([Jugement majoritaire, principe de la médiane et départage](https://fr.wikipedia.org/wiki/Jugement_majoritaire))

**Appréciation de la réponse.** Dire « l’algorithme publié définit cette règle de manière univoque » est donc défendable sur le principe. En revanche, les fiches rKA parlent seulement d’un « algorithme publié » sans identifier précisément l’ouvrage, la version, le rang médian ou l’adaptation aux sept mentions et à la règle R. Deux implémentations peuvent toutes deux prétendre suivre « le Jugement Majoritaire » tout en produisant des résultats différents sur les cas limites. ([Scénario 20 actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-20-d%C3%A9pouiller-le-scrutin-de-jugement-majoritaire-et-produire-la-nouvelle-version.md), [Glossaire métier actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md))

**Solution recommandée.** Employer le terme précis « mention majoritaire calculée par médiane inférieure », donner une référence bibliographique complète et publier un pseudo-code ainsi que des vecteurs de test : effectif impair, effectif pair, deux mentions centrales différentes, égalité de médiane, départage récursif et égalité parfaite finale. La proposition de l’audit sur ce point est donc bonne, mais elle peut être satisfaite sans réécrire toute la théorie dans chaque scénario.

### 4.4 Égalité parfaite entre deux actions

**Statut : réponse insuffisante.**

**Pourquoi le hasard « de facto » pose problème.** Deux applications qui reçoivent les mêmes actes doivent aboutir au même résultat. Si chacune tire localement au sort, elles peuvent désigner des gagnantes différentes. L’ordre de synchronisation ne doit pas non plus devenir une règle cachée. De plus, deux actions ayant exactement le même profil de jugements ne sont pas nécessairement équivalentes en coûts, risques, calendrier ou conséquences pour les personnes concernées. ([Glossaire métier actuel, dépouillement déterministe](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md))

**Solutions possibles.**

- **Maintenir le vote ouvert**, comme le propose l’audit, avec une règle de réexamen. C’est ma recommandation pour la sélection d’une action : de nouveaux jugements peuvent départager les actions et aucune ressource n’est engagée sur un hasard.
- **Prévoir un tirage vérifiable**, si la communauté veut absolument trancher : graine publique définie dans la charte, dossier de clôture identifier par empreinte et algorithme reproductible. Ce n’est pas un hasard local.
- **Conserver le statut actuel** lorsqu’une action est déjà sélectionnée et qu’une autre arrive exactement à égalité. C’est une règle conservatrice simple, mais elle doit être écrite et sa légitimité démocratique acceptée.

Pour les durées d’itération, maintenir le vote ouvert indéfiniment peut bloquer le groupe. Une valeur par défaut conservatrice, par exemple les durées courantes, est préférable à un tirage implicite.

### 4.5 Entrées différentes dans les scénarios 19 et 30b

**Statut : non répondu directement.**

**Observation clarifiée.** Dans le scénario 19, chaque votant attribue une mention à chaque version candidate. Dans le scénario 30b, le jugement est porté sur une Proposition d’Action et stocké sur son compte et sur le document de cette action. On ne peut donc pas appliquer sans adaptation un algorithme qui suppose que tous les votants ont noté tous les candidats. La règle R est précisément une tentative de combler cet écart, mais elle doit être reliée explicitement aux deux régimes de vote. ([Scénario 19 actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-19-voter-les-amendements-au-jugement-majoritaire.md), [scénario 30b actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30b-porter-un-jugement-sur-une-proposition-d-action.md))

**Solution recommandée.** Publier une petite matrice : qui peut juger, combien d’actions il peut juger, ce que vaut une absence, comment une révision remplace la précédente, quelles mentions réelles entrent dans le quorum et quelles mentions synthétiques éventuelles entrent seulement dans le classement. Cette matrice lèvera une grande partie des ambiguïtés de V1 et V3.

## V2 · Gel, réconciliation et sélection

### 4.6 Deux forges isolées et réponse « les CRDT résolvent »

**Statut : malentendu technique principal, problème non résolu.**

**Explication en langage clair.** Un CRDT est une structure de données répliquée dont les copies finissent par converger après fusion. Cela suppose une sémantique de fusion définie : union, règle du dernier auteur gagnant, suppression gagnante, conservation de plusieurs valeurs concurrentes, etc. La convergence ne garantit pas que le résultat fusionné respecte une règle métier comme « un seul jeton alloué à la fois » ou « une seule action sélectionnée par Problème ». Pendant la partition, deux copies peuvent en outre avoir produit des effets différents avant même la fusion. ([Présentation générale des CRDT et de leurs limites](https://en.wikipedia.org/wiki/Conflict-free_replicated_data_type), [explication technique complémentaire](https://simongui.github.io/distributed-systems/crdt.html))

Dans l’exemple de l’audit, une copie peut constater les conditions pour A, une autre pour B. Chaque copie peut enregistrer une sélection, restituer des jetons et informer une équipe. Après fusion, les fichiers peuvent converger vers un état qui contient encore deux sélections, ou vers une seule sélection choisie par une règle automatique, mais les effets déjà produits ne disparaissent pas magiquement. La réponse « les CRDT résolvent » ne dit ni quelle règle de fusion s’applique ni comment compenser ces effets.

**Solutions possibles.**

1. **Unicité forte avec coordination** : une sélection ne devient effective qu’après un accord sur une vue commune. Cela préserve l’unicité, mais une copie isolée ne peut plus sélectionner pendant la partition.
2. **Unicité à terme avec effets provisoires** : chaque copie peut calculer une sélection locale provisoire, mais aucun effet externe irréversible n’est produit avant stabilisation. Après fusion, une règle déterministe n’en conserve qu’une et les effets de l’autre sont compensés si nécessaire.
3. **Acceptation de plusieurs sélections** : le système autorise explicitement plusieurs actions sélectionnées pour un même Problème. C’est cohérent techniquement, mais cela change le modèle de ressources et contredit l’idée d’une sélection courante unique.

**Ma recommandation.** Pour rKA, choisir explicitement la deuxième voie si l’objectif est de rester utilisable pendant les partitions : actes signés en ajout seul, calcul déterministe depuis une vue identifiée par empreinte, enregistrement de sélection référençant cette vue, règle de remplacement après fusion et effets idempotents ou compensables. Si un effet est irréversible, il faut accepter une fenêtre de convergence et éventuellement de contestation avant de l’exécuter. Après interruption, la reprise doit identifier les effets déjà confirmés et ne produire que les effets manquants, sans les répéter. La question n’est donc pas seulement « faut-il des CRDT ? », mais quel compromis retenir entre disponibilité locale, unicité globale et irréversibilité des effets.

### 4.7 Une sélection propre à chaque Problème

**Statut : principe clarifié, conditions de remplacement encore imprécises.**

La réponse et le scénario 31a actuel retiennent une sélection propre à chaque Problème, révisable si les cinq conditions se réunissent pour une autre action. C’est un choix cohérent avec un vote permanent. En revanche, « obtenir un meilleur résultat au Jugement Majoritaire si le Problème atteint à nouveau le quorum de jetons » ne suffit pas : il faut aussi le quorum de jugements, la médiane requise et l’absence de désélection. Seule une action ayant franchi le contrôle de conformité 47 et été publiée est candidate. ([Scénario 31a actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31a-s%C3%A9lectionner-une-proposition-d-action.md))

L’expression « tant pis pour elle » peut traduire un choix assumé d’ouverture continue, mais elle masque le coût réel : une première sélection peut déjà avoir restitué des jetons, informé une équipe ou engagé des acteurs externes. Il faut donc écrire non pas une date limite d’admission, si vous ne la voulez pas, mais les conséquences d’une sélection révisable. Le droit de soumettre une nouvelle action doit être renvoyé à son scénario de création, sans créer de date d’admission spécifique si le vote est réellement continu.

**Formulation recommandée.** « Il existe au plus une action sélectionnée courante par Problème, révisable en continu. L’état de chaque action est enregistré pour le couple (Problème, action). Seule une action publiée et déclarée conforme est candidate. Tout nouveau constat référence une vue complète et vérifie que les cinq conditions sont satisfaites. Seuls les jetons encore alloués à ce Problème et pas déjà restitués sont restitués, une seule fois par allocation. Les effets sur l’ancienne équipe et sur les engagements externes sont traités par des actes de remplacement et de compensation. »

### 4.8 Rejet de toute la séquence proposée par l’audit

**Statut : rejet possible sur la forme, mais plusieurs besoins de fond restent sans réponse.**

Vous pouvez légitimement refuser des dates d’admission fixes, trois cosignatures ou une procédure trop lourde pour un premier essai. Cela ne répond toutefois pas aux questions suivantes : quel dossier d’entrées a été utilisé, que faire de deux dossiers concurrents, quel est le sort des actes pendant la vérification, comment reprendre après interruption, comment éviter une double restitution et comment transférer ou clore une équipe. Pour le scénario 31b, il reste aussi à préciser l’égalité exacte à l’échéance et la réception simultanée d’une acceptation dans l’équipe et d’une demande de désélection. ([Scénario 31b actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31b-mettre-en-%C5%93uvre-une-proposition-d-action-s%C3%A9lectionn%C3%A9e.md))

**Avis sur la proposition de l’audit.** Sa séquence en six étapes est plus prescriptive que nécessaire, mais son contenu minimal est pertinent. Je recommande de la remplacer par un **dossier de décision** court contenant : identifiant du Problème, empreintes de la charte, de la population, des actions, des jugements et des jetons, résultat du calcul, identifiants des allocations restituées et état des effets. Les étapes de cosignature et de contestation peuvent être discutées séparément.

## V3 · Jetons et jugements

### 4.9 Retrait avant réallocation et deux allocations concurrentes

**Statut : règle locale valide, conflit distribué non résolu.**

**Explication.** Votre réponse impose qu’un retrait soit enregistré avant une nouvelle allocation. Sur une copie unique, le Vérificateur peut effectivement refuser une allocation qui ne respecte pas cet état. Mais si deux copies isolées voient le même jeton comme libre, chacune peut enregistrer une allocation valide localement, l’une vers P et l’autre vers Q. À la fusion, « le retrait doit précéder » ne dit pas laquelle des deux allocations doit être conservée. Le scénario 30a actuel contrôle la signature, l’état local, le plafond et l’unicité, sans donner cette règle de conflit. ([Scénario 30a actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30a-prioriser-un-probl%C3%A8me.md))

**Solution recommandée.** Donner à chaque jeton numéroté un historique signé : identifiant du jeton, identifiant unique de l’événement, empreinte de l’événement précédent et nouvel état. Une allocation référence l’état exact qu’elle prétend remplacer. Une dépendance absente reste en attente. En cas de deux allocations concurrentes incompatibles, le plus sûr est de marquer le jeton **en conflit et indisponible pour le comptage** jusqu’à une résolution signée par son propriétaire, plutôt que de laisser le premier fichier arrivé ou une horloge locale décider. La proposition de l’audit sur la dépendance à l’état précédent est donc bien fondée.

### 4.10 « Restitution » et « rejouer » : explication du point incompris

**Statut : à clarifier ; la proposition de l’audit est pertinente.**

**Restitution** veut dire ici le retour automatique d’un jeton numéroté à son propriétaire lorsqu’une action est sélectionnée. Ce n’est pas la création d’un nouveau jeton. Le scénario 31a demande cette restitution après la sélection. ([Scénario 31a actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31a-s%C3%A9lectionner-une-proposition-d-action.md))

**Rejouer** veut dire traiter une seconde fois le même événement signé, par exemple parce qu’une synchronisation ou une reprise après interruption le transmet à nouveau. Ce n’est pas une nouvelle allocation volontaire par le membre.

Prenons le jeton n° 3 de Chloé :

1. une allocation signée `A` place le jeton n° 3 sur le Problème P ;
2. la sélection d’une action répondant à P produit une restitution signée `R`, qui doit désigner précisément l’allocation `A` ;
3. le jeton n° 3 redevient disponible, puis une nouvelle allocation signée `B` le place sur Q ;
4. lors d’une synchronisation, l’événement `R` est reçu une seconde fois.

Un traitement naïf de `R`, « restituer le jeton n° 3 », pourrait alors retirer à tort le jeton de Q. Le traitement correct doit reconnaître que `R` a déjà été appliqué à `A` et ne rien faire. C’est exactement le risque signalé par l’audit.

**Solution recommandée.** Chaque acte porte un identifiant unique. La restitution référence à la fois la sélection et l’allocation précise qu’elle termine. Chaque application conserve les identifiants déjà traités et le rejeu du même acte est une opération sans effet. Ajouter ce cas comme test obligatoire : `A`, puis `R`, puis `B`, puis rejeu de `R` ; le jeton doit rester sur Q et les soldes ne doivent pas changer.

### 4.11 Remplacement de « Passable » par « Bien »

**Statut : réponse partielle.**

Dire que « ce qui compte est le dépôt où le document est travaillé » désigne un dépôt de référence, mais ne définit pas encore la révision canonique entre le compte du membre, le document de l’action et les copies qui ne se sont pas encore synchronisées. Le scénario 30b actuel demande un nouveau fichier signé « en remplacement du précédent », sans identifiant de révision ni règle explicite de conflit. ([Scénario 30b actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30b-porter-un-jugement-sur-une-proposition-d-action.md))

**Solution recommandée.** Constituer une seule série signée par membre, action, Problème et version de l’action. Chaque nouveau jugement porte un numéro de révision ou l’empreinte du jugement remplacé. Le compte et le document sont deux projections reconstruites depuis cette série, pas deux sources de vérité indépendantes. Il faut aussi préciser le sort des jugements lorsque la version de l’action change et ceux qui arrivent après la clôture. La proposition de l’audit sur ce point est claire et directement utilisable.

### 4.12 Une action répond à P et Q

**Statut : périmètre des jetons clarifié, statut global et mise en œuvre restant à définir.**

Votre réponse est cohérente avec une sélection par Problème : si l’action gagne pour P, seuls les jetons alloués à P sont restitués et Q continue son propre processus. Il reste à définir si l’action possède un statut global « sélectionnée » ou un statut par couple (Problème, action), si les jugements recueillis pour P peuvent servir à Q et comment une même équipe peut mettre en œuvre une action retenue pour plusieurs Problèmes sans double engagement de ressources.

**Avis.** Je recommande de stocker la décision au niveau du couple (Problème, action), puis de traiter séparément la décision de mise en œuvre commune. Cela évite qu’une victoire sur P gèle artificiellement Q, tout en rendant visibles les dépendances entre les deux décisions.

### 4.13 Réduction du nombre de jetons par une nouvelle charte

**Statut : non répondu.**

L’audit signale à juste titre qu’une charte peut faire passer le nombre de jetons de sept à cinq alors que des membres en ont déjà sept alloués. Il faut définir la version de charte applicable à chaque ancien calcul et le sort des allocations existantes.

**Solutions possibles.**

- **Maintien transitoire** : les jetons existants restent valides jusqu’à leur retrait naturel ; seules les nouvelles allocations sont plafonnées au nouveau nombre. C’est la solution la plus simple et la moins arbitraire.
- **Retraits choisis** : chaque membre signe quels jetons excédentaires il retire avant une date d’effet. Plus contraignant, mais plus rapide.
- **Retrait automatique** : possible seulement si une règle déterministe et légitime désigne exactement les allocations supprimées ; je le déconseille sans consentement, car cela change rétrospectivement des priorités déjà exprimées.

Dans tous les cas, un ancien dépouillement doit rester rejouable avec l’empreinte de l’ancienne charte et l’ancienne liste de membres.

## V4 · Production de la version votée

### 4.14 Texte original gagnant, aucun bulletin, aucun amendement

**Statut : globalement résolu, avec une branche de clôture à expliciter pour zéro bulletin.**

- **Texte original gagnant** : votre réponse est exacte. Il faut seulement ajouter que les amendements concurrents passent à `rejected` et qu’aucun faux amendement gagnant n’est créé. Le scénario 20 actuel conserve l’original par défaut. ([Scénario 20 actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-20-d%C3%A9pouiller-le-scrutin-de-jugement-majoritaire-et-produire-la-nouvelle-version.md))
- **Aucun bulletin** : la conservation de l’original est écrite, mais la réponse ne décrit pas toute la transition demandée. Il faut prévoir une clôture signée sur une liste vide, aucune médiane calculée, conservation de l’original, rejet des amendements éventuels et validation formelle de ce dépouillement vide avant le passage au scénario 21.
- **Aucun amendement** : la réponse est maintenant bien reflétée par le scénario 20 : le scénario 19 n’est pas déclenché, l’étape 2 conserve la version inchangée, puis le scénario 21 organise le vote de publication ou de poursuite. C’est un point résolu.

### 4.15 Suppression des cosignatures

**Statut : résolu dans les scénarios 20 et 31a, propagation incomplète.**

La suppression lève le blocage précis « une seule cosignature et aucune nouvelle tentative », ainsi que celui de V2 où le vote restait figé avec seulement deux cosignatures sur trois. Avec l’absence de quorum de participation, un seul bulletin peut désormais décider : c’est un choix démocratique à assumer, pas seulement une simplification technique. ([Scénario 20 actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-20-d%C3%A9pouiller-le-scrutin-de-jugement-majoritaire-et-produire-la-nouvelle-version.md)) La suppression ne définit pas à elle seule la réconciliation distribuée ni la reprise après interruption décrites en V2. Surtout, le scénario 05 actuel demande encore, à son étape 6, que le dépouillement soit « rejoué et co-signé par plusieurs membres (scénario 20) ». La suppression n’a donc pas été propagée à toute la procédure de charte. ([Scénario 05 actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2005%20Modifier%20la%20charte%20par%20un%20scrutin%20scell%C3%A9.md))

**Avis.** Conserver la suppression dans 20 et 31a est un choix défendable si la clôture signée et le Vérificateur suffisent. Il faut alors aligner 05 et écrire quelle validation remplace la cosignature, sans réintroduire indirectement le même blocage.

### 4.16 Cas X/Y/Z et autres chevauchements

**Statut : résolu pour le cas cité, tests à compléter.**

Votre réponse préserve X comme amendement indivisible et fait concourir séparément Y et Z contre X, chacun comme texte complet. Le scénario 19 actuel reprend exactement cette règle. C’est une réponse claire à l’ambiguïté signalée. ([Scénario 19 actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-19-voter-les-amendements-au-jugement-majoritaire.md))

Restent sans réponse les deux insertions au même emplacement et la suppression d’une section. Je recommande de généraliser le principe : tout candidat est un texte complet identifié par empreinte ; deux amendements qui se chevauchent ne sont jamais fusionnés automatiquement ; les cas limites sont des jeux d’essai. Le contrôle de recouvrement reste syntaxique et ne prétend pas comprendre toutes les intentions.

### 4.17 Amendements non concurrents mais sémantiquement incompatibles

**Statut : réponse partielle.**

Deux modifications peuvent porter sur des passages différents et produire ensemble un texte absurde, par exemple des montants ou des dates incompatibles. « S’il est incohérent, le groupe doit continuer » exprime une attitude prudente, mais « incohérent » n’est pas un contrôle formel général qu’une application peut appliquer dans tous les cas.

Le scénario 21 actuel fait déjà voter la publication sur une version désignée par empreinte, ce qui est une bonne base. Il faut y ajouter l’affichage du texte fusionné complet, de son diff et de son empreinte avant le vote de publication. Le groupe peut alors publier en connaissance de cause ou continuer. ([Scénario 21 actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-21-clore-l-it%C3%A9ration-publier-ou-continuer.md))

L’itération finale « à vide » est une **nouvelle proposition**, pas une règle existante. Elle peut servir de garde-fou social optionnel, mais elle ajoute un délai et ne garantit pas la cohérence sémantique. Je ne la rendrais pas obligatoire pour tous les groupes ; je rendrais en revanche obligatoire le vote sur le texte complet et son empreinte.

### 4.18 Durées, absence de voix et égalité parfaite

**Statut : partiel ; l’absence de voix n’est pas répondue.**

Le scénario 21 actuel prévoit la poursuite par défaut en cas d’égalité sur la publication et le mode avec amendements par défaut en cas d’égalité sur le mode. Il ne prévoit pas de défaut pour les couples de durées ni de règle pour une égalité parfaite entre deux couples. ([Scénario 21 actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-21-clore-l-it%C3%A9ration-publier-ou-continuer.md))

**Solution recommandée.** Pour ce scrutin peu risqué, préférer une règle conservatrice : en l’absence de vote ou en cas d’égalité parfaite, les durées courantes sont conservées. Si la charte préfère une autre issue, elle doit désigner explicitement l’option par défaut. Cela évite à la fois le hasard local et un blocage permanent.

## V5 · Charte, preuve et recours

### 4.19 Visibilité des jugements et des votes

**Statut : choix défendable, justification « aucun enjeu » excessive.**

Votre réponse confirme que les jugements destinés à départager les actions sont publics. Le scénario 30b actuel les rend consultables par tous les membres et le scénario 19 décrit des bulletins nominatifs sous pseudonyme. C’est donc un choix de transparence, pas seulement une correction rédactionnelle. ([Scénario 30b actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30b-porter-un-jugement-sur-une-proposition-d-action.md), [scénario 19 actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-19-voter-les-amendements-au-jugement-majoritaire.md))

Le Jugement Majoritaire supprime certains effets de seuil propres à un scrutin à deux tours, mais cela n’élimine pas la pression sociale, le conformisme, la crainte de déplaire à un groupe ou le vote stratégique. La vie privée sous pseudonyme peut également être affectée par l’historique public des opinions.

**Solution recommandée.** Écrire une matrice de visibilité par scénario : charte, amendements de groupe, publication, durées, jugements d’actions, jetons. Distinguer pour chacun les bulletins, les résultats et leur date de publication. Si les votes sont publics, assumer qu’ils peuvent influencer les votes suivants. Si cet effet est indésirable, utiliser engagement-révélation ou des bulletins scellés jusqu’à la clôture. Publier simultanément les résultats officiels ne suffit pas si les bulletins signés sont déjà lisibles. Le scellement temporaire jusqu’à la clôture ne doit pas non plus être confondu avec un secret durable après révélation, que le scénario 05 laisse explicitement ouvert. ([Scénario 05 actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2005%20Modifier%20la%20charte%20par%20un%20scrutin%20scell%C3%A9.md))

### 4.20 Essai de charte : 20 engagements, 19 révélations valides, un bulletin nul

**Statut : non répondu, point prioritaire.**

**Explication du mécanisme en langage clair.** Un **engagement** est une empreinte signée déposée avant la clôture. Il prouve qu’un bulletin existait sans en révéler le contenu. La **révélation** publie ensuite le bulletin et l’aléa qui permet de vérifier qu’il correspond bien à l’empreinte. Un bulletin non révélé ou invalide ne peut pas être compté comme un vote valide. ([Scénario 05 actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2005%20Modifier%20la%20charte%20par%20un%20scrutin%20scell%C3%A9.md))

Dans l’exemple, le quorum est 20. Vingt engagements sont déposés, mais seulement 19 révélations sont valides et le vingtième bulletin est nul. En supposant les vingt engagements eux-mêmes valides, le résultat dépend d’une règle absente :

- si le quorum porte sur les **engagements valides**, la participation atteint 20, puis le dépouillement porte sur les 19 bulletins valides ;
- si le quorum porte sur les **révélations valides**, il n’est pas atteint et la modification échoue ;
- si le quorum porte sur les **membres éligibles** ou sur un nombre de voix favorables, le calcul est encore différent.

**Faiblesses actuelles du scénario 05.** Il fige la liste des membres et les engagements, prévoit qu’un bulletin non révélé est nul, mais ne fixe ni le dénominateur du quorum, ni le délai de révélation, ni la règle de victoire d’une modification seule, ni le traitement des bulletins tardifs ou nuls dans les dénominateurs. Son étape 6 conserve en outre une co-signature. ([Scénario 05 actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2005%20Modifier%20la%20charte%20par%20un%20scrutin%20scell%C3%A9.md))

**Avis sur les solutions.** Il n’y a pas de réponse unique techniquement obligatoire ; c’est un arbitrage démocratique :

| Choix | Avantage | Inconvénient |
|---|---|---|
| Quorum de participation sur les engagements valides | Un membre qui refuse ensuite de révéler ne peut pas à lui seul faire échouer le quorum | Un engagement suivi d’un bulletin nul compte dans la participation |
| Quorum sur les révélations valides | Seuls des votes effectivement vérifiables comptent | La non-révélation peut servir à bloquer la décision |
| Majorité calculée sur les révélations valides | Les bulletins nuls ne faussent ni approbation ni rejet | Il faut décider séparément si une abstention ou un nul compte dans le dénominateur |

Une option cohérente est de séparer **quorum de participation sur engagements valides** et **majorité sur révélations valides**, avec les nuls exclus des voix exprimées. Une autre est d’exiger aussi un minimum de révélations. Les deux sont défendables si elles sont écrites avant le vote.

**Rédaction minimale recommandée.** Pour chaque scrutin de charte, figer : corps électoral et son empreinte, version de la charte et de la modification, dates limites d’engagement et de révélation, définition d’un engagement valide, d’une révélation valide et d’un bulletin nul, formule entière du quorum, règle de majorité, traitement des modifications concurrentes, date d’effet et interdiction de modifier pendant le scrutin les règles qui définissent ce scrutin. Le scénario 03b actuel indique déjà qu’un passage du mode léger au mode robuste ne se fait pas par une simple modification sur place, mais par la recréation d’une communauté ; le scénario 05 devrait renvoyer explicitement à cette limite. Le passage inverse, du mode robuste au mode léger, et les autres paramètres de sécurité restent à traiter. ([Scénario 03b actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md))

### 4.21 Recours et bulletin omis

**Statut : non résolu ; l’argument « sans horloge centrale » ne répond pas à l’observation.**

**Explication en langage clair.** Le Vérificateur peut prouver que tous les bulletins présents dans la liste sont valides et que le calcul est exact. Cela ne prouve pas que la liste est **complète** : un bulletin valide peut avoir été reçu puis omis. Pour détecter ce cas, il faut une preuve côté votant, par exemple un reçu signé identifiant le scrutin, l’acte reçu et sa révision.

L’absence d’horloge centrale n’empêche pas ce mécanisme. Un recours peut être ordonné par des événements signés et des empreintes : dépôt du bulletin, reçu, clôture, réclamation, correction. Les délais peuvent aussi être exprimés par rapport à ces événements si l’horloge pose problème. Supprimer un jury d’annulation est un choix possible, mais cela ne supprime pas le besoin de corriger une omission démontrable.

La suppression de la contestation n’est de plus pas totalement propagée : le glossaire actuel définit encore les jurés comme des membres tirés au sort pour trancher un signalement **ou la contestation d’un scrutin**. ([Glossaire métier actuel](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md))

**Ma recommandation.** Ne pas réinstaurer automatiquement le jury proposé par l’audit. Prévoir d’abord :

1. un reçu signé pour chaque acte accepté, avec identifiants du scrutin, de l’acte et de sa révision ;
2. un journal en ajout seul et un recalcul déterministe accessible à tous ;
3. un contrôle par le Vérificateur de la correspondance entre reçus, journal et liste de clôture ;
4. une correction sous forme de **nouvel enregistrement qui supplée l’ancien**, sans effacer l’historique ;
5. des effets idempotents ou compensés, y compris pour les restitutions déjà faites.

Un jury ne serait utile que pour les litiges que les règles déterministes ne peuvent pas trancher. Les tests proposés par l’audit restent utiles : bulletin omis avec reçu, bulletin omis sans reçu, et correction après publication.

## 5. Points résolus qu’il est inutile de rouvrir sans nouvelle preuve

- La borne des 20 % est désormais inclusive dans le glossaire.
- Le cas X/Y/Z est explicitement tranché dans le scénario 19, avec des candidats complets.
- L’absence d’amendement conserve le texte original et permet le passage au scénario 21.
- Les cosignatures ont été supprimées des scénarios 20 et 31a, sous réserve d’aligner le scénario 05.
- La sélection et la restitution des jetons sont pensées par Problème, ce qui répond à une partie du cas P/Q.
- La règle R et le scénario 31a actuel permettent de calculer l’exemple A/B si le quorum porte sur les jugements réels, même si cette nouvelle règle et cette distinction méritent d’être explicitement justifiées et testées.

## 6. Sources

| Source | Crédibilité | Dernière mise à jour |
|---|---:|---|
| [Audit 01-decisions, observations et réponses](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/master/audits/2026-12-22/01-decisions.md) | 4/5 | Réponses jusqu’au 26 décembre 2026 |
| [Commit introduisant la règle R](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/commit/06810e480d78004ed3e76ed07d03a953a67827fd.patch) | 5/5 | 23 décembre 2026 |
| [Commit rendant la borne inclusive dans le glossaire](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/commit/1f286b6ea8bb6ca000941245416e322e47ea6c4d.patch) | 5/5 | 23 décembre 2026 |
| [Dernier commit de réponses analysé](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/commit/4335170dcd4baaa8d6d5d68f93b4034185f1c0f1.patch) | 5/5 | 26 décembre 2026 |
| [Scénario 31a, sélection d’une Proposition d’Action](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31a-s%C3%A9lectionner-une-proposition-d-action.md) | 5/5 | Branche master consultée le 29 décembre 2026 |
| [Scénario 31b, mise en œuvre](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31b-mettre-en-%C5%93uvre-une-proposition-d-action-s%C3%A9lectionn%C3%A9e.md) | 5/5 | Branche master consultée le 29 décembre 2026 |
| [Scénario 20, dépouillement et production de la version](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-20-d%C3%A9pouiller-le-scrutin-de-jugement-majoritaire-et-produire-la-nouvelle-version.md) | 5/5 | Branche master consultée le 29 décembre 2026 |
| [Scénario 21, clôture de l’itération](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-21-clore-l-it%C3%A9ration-publier-ou-continuer.md) | 5/5 | Branche master consultée le 29 décembre 2026 |
| [Scénario 19, vote des amendements](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-19-voter-les-amendements-au-jugement-majoritaire.md) | 5/5 | Branche master consultée le 29 décembre 2026 |
| [Scénario 30a, priorisation par jetons](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30a-prioriser-un-probl%C3%A8me.md) | 5/5 | Branche master consultée le 29 décembre 2026 |
| [Scénario 30b, jugement d’une Proposition d’Action](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30b-porter-un-jugement-sur-une-proposition-d-action.md) | 5/5 | Branche master consultée le 29 décembre 2026 |
| [Scénario 05, modification de la charte](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/KR%20Sc%C3%A9nario%2005%20Modifier%20la%20charte%20par%20un%20scrutin%20scell%C3%A9.md) | 5/5 | Branche master consultée le 29 décembre 2026 |
| [Glossaire métier](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md) | 5/5 | Branche master consultée le 29 décembre 2026 |
| [Scénario 40, suspension des droits](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-40-suspendre-et-r%C3%A9tablir-les-droits-d-un-membre.md) | 5/5 | Branche master consultée le 29 décembre 2026 |
| [Scénario 38a, départ de la communauté](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38a-quitter-la-communaut%C3%A9.md) | 5/5 | Branche master consultée le 29 décembre 2026 |
| [Scénario 03b, admission en mode robuste](https://raw.githubusercontent.com/SergioArbarviro/NotesPubliques-amendedSergio/master/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md) | 5/5 | Branche master consultée le 29 décembre 2026 |
| [Jugement majoritaire, explication de la médiane inférieure et du départage](https://fr.wikipedia.org/wiki/Jugement_majoritaire) | 3/5 | - |
| [Conflict-free replicated data type, convergence et limites](https://en.wikipedia.org/wiki/Conflict-free_replicated_data_type) | 3/5 | - |
| [Convergent Replicated Data Types, explication technique](https://simongui.github.io/distributed-systems/crdt.html) | 3/5 | - |

Les fiches de la branche `master` sont des documents vivants. La date de consultation est indiquée plutôt qu’une date de publication déduite de métadonnées qui ne sont pas toujours mises à jour. L’audit est une source primaire sur ce que son auteur a observé, mais chacune de ses observations reste à confronter à la spécification, ce qui a été fait pour les points principaux de ce rapport.

## 7. Questions ouvertes à arbitrer

1. Quelle population et quelle vue identifiée par empreinte définissent le dénominateur de chaque quorum ?
2. Le classement retient-il toutes les actions publiées, comme dans le 31a actuel, ou seulement celles qui atteignent d’abord le quorum ? Le quorum compte-t-il uniquement les jugements réels, et la règle R avec assimilation des abstentions à « À rejeter » est-elle bien voulue ?
3. Quelle règle conservatrice ou quel tirage vérifiable s’applique à une égalité parfaite, séparément pour une sélection d’action et pour des durées ?
4. Pendant une partition, une sélection locale est-elle seulement provisoire, et quels effets externes sont interdits avant stabilisation ?
5. Quelles séries signées font foi pour les jetons et les jugements, et quelle règle résout deux révisions concurrentes ?
6. Pour la charte, le quorum porte-t-il sur les engagements, les révélations ou les voix favorables, et quelle majorité fait gagner une modification seule ?
7. Quels bulletins sont publics, scellés ou simplement dont les résultats sont retardés, dans chaque scénario ?
8. Comment corriger un bulletin omis ou une sélection erronée sans effacer l’historique et sans répéter les effets déjà produits ?

## 8. Recommandations prioritaires

| Priorité | Décision à formaliser | Preuve ou test à exiger |
|---|---|---|
| Critique | Règle de sélection unique à terme, vue de référence, conflit et compensation des effets | Deux copies sélectionnent A et B, puis fusionnent ; une seule sélection courante reste et aucun jeton n’est restitué deux fois |
| Critique | Historique canonique et idempotence des jetons et jugements | Scénario `A`, restitution `R`, allocation `B`, rejeu de `R` ; deux remplacements concurrents d’un jugement |
| Critique | Procédure complète du scrutin de charte | Cas 20 engagements, 19 révélations valides, un nul ; non-révélation ; bulletin tardif ; modification seule |
| Haute | Référence précise du Jugement Majoritaire et de la règle R | Médiane paire, exemple A/B, action sans jugement, départage récursif et égalité parfaite |
| Haute | Matrice de visibilité et mécanisme de correction | Bulletin public avant clôture, bulletin omis avec reçu, correction après publication |
| Moyenne | Propagation des arbitrages déjà choisis | Absence résiduelle de cosignature et de jury de contestation lorsque leur suppression est voulue |

En l’état, je ne conseillerais pas de commencer par réécrire toute la séquence proposée par l’audit. Je commencerais par ces quelques règles et tests, car ils déterminent si deux applications conformes peuvent aboutir à des décisions différentes.