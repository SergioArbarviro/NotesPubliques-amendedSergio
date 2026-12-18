# Périmètre Git, inventaire et contrôles documentaires

[Sommaire](README.md) · [Correspondance](01-comparaison-et-couverture.md) · [Calculs et essais métier](06-recette.md)

## Deux états Git, un seul corpus d’audit

Audit effectué le **17 décembre 2026** sur l’historique de `git@github.com:SergioArbarviro/NotesPubliques-amendedSergio.git`. La comparaison part de la racine du dépôt pour inclure les onze fichiers alors placés à côté de `kunereti/`. Les noms des branches et des dossiers dans ce rapport correspondent à leur état au moment de l’audit.

| Repère | Révision et état constaté | Périmètre |
| --- | --- | --- |
| K | [4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/commit/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d), 27 novembre, Michaël Launay | `master`, `origin/master` et ancêtre commun. [Analyse KR][src-KA], [glossaire KR][src-KG], [conception][src-KC], [présentation][src-KP] et 51 fiches. |
| rKA | [083c670f58e099657f62cf8af7f736b985586f56](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/commit/083c670f58e099657f62cf8af7f736b985586f56), 16 décembre | `origin/reteKuneAgi`. Dernier changement observé sur 04b. Les 131 commits supplémentaires sont attribués à `SergioArbarviro` dans le champ auteur Git. |

L’audit compare les règles écrites dans ces deux révisions. Le champ auteur des commits documente la provenance des textes sans attribuer chaque décision de conception à une personne. Les commandes de contrôle ci-dessous utilisent les identifiants de révision pour que les résultats restent reproductibles même si les branches évoluent.

| Chemin dans la branche amendée | Modifications par rapport à la base |
| --- | --- |
| `kunereti/` | 68 fichiers touchés, 8 811 lignes ajoutées et 654 retirées. 66 créations, modification de [KR Analyse][src-BA] et suppression de `présentation_kunereti.md`. Aucune modification des 51 fiches KR ni de `kunereti.md`. |
| `reteKuneAgi/` | 11 créations, 2 134 lignes ajoutées. Présentation, analyse, glossaire et huit fiches retravaillées. |
| Total | **79 fichiers changés**, 77 créations, 1 modification, 1 suppression. 10 945 lignes ajoutées, 654 retirées. Comptage Git sans détection de renommage. |

<a id="suivi"></a>

## Suivi du 18 décembre 2026

Ce contrôle complémentaire porte sur [`master` à la révision `3ec388f`][src-S18]. Il vérifie la couverture du nouveau dossier et reprend les trois cas prioritaires. Les chapitres 01 à 06 restent rattachés au 16 décembre.

Le [guide du dossier consolidé][src-S18-dev] désigne les textes à utiliser pour le développement. Le [guide des documents de travail][src-S18-travail] écarte explicitement les brouillons. Sur les 45 scénarios de l’analyse, **27 ont une fiche dans le dossier consolidé** (17 rKA et 10 KR). Les scénarios 07 et 41 ont désormais une fiche consolidée. Pour le 52, deux versions figurent dans les documents de travail. Les 18 scénarios sans fiche dans le dossier consolidé sont 19, 20, 21, 22, 23, 27a, 27b, 28, 29, 30a, 30b, 31, 44, 45, 46a, 46b, 47 et 52.

