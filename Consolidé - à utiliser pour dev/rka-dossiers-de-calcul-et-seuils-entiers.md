---
statut: brouillon
para: projet
domaines:
- recherche
auteurs:
- Sergio Arbarviro
confidentialite: publique
publication:
- notes-publiques
rag: true
titre: 'rKA Dossiers de calcul et seuils entiers'
type: document
themes:
- genie-logiciel
- specification
- cryptographie
- democratie
- kuneagi
resume: 'Spécification commune des listes de calcul, des vues figées, des dossiers de décision, des seuils entiers, des registres de copies, attestations et certificats de quorum, avec comparaisons en nombres entiers, empreintes reproductibles, unicité des `membre_id` dans les registres v2, historiques canoniques de jetons, résolutions signées de leurs conflits, reçus signés, journaux en ajout seul, recours pour omission prouvée et corrections à effets idempotents ou compensés, ainsi que le maintien transitoire des allocations après réduction de charte.'
schema_version: 1
uid: 01MAZHHG00XTM2YK05SV1W95F6
date_creation: 2026-12-29
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Dossiers de calcul et seuils entiers**

## Objet

Ce document définit la forme commune des listes et des dossiers utilisés par les scénarios rKA pour calculer un quorum, une majorité, une activation ou un Jugement Majoritaire. Les scénarios fixent leur propre assiette et leurs propres règles démocratiques. Ils renvoient à ce document pour la sérialisation, les empreintes, les comparaisons entières, les profils adaptés par la règle R, le rejeu du calcul et la procédure commune de reçus signés, de journal, de recours et de correction d'une omission, sans les répéter.

Lorsque la coordination des copies est requise, les définitions, l’hypothèse de sécurité `3B < C`, le cycle de vie et la précédence sont définies dans [[rKA Coordination des vues et certificats de quorum]]. Le présent document se limite à leurs formats canoniques, à leurs empreintes et à leurs vérifications entières.

## 1. Populations et vues

Les notions suivantes sont distinctes :

- **Population des membres** : ensemble des personnes ayant un enregistrement de membre dans la communauté, quels que soient leurs droits du moment.
- **Membres susceptibles de voter** : membres dont l'enregistrement et les statuts portés par la vue leur donnent le droit de voter. Cette population exclut notamment les candidats, les démissionnaires et les membres suspendus. Un scénario qui utilise cette population le déclare explicitement.
- **Corps électoral** : liste des identifiants autorisés à participer à un scrutin ou à un calcul déterminé.
- **Liste des participants** : liste des membres inscrits dans un groupe de travail. Elle ne se confond pas avec la liste des membres de la communauté.
- **Assiette** : ensemble à partir duquel le dénominateur `M` est calculé. Selon le scénario, il peut s'agir des membres susceptibles de voter, des participants, des suffrages exprimés, des engagements valides ou des jugements réels.
- **Mesure `X`** : nombre d'éléments de la vue qui satisfont la condition comptée par le seuil. La mesure et l'assiette sont déclarées séparément.
- **Vue de calcul** : ensemble exact et immuable des entrées utilisées pour un calcul. Elle comprend la charte, les listes, les actes et, lorsqu'une règle en dépend, la référence temporelle lue.

Les notations sont propres à chaque calcul. `M` et `X` désignent une assiette et une mesure démocratiques dans les sections qui les définissent. Pour la coordination, `C` est le nombre de copies actives du registre source, `B` le nombre de copies byzantines dans l’hypothèse de sécurité et `X` le nombre d’attestations distinctes retenues pour le certificat. Ces assiettes ne sont jamais interchangeables.

Une liste de calcul ne contient que les champs nécessaires au calcul et à la vérification des droits. Elle ne copie ni données d'identité en clair, ni clés privées, ni messages privés.

## 2. Identifiants stables, actes courants et historiques de jetons

Chaque membre, participant, scrutin, action, jeton, bulletin, engagement, révélation et jugement possède un identifiant stable. Une liste canonique est triée par cet identifiant.

Une vue d'actes contient au plus un acte courant par couple `(membre, objet)`. Pour les jugements des scénarios 30b et 31a, l'objet est le couple `(Problème, Proposition d'Action)` : le triplet `(membre, Problème, Proposition d'Action)` identifie donc l'acte courant, et un jugement porté pour P n'alimente jamais le calcul pour Q. Un acte de remplacement porte l'identifiant de l'acte remplacé. Les actes concurrents incompatibles ne sont pas départagés par leur date locale, par leur ordre d'arrivée ou par un certificat de quorum : ils sont marqués **en conflit et indisponibles pour le comptage** tant qu'une résolution signée par le propriétaire, référencant les actes concurrents, n'a pas été incluse dans une nouvelle vue certifiée.

L'empreinte d'une vue d'actes est calculée sur la liste canonique des couples `(identifiant de l'acte, empreinte de l'acte)`, triée par identifiant. Elle ne dépend pas du commit Git, du miroir ou de l'ordre de synchronisation.

### 2.1 Format canonique de l'historique d'un jeton

Chaque jeton possède, dans chaque domaine, un historique à ajout seul identifié par le couple `(domaine_id, jeton_id)`. Les événements ne sont jamais réécrits ni supprimés. Un historique canonique `rKA-historique-jeton-v1` contient exactement les champs `format`, `domaine_id`, `jeton_id`, `evenements` et `empreinte_historique`.

