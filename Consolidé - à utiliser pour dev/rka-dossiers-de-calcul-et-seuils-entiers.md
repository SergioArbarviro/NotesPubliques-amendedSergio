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
resume: 'Spécification commune des listes de calcul, des vues figées, des dossiers de décision, des seuils entiers, de la règle R et des profils réels ou adaptés pour le Jugement Majoritaire, avec comparaisons en nombres entiers et empreintes reproductibles.'
schema_version: 1
uid: 01MAZHHG00XTM2YK05SV1W95F6
date_creation: 2026-12-29
langue: fr
date_modification: 2026-12-30
metadata_verifiees: false
---

# **Dossiers de calcul et seuils entiers**

## Objet

Ce document définit la forme commune des listes et des dossiers utilisés par les scénarios rKA pour calculer un quorum, une majorité, une activation ou un Jugement Majoritaire. Les scénarios fixent leur propre assiette et leurs propres règles démocratiques. Ils renvoient à ce document pour la sérialisation, les empreintes, les comparaisons entières, les profils adaptés par la règle R et le rejeu du calcul, sans les répéter.

## 1. Populations et vues

Les notions suivantes sont distinctes :

- **Population des membres** : ensemble des personnes ayant un enregistrement de membre dans la communauté, quels que soient leurs droits du moment.
- **Membres susceptibles de voter** : membres dont l'enregistrement et les statuts portés par la vue leur donnent le droit de voter. Cette population exclut notamment les candidats, les démissionnaires et les membres suspendus. Un scénario qui utilise cette population le déclare explicitement.
- **Corps électoral** : liste des identifiants autorisés à participer à un scrutin ou à un calcul déterminé.
- **Liste des participants** : liste des membres inscrits dans un groupe de travail. Elle ne se confond pas avec la liste des membres de la communauté.
- **Assiette** : ensemble à partir duquel le dénominateur `M` est calculé. Selon le scénario, il peut s'agir des membres susceptibles de voter, des participants, des suffrages exprimés, des engagements valides ou des jugements réels.
- **Mesure `X`** : nombre d'éléments de la vue qui satisfont la condition comptée par le seuil. La mesure et l'assiette sont déclarées séparément.
- **Vue de calcul** : ensemble exact et immuable des entrées utilisées pour un calcul. Elle comprend la charte, les listes, les actes et, lorsqu'une règle en dépend, la référence temporelle lue.

Une liste de calcul ne contient que les champs nécessaires au calcul et à la vérification des droits. Elle ne copie ni données d'identité en clair, ni clés privées, ni messages privés.

## 2. Identifiants stables et actes courants

Chaque membre, participant, scrutin, action, jeton, bulletin, engagement, révélation et jugement possède un identifiant stable. Une liste canonique est triée par cet identifiant.

Une vue d'actes contient au plus un acte courant par couple `(membre, objet)`. Un acte de remplacement porte l'identifiant de l'acte remplacé. Les actes concurrents incompatibles ne sont pas départagés par leur date locale ou par leur ordre d'arrivée : ils sont exclus du calcul tant qu'une règle signée ne les a pas résolus.

L'empreinte d'une vue d'actes est calculée sur la liste canonique des couples `(identifiant de l'acte, empreinte de l'acte)`, triée par identifiant. Elle ne dépend pas du commit Git, du miroir ou de l'ordre de synchronisation.

## 3. Sérialisation canonique et empreintes

Les règles suivantes s'appliquent à toutes les listes et à tous les dossiers de calcul :

1. Les fichiers texte sont encodés en UTF-8 avec des fins de ligne `LF` avant signature et calcul d'empreinte.
2. Les objets structurés sont sérialisés en JSON canonique selon RFC 8785. Les clés d'objet sont triées lexicographiquement. Les listes ensemblistes sont triées par identifiant stable, comme indiqué ci-dessus.
3. L'empreinte est le SHA-256 des octets canoniques, représenté par 64 caractères hexadécimaux minuscules.
4. L'empreinte d'une charte, d'un acte ou d'une liste porte sur sa sérialisation canonique. Pour un objet signé, le champ de signature est exclu de l'empreinte de contenu ; une empreinte de l'objet complet, signature incluse, porte alors un nom distinct.
5. Une application qui obtient un résultat différent refuse le dossier et signale la divergence. Elle ne corrige pas silencieusement une liste ou un résultat.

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