| Cas | Ce qui a changé | Décision proposée à la relecture |
| --- | --- | --- |
| [31 · Sélection](04-votes-et-selection.md#v1) | [L’analyse][src-S18-31] admet l’égalité pour les jetons, le quorum et la mention. Le [glossaire][src-S18-glossaire] exige encore strictement plus de 20 % de jetons et énumère trois conditions sans citer la première place. | Avec 100 membres, 20 jetons, 20 jugements, la médiane « Bien » et une action seule en tête, l’analyse sélectionne l’action et le glossaire l’écarte. Choisir la règle à la frontière et l’inscrire dans les deux textes avant de fixer le résultat de [T41](06-recette.md#t41). |
| [04b et 27b · Reprise du compte](02-identites-et-annuaire.md#i4) | [L’analyse][src-S18-04b] précise le contrôle du pseudonyme. [04b][src-S18-reprise] prévoit encore un échange privé avant la création des nouvelles clés de membre. [03b][src-S18-03b] suppose que la candidate possède déjà des clés. [27b][src-S18-27b] décrit le chiffrement pour la candidate et ses vérificateurs. | Préciser avec quelles clés Bob peut répondre après la perte de son appareil et de sa phrase de secours. Vérifier dans [T08](06-recette.md#t08) qu’un refus laisse le compte intact et qu’un succès conserve une seule adhésion. |
| [03c et 38b · Annuaire](02-identites-et-annuaire.md#i6) | [38b][src-S18-relais] détaille la relance et exclut les contacts déjà présents lors du remplacement d’un membre défaillant. Le [raccordement initial par numéro][src-S18-sortie] peut encore créer un doublon avant toute relance, même si tous répondent. | Contrôler dès le départ l’unicité exigée à [l’insertion][src-S18-insertion]. Rejouer [T12](06-recette.md#t12) avec cinq membres et deux voisins par sens. Après le départ de A, C ne doit pas recevoir deux fois E. |

## Lire les références du rapport du 16 décembre

Les liens courts ouvrent le fichier à la révision examinée et, le cas échéant, les lignes visées. Les indications « longue » et « courte » désignent les séries de noms. Elles ne fixent aucune priorité normative.

| Préfixe | Chemin et sens |
| --- | --- |
| K, par exemple K20 | Fiche originale `kunereti/Analyse/KR Scénario …` sur la base. KA, KG, KC et KP désignent respectivement analyse, glossaire, conception et présentation d’origine. |
| BA | `kunereti/Analyse/KR Analyse.md` modifiée dans la branche rKA. |
| L | `kunereti/Analyse/rKA Scénario …`, série longue. [LA][src-LA] et [LG][src-LG] désignent son analyse et son glossaire. |
| M | `kunereti/Analyse/rka-scénario-…`, série courte. Trente fichiers portent le suffixe `_MistralVibe`, les deux exceptions sont 04b et 23. |
| R | `reteKuneAgi/rka-scénario-…`, série du 16 décembre. [RA][src-RA] et [RG][src-RG] sont des copies identiques octet pour octet de LA et LG. [RP][src-RP] est la présentation amendée. |

**Méthode.** Prendre les 45 titres de RA comme catalogue de travail, la présentation comme expression du besoin, le glossaire comme source des valeurs proposées et les fiches comme descriptions des comportements. Rapprocher les versions par numéro et par sens métier, y compris les renvois à KR. Pour 01a à 04b, lire la série R comme révision plus récente et vérifier si elle lève les réserves des séries L et M. Aucun texte observé ne désigne une série entière comme normative. En cas de divergence, conserver les deux lectures et présenter l’arbitrage comme une proposition.

## Les 72 fichiers de scénarios ajoutés

Les trois séries ne sont pas trois listes de fonctions à additionner. Les 32 numéros de L apparaissent tous dans M. Les huit de R sont un sous-ensemble de ces 32 numéros. Les autres entrées se trouvent dans la [table complète](01-comparaison-et-couverture.md).

| Numéro et résumé de l’analyse | Série longue | Série courte | Dossier séparé |
| --- | --- | --- | --- |
| [01a][src-RA-115] · Fonder | [L01a][src-L01a] | [M01a][src-M01a] | [R01a][src-R01a] |
| [01b][src-RA-121] · Dupliquer une communauté | [L01b][src-L01b] | [M01b][src-M01b] | [R01b][src-R01b] |
| [02][src-RA-127] · Rejoindre | [L02][src-L02] | [M02][src-M02] | [R02][src-R02] |
| [03a][src-RA-133] · Admission légère | [L03a][src-L03a] | [M03a][src-M03a] | [R03a][src-R03a] |
| [03b][src-RA-139] · Admission robuste | [L03b][src-L03b] | [M03b][src-M03b] | [R03b][src-R03b] |
| [03c][src-RA-145] · Insérer dans l’annuaire | [L03c][src-L03c] | [M03c][src-M03c] | [R03c][src-R03c] |
| [04a][src-RA-166] · Perte en mode léger | [L04a][src-L04a] | [M04a][src-M04a] | [R04a][src-R04a] |
| [04b][src-RA-172] · Perte en mode robuste | [L04b][src-L04b] | [M04b][src-M04b] | [R04b][src-R04b] |
| [14a][src-RA-235] · Créer le premier texte | [L14a][src-L14a] | [M14a][src-M14a] | — |
| [14b][src-RA-247] · Créer le groupe | [L14b][src-L14b] | [M14b][src-M14b] | — |
| [15][src-RA-253] · Entrer ou sortir | [L15][src-L15] | [M15][src-M15] | — |
| [19][src-RA-271] · Voter les amendements | [L19][src-L19] | [M19][src-M19] | — |
| [20][src-RA-277] · Dépouiller | [L20][src-L20] | [M20][src-M20] | — |
| [21][src-RA-283] · Publier ou continuer | [L21][src-L21] | [M21][src-M21] | — |
| [22][src-RA-289] · Dupliquer un travail | [L22][src-L22] | [M22][src-M22] | — |
| [23][src-RA-295] · Fusionner des problèmes | [L23][src-L23] | [M23][src-M23] | — |
| [27a][src-RA-351] · Correspondance privée | [L27a][src-L27a] | [M27a][src-M27a] | — |
| [27b][src-RA-357] · Échanges d’admission | [L27b][src-L27b] | [M27b][src-M27b] | — |
| [28][src-RA-363] · Juger un signalement | [L28][src-L28] | [M28][src-M28] | — |
| [29][src-RA-369] · Écrire dans deux langues | [L29][src-L29] | [M29][src-M29] | — |
| [30a][src-RA-378] · Prioriser les problèmes | [L30a][src-L30a] | [M30a][src-M30a] | — |
| [30b][src-RA-384] · Juger une action | [L30b][src-L30b] | [M30b][src-M30b] | — |
| [31][src-RA-390] · Sélectionner et mandater | [L31][src-L31] | [M31][src-M31] | — |
| [38a][src-RA-190] · Démissionner | [L38a][src-L38a] | [M38a][src-M38a] | — |
| [38b][src-RA-196] · Réparer l’annuaire | [L38b][src-L38b] | [M38b][src-M38b] | — |
| [40][src-RA-219] · Suspendre et rétablir | [L40][src-L40] | [M40][src-M40] | — |
| [42][src-RA-227] · Suivre un intérêt | [L42][src-L42] | [M42][src-M42] | — |
| [44][src-RA-301] · Décider de la composition | [L44][src-L44] | [M44][src-M44] | — |
| [45][src-RA-307] · Apprécier ses pairs | [L45][src-L45] | [M45][src-M45] | — |
| [46a][src-RA-313] · Inactivité individuelle | [L46a][src-L46a] | [M46a][src-M46a] | — |
| [46b][src-RA-319] · Inactivité collective | [L46b][src-L46b] | [M46b][src-M46b] | — |
| [47][src-RA-325] · Contrôler la conformité | [L47][src-L47] | [M47][src-M47] | — |

<a id="d1"></a>

## D1 · P1 · Désigner une seule spécification applicable

- [BA, l. 40–47][src-BA-40-47] change la référence de conception en `reteKuneAgi` mais conserve la chaîne contribution → idées → proposition. [RA, l. 41–48][src-RA-41-48] décrit déjà un autre modèle. Il n’existe pas de note de conception `reteKuneAgi.md` dans cet arbre. Rétablir les renvois KR dans l’espace général et rédiger une note des différences rKA qui cite le socle commun.
- [RA, l. 101–109][src-RA-101-109] annonce des plages incluant 06, 17 et 43, absents des titres, et arrête le parcours nominal à 30. Actualiser le diagramme avec les suffixes et l’étape 31. Éviter les intitulés de fiches en texte brut. L’analyse contient 45 lignes « Fiche » dont seulement 10 liens directs de cette forme vers KR.
- [RA, l. 426][src-RA-426] annonce un dépôt de contenus à la fondation, [R01a, l. 80][src-R01a-80] écarte le dépôt d’idées et [RP, l. 530–544][src-RP-530-544] le dessine encore. [RP, l. 641][src-RP-641] confirme l’abandon des idées. [RG, l. 138][src-RG-138] en conserve l’agent curateur tandis que [RP, l. 618–623][src-RP-618-623] et [RA, l. 73–77][src-RA-73-77] donnent quatre missions. Corriger le schéma et l’exemple d’amendement.
- [RP, l. 705][src-RP-705] conserve le jeton d’opposition. [L30a, l. 38–40][src-L30a-38-40] décrit une priorité exclusivement positive. [RA, l. 470–484][src-RA-470-484] garde des paramètres anciens dans la colonne intitulée « Dans reteKuneAgi », dont un comité sans seuil. Déplacer les comparaisons historiques dans une annexe étiquetée et renvoyer les paramètres applicables à une charte unique.
- Le texte d’orientation de [RP, l. 44][src-RP-44] annonce des sections 7 et 8 qui sont devenues 8 et 9. Le résumé de [RP, l. 21][src-RP-21] et [RA, l. 45][src-RA-45] annoncent quatorze croquis. Dix appels d’image sont échappés dans RP et visent d’anciens chemins absents. Les quatorze sources KR existent sous `kunereti/kunereti_images/`, mais les écrans de dépôt d’idées, de validation et de comité doivent être repensés pour la variante. L’index général de la branche pointe encore vers la présentation KR supprimée. Le régénérer depuis les documents retenus.

**Organisation proposée.** Conserver la documentation KR d’origine. Dans l’espace rKA, maintenir un index, un glossaire, la présentation, une liste des décisions datées et une fiche active par scénario. Conserver les autres états dans l’historique ou des archives désignées, après rapprochement des apports. Un renvoi à KR indique la révision et les dérogations. Chaque fiche porte rôle, préconditions, données lues et écrites, droits, déclencheur, nominal, erreurs, délais, sortie, effets répétés, recours et identifiants de recette. Lancer les contrôles ci-dessous à chaque modification.

<a id="d2"></a>

## D2 · P1 · Fiabilité des en-têtes et des exemples

Contrôle exécuté avec Python 3 et PyYAML 6.0.3. Le contrôle recherche un bloc encadré par deux lignes `---` et exige le délimiteur ouvrant dès la première ligne. Sur les **77 fichiers ajoutés**, 63 blocs se chargent, 11 échouent à l’analyse YAML et 3 ne satisfont pas la convention d’ouverture. La lecture YAML ne valide pas à elle seule un schéma métier.

| Symptôme | Occurrences et repères | Correction proposée |
| --- | --- | --- |
| Deux-points suivis d’une espace dans un titre non protégé | [L01a, l. 13][src-L01a-13], [L01b, l. 13][src-L01b-13], [L03b, l. 13][src-L03b-13], [L04a, l. 13][src-L04a-13], [L04b, l. 13][src-L04b-13], [L38a, l. 12][src-L38a-12], [L40, l. 12][src-L40-12] et [L42, l. 12][src-L42-12] | Encadrer la valeur de guillemets doubles. Corriger aussi le titre « 01 » de 01a. |
| Apostrophe interne dans une valeur entre apostrophes | [L46a, l. 10][src-L46a-10], [LG, l. 21][src-LG-21] et [RG, l. 21][src-RG-21] | Doubler chaque apostrophe interne ou choisir des guillemets doubles. |
| Ouverture manquante ou décalée | [M03b, l. 1–29][src-M03b-1-29], [L46b, l. 1–3][src-L46b-1-3] et [L47, l. 1–3][src-L47-1-3] | Ajouter le délimiteur à M03b et corriger ses clés échappées. Supprimer la ligne vide avant le délimiteur des deux autres. |
| Identifiants absents ou répétés | Les 32 fiches L ne déclarent aucun champ `uid`. Dans les en-têtes délimités des deux dossiers d’analyse, 9 valeurs brutes apparaissent plusieurs fois. | Réserver un identifiant au document logique, séparer famille, numéro et révision. Ne pas indexer deux objets distincts avec la même clé. |
| Exemples techniques altérés par l’échappement Markdown | [RP, l. 551–567][src-RP-551-567] lit `ideas` comme chaîne et conserve des barres obliques inverses dans les clés. [RP, l. 577–584][src-RP-577-584] échoue à la ligne 581. | Retirer les échappements dans les blocs de code, contrôler les types attendus et synchroniser les états de l’exemple avec les règles adoptées. |

Les neuf valeurs répétées couvrent les analyses BA, LA et RA, les glossaires KG, LG et RG, la fiche KR 03 et les variantes M03a et R03a, puis les six paires M et R de 01a, 01b, 02, 03c, 04a et 04b. Une copie identique peut être volontaire. Le risque survient quand un index ne sait pas quelle révision afficher. Le champ brut de M03b, hors en-tête reconnu, reprend aussi l’identifiant de R03b.

**Liens.** Sur les 77 ajouts, la recherche des doubles crochets non échappés par nom de fichier exact donne 113 occurrences. 56 ont une seule cible, 46 en ont deux, 11 n’en ont aucune sous le nom indiqué. Les deux noms ambigus sont l’analyse et le glossaire rKA. Les huit libellés sans cible sont détaillés par le script. Il s’agit d’un contrôle de nom, sans interprétation des alias, des préférences d’Obsidian ou des liens externes. Le rendu Mermaid n’a pas été exécuté. Tester notamment les crochets échappés du diagramme de [RP, l. 528–539][src-RP-528-539].

## Reproduire les constats

Exécuter les commandes et les blocs Python depuis **la racine du dépôt** dans un clone contenant les révisions citées. Git lit directement l’historique, y compris les anciens chemins `kunereti/` et `reteKuneAgi/`. Le contrôle documentaire utilise Python 3 et PyYAML.

```bash
git merge-base 4ffad57 083c670
git rev-list --left-right --count 4ffad57...083c670
git diff --no-renames --shortstat 4ffad57 083c670
git -c core.quotepath=false diff --no-renames --name-status 4ffad57 083c670
git show '083c670:reteKuneAgi/rKA Analyse.md' | cat -n
git show "083c670:kunereti/Analyse/rKA Scénario 31 Sélectionner Proposition d'Action.md" | cat -n
```

Le bloc Python vérifie les ensembles de scénarios, les copies de référence, les métadonnées et les liens. Les identifiants sont lus dans les blocs délimités, y compris lorsqu’une autre ligne du bloc est invalide. Les deux derniers exemples YAML de la présentation sont contrôlés séparément. Ces tests décrivent les instantanés audités et signalent les défauts observés. Pour tester une future correction, actualiser la cible et les attentes.

```python
from collections import Counter, defaultdict
from pathlib import PurePosixPath as Path
import re, subprocess, yaml

base, cible = "4ffad57", "083c670"
def git(*args):
    return subprocess.check_output(["git", *args]).decode()

def fichiers(ref):
    return [p for p in git("ls-tree", "-r", "--name-only", "-z", ref, "--",
                           "kunereti", "reteKuneAgi").split("\0") if p.endswith(".md")]

def lire(ref, p):
    return git("show", f"{ref}:{p}")

analyse = lire(cible, "reteKuneAgi/rKA Analyse.md")
def catalogue(texte):
    return [f"{int(n):02d}{s}" for n, s in
            re.findall(r"^### (\d+)([abc]?)\.", texte, re.M)]

kr = catalogue(lire(base, "kunereti/Analyse/KR Analyse.md"))
rka = catalogue(analyse)
assert kr and set(kr) == {f"{i:02}" for i in range(1, 52)} and len(kr) == 51
assert len(rka) == len(set(rka)) == 45
series = defaultdict(set)
identifiants = defaultdict(list)
bilan = Counter()
for p in fichiers(cible):
    nom = Path(p).name
    texte = lire(cible, p)
    m = re.match(r"^(rKA Scénario |rka-scénario-)(\d\d[abc]?)[ -]", nom)
    if m:
        serie = "R" if p.startswith("reteKuneAgi/") else ("L" if nom.startswith("rKA ") else "M")
        assert m[2] not in series[serie]
        series[serie].add(m[2])
    if not (p.startswith("reteKuneAgi/") or p.startswith("kunereti/Analyse/")):
        continue
    entete = re.match(r"\A---\r?\n(.*?)^---[ \t]*\r?$", texte, re.M | re.S)
    if entete:
        uid = re.search(r"^uid: *(\S+)", entete[1], re.M)
        if uid:
            identifiants[uid[1]].append(p)
    if nom.startswith("KR "):
        continue
    if not entete:
        bilan["délimiteur"] += 1
        print("Ouverture", p)
        continue
    try:
        yaml.safe_load(entete[1])
        bilan["lisible"] += 1
    except yaml.YAMLError as e:
        bilan["YAML"] += 1
        print("YAML", p, e.problem_mark.line + 2)

assert series["L"] == series["M"] and series["R"] < series["L"] <= set(rka)
print("Fiches", {s: len(ids) for s, ids in series.items()})
print("Sans fiche propre", sorted(set(rka) - series["L"]))
print("Sans numéro repris", sorted(set(kr) - {n[:2] for n in rka}))
print("En-têtes rKA", dict(bilan))
print("UID répétés", sum(len(v) > 1 for v in identifiants.values()))
for uid, chemins in identifiants.items():
    if len(chemins) > 1:
        print(uid, len(chemins))
print("Liens KR", len(re.findall(r"^- \*\*Fiche.*?\[\[KR ", analyse, re.M)))
print("Croquis échappés", lire(cible, "reteKuneAgi/présentation_reteKuneAgi.md").count(r"!\[\["))
for nom in ("rKA Analyse.md", "rKA Glossaire métier.md"):
    assert lire(cible, "reteKuneAgi/" + nom) == lire(cible, "kunereti/Analyse/" + nom)

# Résolution documentaire par nom de fichier exact dans l'arbre cible.
noms = Counter(Path(p).stem for p in git("ls-tree", "-r", "--name-only",
                                        "-z", cible).split("\0") if p.endswith(".md"))
liens = Counter()
for p in fichiers(cible):
    if p.startswith(("reteKuneAgi/", "kunereti/Analyse/rKA ", "kunereti/Analyse/rka-")):
        liens.update(re.findall(r"\[\[([^\[\]\n#|]+)(?:[|#][^\]\n]+)?\]\]", lire(cible,p)))
print("Nombres de cibles et occurrences",
      {n: sum(v for k,v in liens.items() if noms[k] == n) for n in (0,1,2)})
print("Sans cible exacte", sorted(k for k in liens if not noms[k]))

presentation = lire(cible, "reteKuneAgi/présentation_reteKuneAgi.md")
exemple = yaml.safe_load("\n".join(presentation.splitlines()[552:566]))
print("Type de ideas", type(exemple["ideas"]).__name__, "cibles", exemple["targets"])
try:
    yaml.safe_load("\n".join(presentation.splitlines()[577:583]))
except yaml.YAMLError as e:
    print("Processus illisible, ligne", 578 + e.problem_mark.line)

# Suivi du 18 décembre, indépendant du décompte des variantes au 16.
suivi = "3ec388f"
dossier = "Consolidé - à utiliser pour dev"
annonces = catalogue(lire(suivi, dossier + "/rKA Analyse.md"))
assert len(annonces) == 45 and set(annonces) == set(rka)
chemins = git("ls-tree", "-r", "--name-only", "-z", suivi, "--", dossier).split("\0")
fiches = {}
for chemin in chemins:
    m = re.match(r"^(KR Scénario |rka-scénario-)(\d\d[abc]?)[ -]", Path(chemin).name)
    if m:
        assert m[2] in annonces and m[2] not in fiches
        fiches[m[2]] = "KR" if m[1].startswith("KR") else "rKA"
assert Counter(fiches.values()) == {"KR": 10, "rKA": 17}
print("Fiches consolidées", len(fiches), "sur", len(annonces))
print("Sans fiche consolidée", sorted(set(annonces) - set(fiches)))
```

Les vérifications reposent sur les objets Git locaux et des calculs de spécification. Aucun service de temps, logiciel de vote, déploiement, serveur de messagerie ou instance de production n’a été sollicité pour des essais. Les liens externes de référence sur la confidentialité et l’horodatage sont cités aux endroits où ils motivent une recommandation.

[src-S18]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/commit/3ec388f69376a20abf3a65f9e199d71c33f08f17
[src-S18-dev]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3ec388f69376a20abf3a65f9e199d71c33f08f17/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/Readme.md?plain=1#L1-L4
[src-S18-travail]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3ec388f69376a20abf3a65f9e199d71c33f08f17/Travail%20-%20ne%20pas%20utiliser/Readme.md?plain=1#L1-L5
[src-S18-31]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3ec388f69376a20abf3a65f9e199d71c33f08f17/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L390-L394
[src-S18-glossaire]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3ec388f69376a20abf3a65f9e199d71c33f08f17/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L76-L78
[src-S18-04b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3ec388f69376a20abf3a65f9e199d71c33f08f17/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L172-L176
[src-S18-reprise]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3ec388f69376a20abf3a65f9e199d71c33f08f17/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md?plain=1#L56-L64
[src-S18-03b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3ec388f69376a20abf3a65f9e199d71c33f08f17/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md?plain=1#L48
[src-S18-27b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3ec388f69376a20abf3a65f9e199d71c33f08f17/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L357-L361
[src-S18-relais]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3ec388f69376a20abf3a65f9e199d71c33f08f17/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38b-quitter-la-communaut%C3%A9-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L70-L72
[src-S18-sortie]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3ec388f69376a20abf3a65f9e199d71c33f08f17/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-38b-quitter-la-communaut%C3%A9-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L56-L57
[src-S18-insertion]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3ec388f69376a20abf3a65f9e199d71c33f08f17/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md?plain=1#L57-L58
[src-KA]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Analyse.md
[src-KG]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/Analyse/KR%20Glossaire%20m%C3%A9tier.md
[src-KC]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/kunereti.md
[src-KP]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti/pr%C3%A9sentation_kunereti.md
[src-BA]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/KR%20Analyse.md
[src-LA]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Analyse.md
[src-LG]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Glossaire%20m%C3%A9tier.md
[src-RA]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md
[src-RG]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Glossaire%20m%C3%A9tier.md
[src-RP]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md
[src-RA-115]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L115
[src-L01a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2001a%20Fonder%20communaut%C3%A9%20%C3%A0%20partir%20de%20rien.md
[src-M01a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-01a-fonder-une-communaut%C3%A9-%C3%A0-partir-de-rien_MistralVibe.md
[src-R01a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-01a-fonder-une-communaut%C3%A9-%C3%A0-partir-de-rien.md
[src-RA-121]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L121
[src-L01b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2001b%20Fonder%20communaut%C3%A9%20%C3%A0%20partir%20communaut%C3%A9%20existante.md
[src-M01b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-01b-fonder-une-communaut%C3%A9-%C3%A0-partir-d-une-communaut%C3%A9-existante_MistralVibe.md
[src-R01b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-01b-fonder-une-communaut%C3%A9-%C3%A0-partir-d-une-communaut%C3%A9-existante.md
[src-RA-127]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L127
[src-L02]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2002%20Rejoindre%20la%20communaut%C3%A9.md
[src-M02]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-02-rejoindre-une-communaut%C3%A9_MistralVibe.md
[src-R02]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-02-rejoindre-une-communaut%C3%A9.md
[src-RA-133]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L133
[src-L03a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2003a%20Admettre%20un%20candidat%20en%20mode%20l%C3%A9ger.md
[src-M03a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-03a-admettre-un-candidat-en-mode-l%C3%A9ger_MistralVibe.md
[src-R03a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03a-admettre-un-candidat-en-mode-l%C3%A9ger.md
[src-RA-139]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L139
[src-L03b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2003b%20Admettre%20un%20candidat%20en%20mode%20robuste.md
[src-M03b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste_MistralVibe.md
[src-R03b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste.md
[src-RA-145]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L145
[src-L03c]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2003c%20Accueil%20Annuaire%20Distribu%C3%A9.md
[src-M03c]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif_MistralVibe.md
[src-R03c]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-03c-admettre-un-candidat-lorsque-l-annuaire-distribu%C3%A9-est-actif.md
[src-RA-166]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L166
[src-L04a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2004a%20R%C3%A9inscription%20en%20mode%20l%C3%A9ger.md
[src-M04a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-04a-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-l%C3%A9ger_MistralVibe.md
[src-R04a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-04a-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-l%C3%A9ger.md
[src-RA-172]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L172
[src-L04b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2004b%20R%C3%A9inscription%20en%20mode%20robuste.md
[src-M04b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md
[src-R04b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md
[src-RA-235]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L235
[src-L14a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2014a%20Cr%C3%A9ation%20Doc%20v1.md
[src-M14a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-14a-cr%C3%A9er-la-premi%C3%A8re-version-d-un-probl%C3%A8me-ou-d-une-proposition-d-action_MistralVibe.md
[src-RA-247]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L247
[src-L14b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2014b%20Cr%C3%A9ation%20Groupe%20Travail.md
[src-M14b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-14b-ouvrir-un-groupe-de-travail_MistralVibe.md
[src-RA-253]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L253
[src-L15]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2015%20Rejoindre%20Quitter%20Groupe%20Travail.md
[src-M15]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-15-rejoindre-ou-quitter-un-groupe-de-travail_MistralVibe.md
[src-RA-271]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L271
[src-L19]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2019%20Vote%20amendements%20Jugement%20Majoritaire.md
[src-M19]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-19-voter-les-amendements-au-jugement-majoritaire_MistralVibe.md
[src-RA-277]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L277
[src-L20]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2020%20D%C3%A9pouiller%20Jugement%20Majoritaire.md
[src-M20]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-20-d%C3%A9pouiller-le-scrutin-de-jugement-majoritaire-et-produire-la-nouvelle-version_MistralVibe.md
[src-RA-283]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L283
[src-L21]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2021%20Clore%20It%C3%A9ration%20%20Publier%20Poursuivre.md
[src-M21]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-21-clore-l-it%C3%A9ration-publier-ou-continuer_MistralVibe.md
[src-RA-289]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L289
[src-L22]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2022%20Dupliquer%20Groupe%20Travail.md
[src-M22]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-22-dupliquer-une-proposition_MistralVibe.md
[src-RA-295]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L295
[src-L23]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2023%20Fusionner%20Probl%C3%A8mes.md
[src-M23]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-23-fusionner-deux-probl%C3%A8mes-concurrents.md
[src-RA-351]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L351
[src-L27a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2027a%20Message%20priv%C3%A9%20entre%20membres.md
[src-M27a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-27a-envoyer-un-message-priv%C3%A9-%C3%A0-un-autre-membre-de-la-communaut%C3%A9_MistralVibe.md
[src-RA-357]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L357
[src-L27b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2027b%20Message%20priv%C3%A9%20Candidat%20-%20V%C3%A9rificateurs.md
[src-M27b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-27b-%C3%A9changer-des-messages-priv%C3%A9s-entre-un-candidat-et-ses-v%C3%A9rificateurs_MistralVibe.md
[src-RA-363]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L363
[src-L28]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2028%20Signaler%20contenu.md
[src-M28]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-28-signaler-un-contenu-et-le-faire-juger_MistralVibe.md
[src-RA-369]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L369
[src-L29]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2029%20Modifier%20contenu%20groupe%20multilingue.md
[src-M29]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-29-modifier-un-contenu-dans-un-groupe-multilingue_MistralVibe.md
[src-RA-378]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L378
[src-L30a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2030a%20Prioriser%20Probl%C3%A8me.md
[src-M30a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-30a-prioriser-un-probl%C3%A8me_MistralVibe.md
[src-RA-384]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L384
[src-L30b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2030b%20Jugement%20sur%20Proposition%20d%27Action.md
[src-M30b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-30b-porter-un-jugement-sur-une-proposition-d-action_MistralVibe.md
[src-RA-390]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L390
[src-L31]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2031%20S%C3%A9lectionner%20Proposition%20d%27Action.md
[src-M31]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-31-s%C3%A9lectionner-une-proposition-d-action_MistralVibe.md
[src-RA-190]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L190
[src-L38a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2038a%20Quitter%20communaut%C3%A9.md
[src-M38a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-38a-quitter-la-communaut%C3%A9_MistralVibe.md
[src-RA-196]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L196
[src-L38b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2038b%20Quitter%20Annuaire%20Distribu%C3%A9.md
[src-M38b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-38b-quitter-la-communaut%C3%A9-lorsque-l-annuaire-distribu%C3%A9-est-actif_MistralVibe.md
[src-RA-219]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L219
[src-L40]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2040%20Suspendre%20r%C3%A9tablir%20droits%20membre.md
[src-M40]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-40-suspendre-et-r%C3%A9tablir-les-droits-d-un-membre_MistralVibe.md
[src-RA-227]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L227
[src-L42]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2042%20Centres%20d%27int%C3%A9r%C3%AAt.md
[src-M42]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-42-rechercher-et-suivre-ses-centres-d-int%C3%A9r%C3%AAt_MistralVibe.md
[src-RA-301]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L301
[src-L44]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2044%20Admettre%20Exclure%20Participant%20Groupe.md
[src-M44]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-44-admettre-ou-exclure-un-participant-par-un-vote-du-groupe_MistralVibe.md
[src-RA-307]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L307
[src-L45]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2045%20Appr%C3%A9cier%20Comportement%20Coop%C3%A9ratif.md
[src-M45]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-45-appr%C3%A9cier-le-comportement-coop%C3%A9ratif-de-ses-pairs-%C3%A0-la-sortie-d-un-groupe_MistralVibe.md
[src-RA-313]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L313
[src-L46a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2046a%20Eviction%20groupe%20membre%20inactif.md
[src-M46a]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-46a-constater-l-inactivit%C3%A9-d-un-participant-dans-un-groupe_MistralVibe.md
[src-RA-319]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L319
[src-L46b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2046b%20Cl%C3%B4ture%20groupe%20inactif.md
[src-M46b]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-46b-constater-l-inactivit%C3%A9-d-un-groupe_MistralVibe.md
[src-RA-325]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L325
[src-L47]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2047%20Contr%C3%B4le%20conformit%C3%A9%20contenu.md
[src-M47]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-47-contr%C3%B4ler-la-conformit%C3%A9-d-une-proposition-avant-sa-soumission_MistralVibe.md
[src-BA-40-47]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/KR%20Analyse.md?plain=1#L40-L47
[src-RA-41-48]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L41-L48
[src-RA-101-109]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L101-L109
[src-RA-426]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L426
[src-R01a-80]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-01a-fonder-une-communaut%C3%A9-%C3%A0-partir-de-rien.md?plain=1#L80
[src-RP-530-544]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L530-L544
[src-RP-641]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L641
[src-RG-138]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L138
[src-RP-618-623]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L618-L623
[src-RA-73-77]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L73-L77
[src-RP-705]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L705
[src-L30a-38-40]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2030a%20Prioriser%20Probl%C3%A8me.md?plain=1#L38-L40
[src-RA-470-484]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L470-L484
[src-RP-44]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L44
[src-RP-21]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L21
[src-RA-45]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L45
[src-L01a-13]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2001a%20Fonder%20communaut%C3%A9%20%C3%A0%20partir%20de%20rien.md?plain=1#L13
[src-L01b-13]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2001b%20Fonder%20communaut%C3%A9%20%C3%A0%20partir%20communaut%C3%A9%20existante.md?plain=1#L13
[src-L03b-13]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2003b%20Admettre%20un%20candidat%20en%20mode%20robuste.md?plain=1#L13
[src-L04a-13]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2004a%20R%C3%A9inscription%20en%20mode%20l%C3%A9ger.md?plain=1#L13
[src-L04b-13]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2004b%20R%C3%A9inscription%20en%20mode%20robuste.md?plain=1#L13
[src-L38a-12]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2038a%20Quitter%20communaut%C3%A9.md?plain=1#L12
[src-L40-12]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2040%20Suspendre%20r%C3%A9tablir%20droits%20membre.md?plain=1#L12
[src-L42-12]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2042%20Centres%20d%27int%C3%A9r%C3%AAt.md?plain=1#L12
[src-L46a-10]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2046a%20Eviction%20groupe%20membre%20inactif.md?plain=1#L10
[src-LG-21]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L21
[src-RG-21]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L21
[src-M03b-1-29]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-03b-admettre-un-candidat-en-mode-robuste_MistralVibe.md?plain=1#L1-L29
[src-L46b-1-3]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2046b%20Cl%C3%B4ture%20groupe%20inactif.md?plain=1#L1-L3
[src-L47-1-3]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2047%20Contr%C3%B4le%20conformit%C3%A9%20contenu.md?plain=1#L1-L3
[src-RP-551-567]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L551-L567
[src-RP-577-584]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L577-L584
[src-RP-528-539]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L528-L539