La liste `evenements` contient les objets signés complets, triés par `evenement_id`. Cet ordre de sérialisation ne donne pas un ordre métier : les liens `empreinte_precedente` définissent le graphe de l'historique et permettent de détecter ses branches. L'`empreinte_historique` est le SHA-256 de l'objet canonique sans le champ `empreinte_historique`.

Chaque événement utilise le format `rKA-evenement-jeton-v1` et contient exactement les champs suivants :

- `format`, `domaine_id`, `jeton_id` et `evenement_id`, identifiant unique et durable de l'événement dans cet historique ;
- `type`, qui vaut `initialisation`, `allocation`, `retrait`, `restitution` ou `resolution_conflit` ;
- `numero`, entier strictement positif, et `empreinte_precedente`, qui référence l'événement parent complet ;
- `auteur_id` et `signature`, la signature portant sur l'objet canonique sans le champ `signature` ;
- `etat_nouveau`, objet contenant exactement `statut`, `probleme_id` et `proprietaire_id` ;
- `actes_remplaces`, liste des références `(evenement_id, empreinte_evenement)` des actes que cette transition termine, triée par `evenement_id` ;
- `resolution`, nul hors du type `resolution_conflit`, et contenant sinon l'objet défini au §2.3.

L'événement initial porte `empreinte_precedente: null` et `numero: 1`. Un historique valide contient exactement un événement initial. Tout autre événement référence un parent présent dans le même historique et porte `numero: numero_parent + 1`. Une référence absente laisse l'événement en attente provisoire. Le statut vaut `disponible` ou `alloue` : `probleme_id` est nul si et seulement si le statut est `disponible`. Le conflit est un état dérivé par le Vérificateur, pas un statut déclaré par le propriétaire.

L'`empreinte_evenement` est le SHA-256 de l'événement canonique complet, signature incluse. L'`empreinte_precedente` référence cette empreinte complète, afin que toute modification de l'événement parent, de sa signature ou de son état soit détectée. Une allocation référence ainsi l'état exact qu'elle prétend faire évoluer. Les références de certificat et les effets de restitution sont portés par le dossier ou la vue qui les contient, pas par un champ de l'événement certifié, afin d'éviter une référence circulaire.

Les identifiants, empreintes et signatures des deux exemples sont fictifs et illustrent uniquement leur structure. Les exemples sont indentés pour lisibilité. Les octets signés et hachés en production sont ceux de la sérialisation canonique définie au §3.

Exemple d'événement d'allocation :

```json
{
  "actes_remplaces": [],
  "auteur_id": "membre-a",
  "domaine_id": "communaute:exemple",
  "empreinte_precedente": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "etat_nouveau": {
    "probleme_id": "probleme:velos",
    "proprietaire_id": "membre-a",
    "statut": "alloue"
  },
  "evenement_id": "evt:allocation-a",
  "format": "rKA-evenement-jeton-v1",
  "jeton_id": "jeton:membre-a:1",
  "numero": 2,
  "resolution": null,
  "signature": "signature de membre-a",
  "type": "allocation"
}
```

### 2.2 Branches, dépendances et rejeu

Deux événements distincts ayant le même `jeton_id` et la même `empreinte_precedente` sont des enfants concurrents de ce parent. S'ils ne peuvent pas être appliqués tous les deux sans violer les invariants du jeton, ils sont **en conflit et indisponibles pour le comptage**. Ni leur date locale, ni leur ordre d'arrivée, ni un certificat ne désignent un gagnant. Un événement `resolution_conflit` n'est pas compté comme une allocation concurrente supplémentaire : il est examiné selon les §2.3 et §2.4 par référence à l'ensemble des actes qu'il prétend résoudre.

Le rejeu exact d'un événement, avec le même `evenement_id` et la même `empreinte_evenement`, est dédupliqué et sans effet. Le même `evenement_id` porté par deux empreintes différentes est refusé et signalé. Tant qu'une branche concurrente n'a pas été résolue selon les règles ci-dessous, aucun état courant effectif n'est dérivé de ces branches.

### 2.3 Format et sémantique de la résolution signée

Une résolution est un événement `rKA-evenement-jeton-v1` de type `resolution_conflit`. Son `empreinte_precedente` est celle du parent commun des actes concurrents et son `numero` suit immédiatement celui de ce parent. Sa liste `actes_remplaces` est vide : les actes résolus sont référencés dans l'objet `resolution`, qui contient exactement :

- `format`, valant `rKA-resolution-conflit-jeton-v1` ;
- `resolution_id`, identifiant stable de la résolution ;
- `actes_concurrents`, liste d'au moins deux références complètes `(evenement_id, empreinte_evenement)`, triée par `evenement_id` ;
- `empreinte_conflit`, calculée sur l'objet canonique `rKA-conflit-jeton-v1` contenant `domaine_id`, `jeton_id`, `empreinte_parent` et cette liste `actes_concurrents`.

Les clés de l'objet de conflit sont `actes_concurrents`, `domaine_id`, `empreinte_parent`, `format` et `jeton_id`. Toutes les références doivent être présentes dans la vue candidate et correspondre exactement aux actes incompatibles que la résolution prétend régler.

Exemple de résolution qui remet le jeton disponible :

```json
{
  "actes_remplaces": [],
  "auteur_id": "membre-a",
  "domaine_id": "communaute:exemple",
  "empreinte_precedente": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "etat_nouveau": {
    "probleme_id": null,
    "proprietaire_id": "membre-a",
    "statut": "disponible"
  },
  "evenement_id": "evt:resolution-r",
  "format": "rKA-evenement-jeton-v1",
  "jeton_id": "jeton:membre-a:1",
  "numero": 2,
  "resolution": {
    "actes_concurrents": [
      {
        "empreinte_evenement": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb",
        "evenement_id": "evt:allocation-b"
      },
      {
        "empreinte_evenement": "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc",
        "evenement_id": "evt:allocation-c"
      }
    ],
    "empreinte_conflit": "dddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd",
    "format": "rKA-resolution-conflit-jeton-v1",
    "resolution_id": "resolution:r"
  },
  "signature": "signature de membre-a",
  "type": "resolution_conflit"
}
```