Pour un Jugement Majoritaire, le dossier référence par UID et par empreinte la version de [[rKA Jugement majoritaire : algorithme et vecteurs de test]] utilisée, ainsi que les vecteurs de test applicables. Il contient les profils réels et adaptés, les mentions majoritaires, les valeurs majoritaires, le classement et, lorsqu'un tirage départage une égalité, la graine, son périmètre, sa source et les empreintes du tirage.

### Profils réels et profils adaptés par la règle R

Lorsqu'un scénario déclare appliquer la règle R, le dossier contient pour chaque candidat son profil réel, son nombre de jugements réels, son profil adapté et son nombre de mentions synthétiques ajoutées. La référence `N` est le plus grand nombre de jugements réels reçus par un candidat en concurrence dans la même vue. Pour un candidat ayant reçu `j` jugements réels, R ajoute `N - j` mentions synthétiques « À rejeter ». Son profil adapté contient ainsi `N` mentions.

Ces ajouts servent au classement majoritaire et, lorsque le scénario le déclare, au calcul de la mention majoritaire utilisée pour un seuil. Ils ne deviennent jamais des jugements réels et ne comptent pas dans un quorum de jugements réels. Le dossier distingue les mentions réelles des mentions synthétiques et déclare si un seuil de mention porte sur le profil réel ou sur le profil adapté. Si `N` vaut zéro, tous les profils sont vides et aucun classement ne peut désigner un gagnant ; le scénario applicable définit l'issue de ce cas.

## 6. Actes tardifs et nouvelles vues

Une vue et son dossier sont immuables. Un acte reçu après la constitution de la vue ne modifie ni `M`, ni `X`, ni le résultat. Il reste en attente pour une vue ultérieure.

Une admission, une démission, une suspension, un rétablissement, une entrée ou une sortie de groupe produit une nouvelle version canonique de la liste concernée et une nouvelle empreinte. Les nouveaux scrutins et les calculs qui reconstruisent leur vue à chaque évaluation utilisent cette version. Les dossiers antérieurs conservent les empreintes des versions qu'ils ont effectivement utilisées. Un scrutin qui fige son corps électoral à l'ouverture conserve en revanche son dénominateur `M`.

Lorsqu'un scénario écarte les bulletins d'un scrutin encore ouvert à la suite d'une démission ou d'une suspension, cette exclusion est appliquée avant de figer la vue des actes de ce scrutin. Elle modifie la mesure `X`, sans changer le dénominateur `M` figé à l'ouverture ni les dossiers déjà clos.

## 7. Vérification

Le Vérificateur et tout tiers qui rejoue un calcul doivent :

1. recalculer les empreintes de la charte, des listes et des actes ;
2. vérifier que chaque votant ou auteur d'acte appartient au corps électoral requis par le scénario ;
3. recalculer la population `M` lorsqu'elle est déclarée et la mesure `X` depuis la vue ;
4. pour un seuil proportionnel, vérifier que la fraction est réduite et que le dénominateur est strictement positif ; pour un seuil absolu, vérifier que `minimum_absolu` est un entier strictement positif ;
5. rejouer la comparaison en nombres entiers ;
6. pour un Jugement Majoritaire, recalculer les profils réels et adaptés par R, les mentions majoritaires, les valeurs et le classement majoritaires, les seuils de mention sur le profil réel ou adapté déclaré ainsi que l'issue de l'égalité ou du tirage selon [[rKA Jugement majoritaire : algorithme et vecteurs de test]] et le scénario applicable ;
7. refuser tout acte absent de la vue, toute référence inconnue, tout doublon courant et tout résultat divergent.

Le dossier et les vues qu'il référence sont exportés avec le résultat pour permettre cette vérification hors ligne.

Retour à l'analyse : [[rKA Analyse]].