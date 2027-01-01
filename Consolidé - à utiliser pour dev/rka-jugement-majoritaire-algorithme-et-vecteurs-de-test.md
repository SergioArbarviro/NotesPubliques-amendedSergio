---
statut: "brouillon"
para: "projet"
domaines:
  - "recherche"
auteurs:
  - "Sergio Arbarviro"
confidentialite: "publique"
publication:
  - "notes-publiques"
rag: true
titre: "rKA Jugement majoritaire : algorithme et vecteurs de test"
type: "document"
themes:
  - "genie-logiciel"
  - "specification"
  - "jugement-majoritaire"
  - "democratie"
  - "kuneagi"
resume: "Projet de spécification commune du calcul de la mention majoritaire par médiane inférieure, du classement majoritaire, des égalités parfaites, de l’absence de voix sur les durées, de la règle R du scénario 31a et des vecteurs de test, avec les arbitrages rKA du 30 décembre 2026, une précondition externe de certification qui ne modifie pas ces calculs, et des vecteurs de contrôle de complétude par reçus signés et correction des bulletins omis."
schema_version: 1
uid: "01MAZHHG006DVDRW5Y2QYKP58B"
date_creation: "2026-12-30"
langue: "fr"
date_modification: "2027-01-01"
metadata_verifiees: false
---

# **Jugement majoritaire : algorithme et vecteurs de test**

## Objet

Ce projet de document définit le calcul commun du Jugement Majoritaire proposé pour reteKuneAgi. Il distingue la règle publiée par Balinski et Laraki, ses adaptations rKA et les règles propres à chaque scénario lorsqu'une égalité parfaite subsiste.

Les scénarios qui votent, dépouillent, sélectionnent ou vérifient un résultat renvoient à ce document. Ils n'ont pas à en reproduire la théorie. Le dossier de calcul référence la version de ce document et les vecteurs de test applicables. Les reçus signés, le journal en ajout seul, le contrôle de complétude et la correction d'un bulletin valide reçu dans les temps mais omis à tort sont définis dans le §9 de [[rKA Dossiers de calcul et seuils entiers]] ; ils changent les entrées du calcul, pas ses règles de médiane ou de classement.

Lorsque le scénario appartient au périmètre de l’unicité forte, le résultat du présent algorithme demeure un résultat provisoire jusqu’à la certification externe de la vue selon [[rKA Coordination des vues et certificats de quorum]]. Cette précondition ne change ni la médiane inférieure, ni le classement, ni la règle R, ni les vecteurs de test du présent document.

## 1. Référence bibliographique primaire