Le signataire doit être le propriétaire courant du jeton, avec `auteur_id` égal à `etat_nouveau.proprietaire_id`, et la signature doit être valide pour la clef de ce membre dans la vue examinée. L'`etat_nouveau` peut seulement reprendre l'état de l'un des actes référencés ou remettre le jeton `disponible`. La résolution ne peut pas introduire une allocation vers un autre Problème ou changer de propriétaire. Reprendre l'état de l'un des actes référencés ne constitue pas une nouvelle allocation et n'applique pas rétroactivement le plafond courant selon le §2.5. Une allocation nouvelle devra former un événement ultérieur, contrôlé avec le plafond de sa propre vue certifiée.

La résolution reste provisoire jusqu'à son inclusion, avec l'historique et le résultat recalculé, dans une vue certifiée selon `3X > 2C`. Le certificat atteste cette résolution et sa vue ; il ne choisit pas lui-même un gagnant.

### 2.4 Résolutions concurrentes et résolution certifiée

Deux résolutions sont distinctes si leur `evenement_id` ou leur `empreinte_evenement` diffère. Le rejeu exact de la même résolution n'est pas une résolution concurrente.

Tant qu'aucune résolution n'a été certifiée pour un même `empreinte_conflit`, deux résolutions distinctes signées par le même `proprietaire_id` pour ce conflit sont **concurrentes et toutes invalides**. Aucune date, aucun ordre d'arrivée et aucune époque ne permettent de déterminer laquelle exprimait l'intention du propriétaire. Une copie qui connaît plusieurs telles résolutions refuse de les attester comme valides et le jeton demeure en conflit et indisponible pour le comptage.

Une résolution certifiée clôt en revanche la transition à partir de son `empreinte_precedente` pour ce jeton. Une copie, un acte, une attestation ou une résolution reçue ensuite ne modifie ni la vue certifiée, ni le certificat, ni l'état retenu : le conflit n'est pas rouvert et la résolution certifiée demeure. Tout autre enfant tardif de ce parent est conservé pour audit mais reste sans effet. Les opérations ultérieures doivent descendre de l'événement de résolution certifié et utiliser une nouvelle vue et une époque supérieure lorsqu'une certification est requise.

Cette finalité est propre au conflit résolu et déroge à la précédence générale par époque pour ce même parent. Si deux certificats concurrents sont néanmoins présentés, les applications appliquent la règle d'alerte de [[rKA Coordination des vues et certificats de quorum]] sans choisir arbitrairement l'un des deux.

### 2.5 Réduction du nombre de jetons par une nouvelle charte

La vue certifiée qui rend une nouvelle allocation effective référence par `empreinte_charte` la version dont le plafond s'applique à cette allocation. Après une réduction de ce plafond, les allocations antérieures restent valides et visibles dans les vues, et conservent leur poids dans les seuils selon la population figée du calcul : aucun événement de retrait n'est créé automatiquement et aucun historique n'est réécrit. Elles le restent jusqu'à un `retrait` délibéré du titulaire selon le scénario 30a ou une `restitution` liée à une sélection certifiée selon le scénario 31a. Après l'un de ces événements, le jeton redevient disponible, mais toute nouvelle allocation est contrôlée avec le plafond de la charte référencée par sa propre vue certifiée : elle est refusée si le total résultant des allocations courantes effectives retenues dans cette vue dépasse ce plafond.

La résolution d'un conflit ne constitue pas une nouvelle allocation et n'applique pas rétroactivement le nouveau plafond. Un ancien dépouillement est rejoué avec l'`empreinte_charte` et le corps électoral ou la liste de membres figés dans son dossier, sans substitution par les versions courantes. Les vues et les certificats antérieurs sont conservés.

## 3. Sérialisation canonique et empreintes

Les règles suivantes s'appliquent à toutes les listes et à tous les dossiers de calcul :

1. Les fichiers texte sont encodés en UTF-8 avec des fins de ligne `LF` avant signature et calcul d'empreinte.
2. Les objets structurés sont sérialisés en JSON canonique selon RFC 8785. Les clés d'objet sont triées lexicographiquement. Les listes ensemblistes sont triées par identifiant stable, comme indiqué ci-dessus.
3. L'empreinte est le SHA-256 des octets canoniques, représenté par 64 caractères hexadécimaux minuscules.
4. L'empreinte d'une charte, d'un acte ou d'une liste porte sur sa sérialisation canonique. Pour un objet signé, le champ de signature est exclu de l'empreinte de contenu ; une empreinte de l'objet complet, signature incluse, porte alors un nom distinct.
5. Une application qui obtient un résultat différent refuse le dossier et signale la divergence. Elle ne corrige pas silencieusement une liste ou un résultat.
6. Pour une attestation de vue, la signature porte sur l’objet canonique sans le champ `signature`. L’`empreinte_attestation` référencée par un certificat est calculée sur l’objet complet, signature incluse. Ces deux empreintes sont distinctes et nommées explicitement.

## 4. Fractions entières et seuils absolus

Un seuil proportionnel est écrit sous la forme :

```json
{
  "numerateur": 1,
  "denominateur": 5,
  "comparaison": ">="
}
```

Le numérateur est un entier positif ou nul, le dénominateur un entier strictement positif. La fraction est réduite, sans diviseur commun autre que 1. La comparaison vaut `>=` pour un seuil inclusif ou `>` pour un seuil strict. Aucun pourcentage, nombre décimal ou arrondi n'intervient dans le calcul.

Pour une mesure entière `X` et une assiette entière `M` :

- seuil inclusif `n/d` : `d × X >= n × M` ;
- seuil strict `n/d` : `d × X > n × M`.

Ainsi, `1/5` inclusif donne `5 × X >= M`, `1/2` strict donne `2 × X > M` et `2/3` inclusif donne `3 × X >= 2 × M`.

Pour un seuil proportionnel, `M` et `X` sont recalculés depuis la vue. Ils sont inscrits dans le résultat pour lisibilité, mais ne sont pas des entrées déclaratives que le vérificateur pourrait accepter sans recalcul.

Un quorum d'activation exprimé comme un nombre minimal absolu de participants, comme celui du scénario 14b, reste un entier strictement positif `minimum_absolu`. Il n'est pas converti en fraction. Sa comparaison est `X >= minimum_absolu`, sans dénominateur `M`.

### Quorum technique des copies

Pour un certificat de coordination, `C` est recalculé depuis les copies actives du registre source et `X` est le nombre d’attestations valides de copies distinctes pour le même domaine, la même époque, la même version et le même registre source, ainsi que pour la même `empreinte_vue`.

Le vérificateur applique directement la comparaison entière stricte :

```text
3 × X > 2 × C
```

Le quorum minimal utilisé pour les tests est `Q = plancher(2C/3) + 1`. Aucun nombre décimal ni arrondi n’intervient dans la décision. La comparaison inclusive `3 × X >= 2 × C` est refusée pour ce quorum technique.

Pour un registre non vide (`C ≥ 1`), l’hypothèse de sécurité est également entière : `3 × B < C`. Le maximum toléré pour les vecteurs de test est `B_max = plancher((C - 1) / 3)`. `B` n’est pas une entrée déclarative du certificat et sa valeur réelle ne peut pas être déduite des signatures. L’acceptation technique du certificat repose sur `3X > 2C` ; la garantie byzantine est conditionnée par l’hypothèse `3B < C` et par les règles de non-équivocation définies dans [[rKA Coordination des vues et certificats de quorum]].

## 5. Contenu minimal d'une vue et d'un dossier

Une vue de calcul contient au minimum la charte, le corps électoral, la référence temporelle éventuelle et une liste `calculs`. Chaque élément de `calculs` déclare sa population, sa mesure et son seuil :

```json
{
  "format": "rKA-calcul-v1",
  "empreinte_charte": "empreinte de la charte applicable",
  "corps_electoral": {
    "type": "type de liste",
    "empreinte": "empreinte de la liste"
  },
  "reference": null,
  "calculs": [
    {
      "type_calcul": "identifiant du calcul",
      "population": {
        "type": "assiette du dénominateur M",
        "empreinte": "empreinte de la vue qui la définit"
      },
      "mesure": {
        "type": "éléments comptés dans X",
        "empreinte": "empreinte de la vue des actes"
      },
      "seuil": {
        "numerateur": 1,
        "denominateur": 2,
        "comparaison": ">="
      }
    }
  ]
}
```

Pour un seuil absolu, l'objet de calcul remplace `seuil` par `"minimum_absolu": 3` et ne déclare pas de population `M`. Sa mesure `X` reste déclarée. Un scrutin peut avoir plusieurs seuils : chaque élément de `calculs` possède alors son propre couple `population` et `mesure`, sans modifier la charte ou le corps électoral communs.

Le champ `reference` est nul lorsqu'il n'est pas nécessaire. Lorsqu'un calcul dépend d'une date ou d'un événement, il contient la valeur exacte lue et sa source signée. Cette règle permet notamment de dériver et de hacher le corps électoral lorsque la suspension résulte automatiquement d'une date, sans ajouter une écriture rétroactive.

Le dossier de calcul reprend toute la vue, puis ajoute :

- `empreinte_vue`, calculée sur la vue canonique ;
- pour chaque élément de `calculs`, `M` lorsqu'il est défini, `X` et le résultat du seuil ;
- le résultat global et les identifiants des effets à produire ;
- `empreinte_dossier`, calculée sur la sérialisation JSON canonique du dossier après ajout de ces résultats, sans le champ `empreinte_dossier` lui-même.

Pour un Jugement Majoritaire, le dossier référence par UID et par empreinte la version de [[rKA Jugement majoritaire : algorithme et vecteurs de test]] utilisée, ainsi que les vecteurs de test applicables. Il contient les profils réels et adaptés, les mentions majoritaires, les valeurs majoritaires, le classement et, lorsqu'un tirage départage une égalité, la graine, son périmètre, sa source et les empreintes du tirage. Pour le scénario 31a, il référence aussi l'identifiant du Problème et celui du couple `(Problème, Proposition d'Action)` examiné, afin qu'aucun profil ni résultat ne soit réutilisé pour un autre Problème.

### Formats des objets de coordination

Les exemples ci-dessous illustrent les champs. Les valeurs descriptives sont remplacées en production par les identifiants, clefs et empreintes canoniques. Toute empreinte SHA-256 est validée comme une chaîne de 64 caractères hexadécimaux minuscules.

Une vue soumise à coordination encapsule la vue de calcul existante :