Référence retenue : Michel Balinski et Rida Laraki, ["A theory of measuring, electing, and ranking"](https://www.pnas.org/content/104/21/8720), *Proceedings of the National Academy of Sciences*, volume 104, numéro 21, 22 mai 2007, pages 8720 à 8725. DOI : `10.1073/pnas.0702634104`. Le contenu a été vérifié sur le PDF primaire fourni, les pages 8723 et 8724 portant sur la *majority-grade* et la *majority-ranking*.

rKA emploie respectivement les termes « mention majoritaire » et « classement majoritaire » pour la *majority-grade* et la *majority-ranking*.

L'article trie les mentions d'un profil dans l'ordre $r_1 \ge r_2 \ge \dots \ge r_n$, de la plus favorable à la moins favorable. Pour un effectif impair $n$, la mention majoritaire est à la position $(n+1)/2$. Pour un effectif pair, l'article retient la fonction *lower-middlemost*, à la position $(n+2)/2$, et non la fonction *upper-middlemost* à la position $n/2$.

Ainsi, pour 20 jugements triés dans cet ordre, la position retenue est la 11. Avec 10 mentions « Bien » et 10 mentions « Assez bien », les positions 1 à 10 valent « Bien » et les positions 11 à 20 valent « Assez bien ». La mention majoritaire est donc « Assez bien ». Une formulation qui donne seulement « la position 10 » sans préciser le sens du tri est ambiguë et, dans le tri décroissant de l'article, erronée. La présente spécification fixe ce tri et lève cette ambiguïté.

## 2. Mentions et profils d'entrée

L'ordre rKA par défaut, de la plus favorable à la moins favorable, est :

1. Excellent ;
2. Très bien ;
3. Bien ;
4. Assez bien ;
5. Passable ;
6. Insuffisant ;
7. À rejeter.

Un profil est le multiensemble des mentions reçues par un candidat dans la vue figée. Sa forme canonique est triée selon l'ordre ci-dessus. Deux profils contenant les mêmes mentions en nombres identiques sont identiques, quel que soit l'ordre de réception des bulletins.

Un profil vide n'a pas de mention majoritaire et ne peut pas gagner un classement. Le scénario applicable précise l'effet de ce vide. Le scénario 20 conserve le texte d'origine en l'absence de jugement. Dans le scénario 31a, si `N = 0`, aucune mention majoritaire ni gagnant n'est calculé, aucune Proposition d'Action n'est sélectionnée et le vote reste ouvert. Si une proposition n'a aucun jugement réel alors que `N > 0`, son profil adapté contient `N` mentions synthétiques « À rejeter » : elle participe au classement adapté, mais ne satisfait pas le quorum de jugements réels et ne peut pas être sélectionnée.

La règle R et la forme des profils réel et adapté sont définies dans [[rKA Dossiers de calcul et seuils entiers]]. Lorsqu'un scénario applique R, il déclare ces deux profils pour le classement. Les mentions synthétiques restent distinguées des jugements réels et ne comptent pas dans un quorum de jugements réels. Le scénario déclare aussi si un seuil de mention porte sur le profil réel ou sur le profil adapté. Dans le scénario 31a, ce seuil porte sur le profil adapté par R. La procédure classe toutes les Propositions d'Action concurrentes avec R, puis vérifie le quorum et les autres conditions sur celle qui arrive en tête. Ce choix démocratique de rKA est explicite et assumé.

Pour appliquer le classement de l'article, les profils comparés doivent avoir le même nombre de mentions après adaptation éventuelle. Un scénario qui ne peut pas garantir cette condition doit définir son adaptation ou refuser le calcul. Il ne compare pas silencieusement des vecteurs de longueurs différentes.

## 3. Calcul de la mention majoritaire

Le pseudo-code suivant utilise des indices commençant à 1 :

```text
MENTION_MAJORITAIRE(profil):
  si profil est vide:
    retourner ABSENT

  trier profil de la mention la plus favorable à la moins favorable
  n = nombre de mentions dans profil

  si n est impair:
    k = (n + 1) / 2
  sinon:
    k = (n + 2) / 2

  retourner profil_trié[k]
```

Cette règle correspond à la *majority-grade* de l'article. Elle retient toujours une mention effectivement présente dans le profil et ne calcule aucune moyenne entre deux mentions.

## 4. Calcul du classement majoritaire

La valeur majoritaire d'un candidat est le vecteur de ses mentions majoritaires successives. À chaque itération, on calcule la mention majoritaire du profil restant, puis on retire une seule occurrence de cette mention avant de recommencer :

```text
VALEUR_MAJORITAIRE(profil):
  restant = copie de profil
  vecteur = liste vide

  tant que restant n'est pas vide:
    m = MENTION_MAJORITAIRE(restant)
    ajouter m à la fin de vecteur
    retirer une occurrence de m de restant

  retourner vecteur
```

Deux candidats sont comparés lexicographiquement par leurs valeurs majoritaires. À la première composante différente, le candidat dont la mention est la plus favorable est classé devant. Si toutes les composantes sont identiques et si les multiensembles de mentions de départ sont identiques, l'égalité est parfaite.

Le théorème 15 de l'article suppose une matrice complète dans laquelle les mêmes juges notent les candidats. rKA applique cette comparaison aux profils définis par le scénario, après adaptation éventuelle par R. Il ne présume pas que des jugements absents sont identiques à des rejets réels.

## 5. Égalités parfaites et absence de voix : décisions rKA du 30 décembre 2026

Les règles suivantes sont des arbitrages utilisateur et non des règles tirées de l'article :

- **Égalité entre amendements, scénario 20** : un tirage vérifiable désigne l'amendement retenu, à partir d'une graine publique à l'échelle du groupe si possible, sinon à l'échelle de toute la communauté.
- **Égalité entre Propositions d'Action, scénario 31a** : aucune Proposition d'Action n'est sélectionnée et le vote reste ouvert jusqu'à ce qu'un jugement réel les départage. Le dossier constatant l'égalité demeure immuable. Un jugement ultérieur alimente une nouvelle vue.
- **Égalité entre paires de durées, scénario 21** : la paire courante de durées est conservée. « Paire courante » désigne la paire inscrite dans la notice du groupe pour l'itération qui se termine, figée par empreinte à l'ouverture des votes. Cette interprétation est confirmée par l'utilisateur le 30 décembre 2026.
- **Absence de voix exprimée sur les durées, scénario 21** : la paire courante est également conservée par défaut, selon la même définition. Ce cas est distinct d'une égalité parfaite entre deux paires ayant reçu des voix.

## 6. Tirage vérifiable entre amendements

La décision du principe de tirage et son périmètre de repli sont acquis. Les modalités techniques de cette section sont des propositions à valider avant implémentation.

### 6.1 Graine et périmètre

Le périmètre est un arbitrage acquis : utiliser une graine publique à l'échelle du groupe si possible, sinon à l'échelle de la communauté. La proposition technique est de ne retenir une graine de groupe que si elle est publique, valide pour ce groupe, disponible selon les règles du dépôt du groupe et référencée dans la vue. À défaut, le repli proposé est la graine publique de la communauté. Dans les deux cas, le dossier devrait enregistrer la graine, son périmètre, sa source et l'empreinte de la vue qui la référence.

Pour limiter les possibilités d'influence du tirage, la proposition technique est aussi que la graine soit imprévisible avant la clôture du scrutin. Ce point reste à valider, comme la sérialisation de la section 6.2. Les scénarios 03b et 41 mentionnent déjà une balise aléatoire publique ou des engagements croisés pour d'autres tirages. La formation et la publication d'une graine propre à un groupe restent toutefois à spécifier. Tant que cette règle n'existe pas, le document propose le repli sur la graine de la communauté.

### 6.2 Classement proposé des candidats

Pour chaque amendement en égalité parfaite, calculer :

1. l'objet JSON canonique `{"candidat":"identifiant de l'amendement","graine":"graine publique"}`, sérialisé en UTF-8 selon les règles de « rKA Dossiers de calcul et seuils entiers », avec les clés triées et sans espaces superflus ;
2. son empreinte SHA-256 des octets UTF-8 de cet objet, en 64 caractères hexadécimaux minuscules ;
3. le classement par empreinte croissante, puis par identifiant croissant en cas d'égalité d'empreinte.

Le premier candidat de ce classement est retenu. Le dossier contient les identifiants triés, les objets canoniques, leurs empreintes et le gagnant. Chaque vérificateur peut ainsi rejouer le tirage sans faire confiance à une application particulière.

## 7. Vecteurs de test

Les calculs T1 à T5, T8, T10, T11 et T13 ont été exécutés avec une implémentation de contrôle. T1 à T4 et T8 portent sur les règles de l'article et le profil vide, T5 sur la proposition technique de tirage, et T10, T11 et T13 sur les règles rKA. T6, T7, T9, T12 et T14 à T16 sont des contrôles contextuels des arbitrages rKA, pas des calculs tirés de l'article. Les profils sont écrits dans l'ordre décroissant de la section 2.

| Test | Entrée | Résultat attendu |
|---|---|---|
| T1, effectif impair, calcul exécuté | Excellent, Bien, Bien, Assez bien, Passable | Position 3 : Bien |
| T2, effectif pair, calcul exécuté | 10 × Bien, puis 10 × Assez bien | Position 11 : Assez bien |
| T3, départage récursif, calcul exécuté | A = Bien, Bien, Assez bien, Passable ; B = Bien, Assez bien, Assez bien, Passable | A gagne à la deuxième composante : Bien contre Assez bien |
| T4, égalité parfaite, calcul exécuté | A et B = Bien, Bien, Assez bien, Passable | Valeurs identiques et multiensembles identiques : égalité parfaite |
| T5, tirage entre amendements, calcul exécuté de la proposition technique | Graine `graine-de-test-rKA-2026-12-30`, candidats `amendement-A` et `amendement-B` | `amendement-A`, empreintes détaillées ci-dessous |
| T6, Propositions d'Action, règle contextuelle | Profils identiques de T4 dans le scénario 31a | Vote ouvert, aucune sélection |
| T7, durées, règle contextuelle | Profils identiques entre la paire courante 10 jours et 3 jours et une paire concurrente 1 heure et 10 minutes | Conservation de la paire courante 10 jours et 3 jours |
| T8, profil vide, calcul exécuté | Aucun jugement | ABSENT, aucun gagnant |
| T9, absence de voix sur les durées, règle contextuelle | Aucun suffrage exprimé ; paire courante 10 jours et 3 jours | Conservation de la paire courante 10 jours et 3 jours par défaut |
| T10, seuil de mention sur le profil adapté, calcul exécuté de la règle rKA | Profil réel = Bien, Bien ; `N = 4` ; profil adapté = Bien, Bien, À rejeter, À rejeter ; seuil = Bien | Profil réel : Bien ; profil adapté : À rejeter ; seuil non atteint sur le profil adapté |
| T11, proposition sans jugement réel, calcul exécuté de R | `j = 0`, `N = 3`, quorum réel = 1 | Profil adapté = 3 × À rejeter ; quorum réel = 0, non atteint ; aucune sélection pour cette proposition |
| T12, toutes les propositions sans jugement, règle contextuelle | `N = 0` | Profils vides, ABSENT, aucun gagnant ; vote ouvert et nouvelle vue après jugement |
| T13, exemple A/B, calcul exécuté de la procédure rKA | A = 19 × Excellent ; B = 20 × Bien ; quorum réel = 20 | A en tête du classement adapté, quorum de A non atteint ; B au quorum mais pas en tête ; aucune sélection |
| T14, bulletin omis avec reçu, règle contextuelle | Liste close issue de T4 ; bulletin valide « Bien » pour A, reçu signé avant clôture mais absent de la liste | Omission prouvée ; nouvelle vue incluant le bulletin ; profils et classement recalculés ; ancien dossier conservé |
| T15, bulletin omis sans reçu, règle contextuelle | Allégation seule, sans reçu ni événement signé prouvant une acceptation dans les temps | Réclamation journalisée ; résultat inchangé automatiquement ; aucun jury automatique |
| T16, correction après publication, règle contextuelle | Cas T14 après publication et application d'un effet | Nouveau dossier suppléant l'ancien, époque et certificat supérieurs si requis ; effet idempotent ou compensé une seule fois ; actes dépendants réexaminés |

Pour T3, les valeurs majoritaires sont :

```json
{
  "A": ["Assez bien", "Bien", "Passable", "Bien"],
  "B": ["Assez bien", "Assez bien", "Passable", "Bien"]
}
```

Pour T5, le tirage proposé entre amendements utilise la graine `graine-de-test-rKA-2026-12-30`. Le résultat attendu est `amendement-A` :

```json
[
  {
    "candidat": "amendement-A",
    "json_canonique": "{\"candidat\":\"amendement-A\",\"graine\":\"graine-de-test-rKA-2026-12-30\"}",
    "sha256": "acf2a86fa88b6588c6dcb3ee936ec1295e7b307fac4c3fce372ececf41b9d263"
  },
  {
    "candidat": "amendement-B",
    "json_canonique": "{\"candidat\":\"amendement-B\",\"graine\":\"graine-de-test-rKA-2026-12-30\"}",
    "sha256": "c2660eefe124b9c4e9ea61b7fc719b1b3a1e81d5d4faa49d844730ccb8199117"
  }
]
```

## 8. Vérification et propagation

Le Vérificateur et tout tiers qui rejoue un scrutin doivent d'abord contrôler la complétude des entrées selon le §9 de [[rKA Dossiers de calcul et seuils entiers]] : signatures et révisions des actes, reçus, chaîne du journal, correspondance avec la liste de clôture et distinction entre omission prouvée et acte tardif. Ils recalculent ensuite les mentions majoritaires, les valeurs majoritaires, le classement et le sort de l'égalité éventuelle. Pour un tirage, ils recalculent aussi chaque empreinte à partir de la graine exportée. Dans le scénario 31a, ils vérifient aussi que le seuil de mention utilise le profil adapté par R et que le quorum réel et les autres conditions sont contrôlés sur la proposition en tête après le classement de toutes les concurrentes.

Lorsque le scénario exige l’unicité forte, ils vérifient en outre le registre source, les attestations, le certificat strict `3X > 2C`, la liaison avec le dossier et la précédence de l’époque selon [[rKA Dossiers de calcul et seuils entiers]] et [[rKA Coordination des vues et certificats de quorum]]. L’hypothèse `3B < C` reste une condition de garantie et non un fait que le recalcul du Jugement Majoritaire pourrait établir.

La propagation au Glossaire métier, à « rKA Dossiers de calcul et seuils entiers », à `rKA Analyse.md` et aux scénarios 19, 20, 21, 30b, 31a, 33 et 51 a été effectuée localement le 30 décembre 2026. La précondition de coordination a été ajoutée le même jour dans [[rKA Coordination des vues et certificats de quorum]] et propagée aux scénarios 30a, 30b, 31a et 31b, sans extension implicite aux autres scrutins. Les scénarios qui se contentent d'annoncer un vote ultérieur n'ont pas à reproduire cet algorithme.

Les questions propres à la règle R dans le scénario 31a, relevant du §4.2 de l'audit, ont été arbitrées localement le 30 décembre 2026 : seuil de mention sur le profil adapté, classement de toutes les propositions avant vérification des conditions sur celle en tête, branches sans jugement explicitées et choix démocratique assumé. Restent à arbitrer séparément la formation de la graine de groupe, les autres modalités techniques du tirage et les effets détaillés d'un dépouillement vide du scénario 20 relevant du §4.14 de l'audit. Ces points ne modifient ni la médiane inférieure ni les décisions du 30 décembre 2026 sur les égalités, la paire courante et l'absence de voix sur les durées.

Retour à l'analyse : [[rKA Analyse]].