```json
{
  "format": "rKA-vue-coordination-v1",
  "domaine_id": "communaute:exemple",
  "epoque": 12,
  "version_registre_source": 3,
  "empreinte_registre_source": "empreinte du registre source",
  "registre_cible": null,
  "vue_calcul": {
    "format": "rKA-calcul-v1",
    "empreinte_charte": "empreinte de la charte applicable",
    "corps_electoral": {
      "type": "membres susceptibles de voter",
      "empreinte": "empreinte de la liste"
    },
    "reference": null,
    "calculs": []
  }
}
```

Pour une décision ordinaire, `registre_cible` est nul et les registres source et cible du certificat sont identiques. Pour une modification de registre, `registre_cible` contient l’objet canonique complet du registre candidat. L’`empreinte_vue` est calculée sur cet objet encapsulant, pas seulement sur `vue_calcul`.

Le registre source est exporté avec la vue. Sa forme canonique est :

```json
{
  "format": "rKA-registre-copies-v2",
  "domaine_id": "communaute:exemple",
  "version_registre": 3,
  "C": 4,
  "copies": [
    {
      "copie_id": "copie-a",
      "membre_id": "membre-a",
      "cle_publique": "clef publique canonique A",
      "statut": "active"
    },
    {
      "copie_id": "copie-b",
      "membre_id": "membre-b",
      "cle_publique": "clef publique canonique B",
      "statut": "active"
    },
    {
      "copie_id": "copie-c",
      "membre_id": "membre-c",
      "cle_publique": "clef publique canonique C",
      "statut": "active"
    },
    {
      "copie_id": "copie-d",
      "membre_id": "membre-d",
      "cle_publique": "clef publique canonique D",
      "statut": "active"
    }
  ],
  "transition": {
    "type": "ajout",
    "empreinte_registre_source": "empreinte de la version 2"
  }
}
```

La liste `copies` est triée par `copie_id`. Les `copie_id`, les `membre_id` et les clefs publiques y sont uniques parmi toutes les copies inscrites, actives ou techniquement suspendues : un membre ne peut disposer que d’une seule copie inscrite dans ce domaine. `C` est recalculé comme le nombre de copies au statut `active` ; toute valeur divergente ou tout doublon fait refuser le registre. Pour le registre initial, `version_registre` vaut zéro et `transition` est nul. Pour toute autre version, `transition` référence le registre source sans contenir l’empreinte du certificat, afin d’éviter une référence circulaire.

L’admission validée d’un nouveau membre déclenche automatiquement une transition de type `ajout` pour son unique copie ; après certification, `C` augmente de un. Le départ validé déclenche automatiquement une transition de type `retrait` ; après certification, `C` diminue de un. La suspension des droits du membre ne produit aucune transition de registre : sa copie reste active et `C` est inchangé. Une réadmission sur le même compte ne crée pas de seconde copie. En mode léger, des comptes distincts portent des `membre_id` distincts, même s’ils appartiennent à la même personne physique ; la vulnérabilité Sybil correspondante est acceptée et l’hypothèse `3B < C` n’est pas garantie.

Une attestation a la forme suivante :

```json
{
  "format": "rKA-attestation-vue-v1",
  "domaine_id": "communaute:exemple",
  "epoque": 12,
  "version_registre_source": 3,
  "empreinte_registre_source": "empreinte du registre source",
  "empreinte_vue": "empreinte de la vue de coordination",
  "copie_id": "copie-a",
  "signature": "signature de la copie A"
}
```

La clef publique utilisée pour vérifier `signature` est lue dans le registre source, pas acceptée depuis l’attestation. La signature porte sur l’objet canonique sans le champ `signature`.

Le certificat référence les attestations complètes par leur empreinte signature incluse. Les attestations elles-mêmes sont exportées avec le certificat :

```json
{
  "format": "rKA-certificat-quorum-v1",
  "domaine_id": "communaute:exemple",
  "epoque": 12,
  "decision": {
    "type": "selection-action",
    "id": "decision:exemple"
  },
  "version_registre_source": 3,
  "empreinte_registre_source": "empreinte du registre source",
  "version_registre_cible": 3,
  "empreinte_registre_cible": "empreinte du registre source",
  "empreinte_vue": "empreinte de la vue de coordination",
  "empreinte_dossier": "empreinte du dossier candidat",
  "empreinte_resultat": "empreinte du résultat canonique",
  "C": 4,
  "X": 3,
  "seuil": {
    "numerateur": 2,
    "denominateur": 3,
    "comparaison": ">"
  },
  "attestations": [
    "empreinte de l'attestation de la copie A",
    "empreinte de l'attestation de la copie B",
    "empreinte de l'attestation de la copie C"
  ],
  "empreinte_certificat": "empreinte du certificat sans ce champ"
}
```

Le tableau `attestations` est trié par le `copie_id` de l’attestation référencée. `C` et `X` sont recalculés et toute divergence est refusée. `X` est le nombre d’attestations valides distinctes après exclusion des doublons et des signataires non éligibles, et non la seule longueur du tableau. L’`empreinte_certificat` est calculée sur le JSON canonique sans le champ `empreinte_certificat`.

Pour une décision ordinaire, les versions et empreintes des registres source et cible sont identiques. Pour une modification de registre, la version cible est égale à `version_registre_source + 1`, le registre cible correspond exactement à celui encapsulé dans la vue et le certificat est vérifié avec les copies du registre source.

### Profils réels et profils adaptés par la règle R

Lorsqu'un scénario déclare appliquer la règle R, le dossier contient pour chaque candidat son profil réel, son nombre de jugements réels, son profil adapté et son nombre de mentions synthétiques ajoutées. La référence `N` est le plus grand nombre de jugements réels reçus par un candidat en concurrence dans la même vue. Dans le scénario 31a, les candidats en concurrence sont les Propositions d'Action répondant au même Problème : les jugements réels, `j` et `N` sont calculés uniquement pour ce Problème et chaque couple `(membre, Problème, Proposition d'Action)`. Un jugement recueilli pour P est exclu du calcul pour Q, même lorsqu'il porte sur la même Proposition et le même membre. Pour un candidat ayant reçu `j` jugements réels pour le Problème examiné, R ajoute `N - j` mentions synthétiques « À rejeter ». Son profil adapté contient ainsi `N` mentions.

Ces ajouts servent au classement majoritaire et, lorsque le scénario le déclare, au calcul de la mention majoritaire utilisée pour un seuil. Ils ne deviennent jamais des jugements réels et ne comptent pas dans un quorum de jugements réels. Le dossier distingue les mentions réelles des mentions synthétiques et déclare si un seuil de mention porte sur le profil réel ou sur le profil adapté. Si `N` vaut zéro, tous les profils sont vides et aucun classement ne peut désigner un gagnant ; le scénario applicable définit l'issue de ce cas.

## 6. Actes tardifs et nouvelles vues

Une vue et son dossier sont immuables. Un acte reçu après la constitution de la vue ne modifie ni `M`, ni `X`, ni le résultat. Il reste en attente pour une vue ultérieure.

La correction d'une omission selon le §9 ne constitue pas un acte tardif : elle concerne uniquement un acte valide dont la réception dans les temps est prouvée et qui a été omis à tort de la vue ou de la liste de clôture. Elle produit un nouvel enregistrement de correction qui supplée le dossier et, lorsque le scénario l'exige, une nouvelle vue et un nouveau certificat. Un acte réellement tardif ne peut pas utiliser cette procédure pour modifier le résultat clos.

Pour une vue de coordination, un acte tardif ou une nouvelle tentative impose une `epoque` supérieure. Cette nouvelle époque ne change pas `version_registre` si les copies, leurs associations à un membre, leurs clefs et leurs statuts sont inchangés. Une modification du registre suit au contraire une transition certifiée et incrémente `version_registre`. Les attestations et certificats antérieurs conservent les deux identifiants qu’ils référencent.

Pour un historique de jeton, le §2.4 fait exception à ces règles générales : un acte concurrent tardif du parent déjà résolu par une résolution certifiée est conservé pour audit mais reste sans effet. Il ne peut pas être intégré à une vue ultérieure pour rouvrir ce conflit. Les opérations ultérieures descendent de la résolution certifiée.

Une admission ou une démission produit une nouvelle version canonique de la liste des membres et déclenche automatiquement la transition d’ajout ou de retrait de l’unique copie du membre. Une suspension ou un rétablissement des droits produit une nouvelle liste électorale dérivée, mais ne modifie pas le registre des copies. Une entrée ou une sortie de groupe produit une nouvelle version de la liste concernée, sans créer de registre de groupe implicite. Les nouveaux scrutins et les calculs qui reconstruisent leur vue à chaque évaluation utilisent ces versions. Les dossiers antérieurs conservent les empreintes des versions qu'ils ont effectivement utilisées. Un scrutin qui fige son corps électoral à l'ouverture conserve en revanche son dénominateur `M`.

Lorsqu'un scénario écarte les bulletins d'un scrutin encore ouvert à la suite d'une démission ou d'une suspension, cette exclusion est appliquée avant de figer la vue des actes de ce scrutin. Elle modifie la mesure `X`, sans changer le dénominateur `M` figé à l'ouverture ni les dossiers déjà clos.

## 7. Vérification

Le Vérificateur et tout tiers qui rejoue un calcul doivent :

1. recalculer les empreintes de la charte, des listes et des actes ;
2. vérifier que chaque votant ou auteur d'acte appartient au corps électoral requis par le scénario ;
3. recalculer la population `M` lorsqu'elle est déclarée et la mesure `X` depuis la vue ;
4. pour un seuil proportionnel, vérifier que la fraction est réduite et que le dénominateur est strictement positif ; pour un seuil absolu, vérifier que `minimum_absolu` est un entier strictement positif ;
5. rejouer la comparaison en nombres entiers ;
6. pour un Jugement Majoritaire, vérifier que chaque jugement appartient au Problème et au couple examinés, puis recalculer les profils réels et adaptés par R, les mentions majoritaires, les valeurs et le classement majoritaires, les seuils de mention sur le profil réel ou adapté déclaré ainsi que l'issue de l'égalité ou du tirage selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et le scénario applicable ;
7. contrôler la complétude selon le §9 : vérifier les reçus et leurs signatures, rapprocher les actes acceptés du journal et de la liste de clôture, recalculer le résultat sur cette base, distinguer une omission prouvée d'un acte réellement tardif et refuser tout acte absent de la vue sans correction prouvée, toute référence inconnue, tout doublon courant et tout résultat divergent.

Lorsque le scénario exige un certificat de coordination, le vérificateur ajoute les contrôles suivants :

8. obtenir la vue de coordination, les registres source et cible, le dossier, les attestations complètes et le certificat, puis recalculer toutes leurs empreintes ;
9. vérifier l’égalité du domaine, de l’époque, de la décision, des versions de registre et des empreintes entre la vue, les attestations, le dossier et le certificat ;
10. recalculer `C` depuis le registre source, refuser tout doublon de `copie_id`, de `membre_id` ou de clef publique parmi les copies inscrites, puis vérifier que chaque signataire y est actif, que sa clef est celle du registre et que sa signature est valide ;
11. refuser les attestations dupliquées, les signataires non éligibles, les références à une autre vue et les preuves d’équivocation non traitées selon [[rKA Coordination des vues et certificats de quorum]] ;
12. compter `X` copies distinctes et rejouer `3 × X > 2 × C`, sans utiliser la comparaison inclusive ;
13. recalculer le résultat depuis la vue et vérifier `empreinte_dossier` et `empreinte_resultat` ;
14. pour une modification de registre, vérifier la version cible et le lien source-cible ; pour une décision ordinaire, vérifier l’identité des registres source et cible ;
15. vérifier la précédence de l’époque avant de retenir l’état courant et appliquer les effets une seule fois en cas de rejeu.

Pour un historique de jeton, le vérificateur recalcule aussi chaque `empreinte_evenement`, chaque lien parent, les numéros, l'`empreinte_historique` et l'`empreinte_conflit`. Il contrôle les références exactes, la signature du propriétaire, l'état nouveau autorisé, la déduplication des rejeux, la détection des branches et l'invalidation des résolutions concurrentes avant certification. Pour chaque nouvelle allocation, il applique le plafond de la charte référencée par sa vue certifiée, sans soumettre les allocations antérieures à un plafond postérieur selon le §2.5. Il vérifie enfin qu'une résolution certifiée demeure face aux actes tardifs et que toute opération ultérieure descend de cette résolution.

Le dossier, les vues qu'il référence et, lorsqu’il existe, l’ensemble des objets de coordination sont exportés avec le résultat pour permettre cette vérification hors ligne.

## 8. Vecteurs entiers de coordination

Les vecteurs suivants contrôlent à la fois l’hypothèse de sécurité et le quorum strict. `B_max` est calculé par `plancher((C - 1) / 3)` et `Q` par `plancher(2C/3) + 1`.

| `C` | `B_max` | `Q` | Valeur refusée pour `X` | Partition sans certificat |
|---:|---:|---:|---:|---|
| 1 | 0 | 1 | 0 | copie unique hors ligne |
| 2 | 0 | 2 | 1 | `1 + 1` |
| 3 | 0 | 3 | 2 | `2 + 1` |
| 4 | 1 | 3 | 2 | `2 + 2` |
| 5 | 1 | 4 | 3 | `3 + 2` |
| 6 | 1 | 5 | 4 | `3 + 3` |
| 7 | 2 | 5 | 4 | `4 + 3` |
| 10 | 3 | 7 | 6 | `5 + 5` |

Les tests fonctionnels complémentaires portent sur les clefs, copies ou membres dupliqués, les signataires hors registre, les attestations pour une autre époque ou une autre vue, les deux signatures d’une même copie, le changement de registre pendant une décision, le certificat périmé, l’acte tardif et le rejeu sans double effet. Ils couvrent aussi le cycle `C → C + 1` après admission certifiée, `C + 1 → C` après départ certifié, le refus d’une seconde copie pour le même `membre_id`, la conservation de la copie et de `C` pendant une suspension des droits, ainsi que deux comptes légers d’une même personne avec recalcul de `C` et de `B`. Leur issue normative est définie dans [[rKA Coordination des vues et certificats de quorum]].

Les vecteurs minimaux des historiques de jetons couvrent : un parent absent laissé en attente ; deux allocations issues du même parent marquées en conflit ; un rejeu exact dédupliqué ; un même identifiant avec deux empreintes refusé ; deux résolutions distinctes du même propriétaire pour un même conflit invalidées avant certification ; une résolution certifiée maintenue face à une copie, un acte ou une résolution tardive ; une opération ultérieure descendant de la résolution certifiée ; et deux certificats concurrents signalés sans gagnant arbitraire.

## 9. Reçus signés, journal et correction d'une omission

Cette procédure commune s'applique à tout scrutin ou calcul alimenté par des actes acceptés, y compris les avis, jugements, appréciations et acceptations de mise en œuvre. Le scénario concerné déclare son identifiant de calcul, ses règles de validité, sa visibilité et les effets à compenser. Elle ne rouvre pas un délai clos et ne transforme pas un acte réellement tardif en acte reçu dans les temps.

### Formats communs

- **`rKA-recu-acte-v1`** : reçu délivré après acceptation d'un acte. Il contient au minimum `format`, `scrutin_id` ou `calcul_id`, `acte_id`, `revision_acte`, `empreinte_acte`, `acceptation_id`, `evenement_id`, `empreinte_evenement_journal`, `reference_acceptation`, `signataire_recu` et `signature_recu`, ainsi que `position_journal` lorsque le journal est ordonné. La signature couvre la sérialisation canonique de tous ces champs. Le signataire est l'autorité du dépôt ou une copie réceptrice identifiée par une clef inscrite dans la chaîne de confiance, distincte de la seule application du votant. Le reçu prouve une acceptation locale datée ou ordonnée par la référence du scénario ; il ne prouve pas, à lui seul, l'inclusion globale dans le résultat.
- **`rKA-journal-scrutin-v1`** : journal signé, chaîné par empreintes et en ajout seul. Ses événements couvrent les dépôts et acceptations, reçus, remplacements, clôtures, réclamations, corrections et effets ou compensations. Chaque événement porte `evenement_id`, `calcul_id`, `position`, `empreinte_precedente`, `empreinte_evenement`, son auteur et sa signature. L'événement de clôture référence la tête du journal, la liste des actes courants retenus, le dossier et le résultat. Les actes et reçus sont publiés selon la visibilité du scénario ; pour le scrutin scellé du scénario 05, seuls les engagements sont visibles pendant leur collecte et les révélations suivent les règles de visibilité déjà fixées après la clôture des engagements.
- **`rKA-reclamation-omission-v1`** : réclamation signée contenant `reclamation_id`, `calcul_id`, `acte_id`, `revision_acte`, `empreinte_acte`, la référence et l'empreinte de la clôture contestée, le reçu ou une autre preuve signée de réception dans les temps, et la signature du réclamant.
- **`rKA-correction-scrutin-v1`** : correction contenant `correction_id`, `calcul_id`, les empreintes du dossier et du résultat antérieurs, les références des réclamations et preuves, l'acte omis et sa révision, les empreintes de la vue, du dossier et du résultat corrigés, ainsi que les références de la nouvelle époque et du certificat lorsque le scénario exige une coordination. Elle référence aussi les `effet_id` concernés et les compensations éventuelles.

Un remplacement d'acte conserve le même `acte_id`, incrémente `revision_acte` et reçoit son propre reçu et son propre événement de journal. Seule la révision courante et valide à la clôture entre dans le calcul, selon les règles figées du scénario.

Un historique canonique existant peut tenir lieu de ce journal lorsque le scénario le déclare, comme `rKA-historique-jeton-v1` au scénario 30a et `rKA-journal-effets-31b-v1` au scénario 31b. Il doit alors conserver des événements signés, chaînés et en ajout seul avec les mêmes identifiants et empreintes, sans créer de série concurrente.

### Acceptation, clôture et contrôle de complétude

1. L'autorité ou la copie réceptrice enregistre d'abord l'acceptation signée dans le journal, puis délivre au déposant un reçu qui référence cet événement. Le dépôt, le reçu et l'événement de journal portent les mêmes identifiants d'acte et de révision.
2. À la clôture, le dossier référence la tête du journal et la liste exacte des actes courants retenus. Le Vérificateur revalide les signatures, l'éligibilité, les délais, les références temporelles et les révisions, puis rapproche les actes acceptés, les reçus publiés ou présentés et la liste de clôture.
3. Tout tiers peut exporter le journal, les reçus ou leurs empreintes, la liste de clôture et le dossier, puis recalculer le résultat à l'identique. Ce contrôle porte sur la complétude des entrées autant que sur l'exactitude du calcul ; il respecte la visibilité et le scellement déclarés par le scénario.
4. Une divergence est journalisée comme réclamation. Elle ne modifie pas silencieusement la vue close ni son dossier immuable.

### Correction déterministe et recours

Une omission est **prouvée** lorsque le reçu valide ou un autre événement signé du journal établit que l'acte a été accepté dans les temps, que son auteur était éligible, que sa révision était courante et que l'acte satisfasse aux règles figées, mais qu'il a été omis de la liste de clôture ou du calcul. Dans ce cas, le Vérificateur reconstruit la vue corrigée et recalcule le résultat sans choix arbitraire.

La correction est publiée comme un **nouvel enregistrement qui supplée l'ancien**, avec de nouvelles empreintes de dossier et de résultat. L'ancien enregistrement, le journal et la réclamation restent conservés pour audit. Si le scénario exige une coordination, la correction utilise une vue nouvelle, une époque strictement supérieure et un nouveau certificat ; un ancien certificat ne peut pas être réutilisé.

Sans reçu ni autre preuve signée de réception dans les temps, une allégation seule est conservée dans le journal mais ne change pas automatiquement le résultat. Si le journal prouve lui-même l'acceptation dans les temps, l'omission reste corrigeable même si le déposant n'a pas conservé son reçu. Un jury n'intervient que si le scénario le prévoit pour un litige que les règles déterministes ne tranchent pas ; il n'est pas réinstauré automatiquement pour toute contestation.

Les actes dépendants sont réexaminés après correction. Si une entrée de leur propre calcul a changé, un nouveau vote ou une nouvelle certification est requis selon leur scénario. Les effets utilisent des `effet_id` stables : le rejeu d'une correction est idempotent et toute restitution, admission, exclusion, sélection, notification ou autre effet déjà produit est soit inchangé, soit compensé par un nouvel événement journalisé, sans double effet. Si un acte ultérieur concurrent empêche une compensation, le conflit est signalé et conservé sans réécriture silencieuse de l'historique.

### Tests minimaux

- **Bulletin omis avec reçu** : le reçu et l'acte sont valides, la réception est dans les temps ; le résultat corrigé inclut le bulletin et le rejeu ne produit aucun double effet.
- **Bulletin omis sans reçu** : sans autre preuve signée, la réclamation est conservée et le résultat n'est pas modifié automatiquement ; si le journal prouve l'acceptation, la correction est au contraire recalculée.
- **Correction après publication** : l'ancien résultat reste lisible, le nouveau supplée l'ancien avec une époque et un certificat supérieurs lorsque requis, et les restitutions ou autres effets sont idempotents ou compensés une seule fois.
- **Acte réellement tardif** : même accompagné d'un reçu, il alimente une vue ultérieure et ne corrige pas le résultat clos.
- **Dépendance après correction** : un acte dont l'entrée a changé est rejeté jusqu'à un nouveau vote ou une nouvelle certification ; un acte incompatible avec la compensation est signalé comme conflit.

Retour à l'analyse : [[rKA Analyse]].