# Contrôles reproductibles et limites

[Sommaire](README.md) · [Inventaire](01-fichiers-et-scenarios.md) · [Décisions à prendre](03-identites-et-decisions.md#selection)

## Corpus figé

Les relevés portent sur le dépôt [SergioArbarviro/NotesPubliques-amendedSergio](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio). Les liens de l’audit citent les révisions pour rester utilisables après d’autres déplacements. Les heures du 18 décembre sont celles de Paris.

| Repère | Utilisation |
| --- | --- |
| [083c670 · 16 décembre](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/commit/083c670f58e099657f62cf8af7f736b985586f56) | Cible de l’audit initial, avant réorganisation |
| [3ec388f · 18 décembre à 12 h 10](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/commit/3ec388f69376a20abf3a65f9e199d71c33f08f17) | Point de suivi inclus dans la [première PR](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/pull/3) |
| [d8a3369 · 18 décembre à 18 h 46](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/commit/d8a3369938e599ba3705a65ec5b21df0e143039c) | Dernière révision de l’audit du 18 décembre |
| [3641ec5 · 18 décembre à 23 h 53](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/commit/3641ec5281d7e12929519b99ffc688e68ee26dc1) | Révision de `master` examinée le 19 décembre |
| [b30011c · premier rapport](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/tree/b30011ca6a686d1597f30537ee8531ed31ea60fb/audits/2026-12-16) | Provenance des identifiants de constats et des tests T01 à T55. Ce rapport intégré à `master` reste exclu des spécifications. |

Les contrôles suivants lisent les objets Git sans changer de branche. Ils supposent un clone contenant les quatre révisions des spécifications et la PR nº 3 intégrée. Pour les trois blocs Python, lancer chaque bloc dans le clone avec Python 3 et les assertions actives. Le premier emploie PyYAML, version 6.0.3 lors du contrôle. Les deux autres emploient seulement la bibliothèque standard.

```bash
git rev-list --count 083c670..3641ec5
git rev-list --count 3ec388f..3641ec5
git rev-list --count d8a3369..3641ec5
git -c core.quotepath=false diff --find-renames=100% --name-status d8a3369 3641ec5 -- :/
git -c core.quotepath=false ls-tree -r --name-only 3641ec5 -- :/
```

**Résultat.** 50 commits depuis le 16, 21 depuis le point intermédiaire et 8 depuis la dernière version auditée. Ce dernier écart comprend six commits sur les spécifications, un commit documentaire et sa fusion. Au total, le différentiel contient quatre fichiers consolidés changés et huit documents d’audit ajoutés. L’inventaire par chemin relatif exclut les suppressions de notes sans rapport avec le projet. Un ajout dans le consolidé peut être une copie exacte de KR.

## Inventaire, métadonnées et renvois

Les assertions vérifient le constat à date, y compris les défauts observés. Lors d’une future correction, actualiser la cible et justifier toute nouvelle valeur attendue. La lecture YAML vérifie la syntaxe des en-têtes, sans prétendre à une validation complète du schéma métier. Le rapprochement des identifiants du dossier de travail accepte uniquement les en-têtes délimités et y lit le champ brut même lorsqu’une autre ligne pose problème.

```python
from collections import Counter, defaultdict
from pathlib import PurePosixPath as Path
import re
import subprocess
import yaml

racine = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()

def git(*args):
    return subprocess.check_output(["git", "-C", racine, *args]).decode("utf-8")

base = "083c670f58e099657f62cf8af7f736b985586f56"
suivi = "3ec388f69376a20abf3a65f9e199d71c33f08f17"
precedente = "d8a3369938e599ba3705a65ec5b21df0e143039c"
cible = "3641ec5281d7e12929519b99ffc688e68ee26dc1"
dev = "Consolidé - à utiliser pour dev"
atelier = "Travail - ne pas utiliser"

def arbre(rev):
    objets = {}
    for ligne in git("ls-tree", "-r", "-z", rev).split("\0"):
        if ligne:
            meta, chemin = ligne.split("\t", 1)
            objets[chemin] = meta.split()[2]
    return objets

def sous(arborescence, dossier):
    prefixe = dossier + "/"
    return {p[len(prefixe):]: b for p, b in arborescence.items() if p.startswith(prefixe)}

def lire(rev, chemin):
    return git("show", rev + ":" + chemin)

avant, apres = arbre(base), arbre(cible)
for ancien, nouveau, attendu in [
    ("kunereti", atelier, (135, 2, 7, 0)),
    ("reteKuneAgi", dev, (9, 2, 26, 0)),
]:
    a, b = sous(avant, ancien), sous(apres, nouveau)
    commun = a.keys() & b.keys()
    bilan = (sum(a[p] == b[p] for p in commun), sum(a[p] != b[p] for p in commun),
             len(b.keys() - a.keys()), len(a.keys() - b.keys()))
    assert bilan == attendu
    print(nouveau, "identiques, modifiés, ajoutés, retirés", bilan)

# Le diff global inclut aussi le premier rapport, intégré par la PR nº 3.
inter = arbre(precedente)
modifies = {p for p in apres.keys() & inter.keys() if apres[p] != inter[p]}
ajouts = apres.keys() - inter.keys()
assert not (inter.keys() - apres.keys())
assert sous(inter, atelier) == sous(apres, atelier)
assert sous(apres, "audits/2026-12-16") == sous(arbre("b30011ca6a686d1597f30537ee8531ed31ea60fb"), "audits/2026-12-16")
assert len(sous(apres, "audits/2026-12-16")) == 8

def fiche(numero):
    nom, = [p for p in apres if p.startswith(dev + "/rka-scénario-" + numero + "-")]
    return nom

assert modifies == {dev + "/rKA Analyse.md", fiche("22")}
assert len(ajouts) == 10 and {fiche("23"), fiche("44")} <= ajouts
assert all(p.startswith("audits/2026-12-16/") for p in ajouts - {fiche("23"), fiche("44")})
print("Spécifications modifiées", *sorted(modifies), sep="\n")
print("Nouvelles fiches", fiche("23"), fiche("44"), sep="\n")

def ecarts(chemin):
    a, b = [lire(h, chemin).splitlines() for h in (precedente, cible)]
    assert len(a) == len(b)
    return [i for i, (x, y) in enumerate(zip(a, b), 1) if x != y]

assert ecarts(fiche("22")) == [21, 34]
assert ecarts(dev + "/rKA Analyse.md") == [292, 293, 298, 322]
assert "ancêtre commun" in lire(precedente, dev + "/rKA Analyse.md").splitlines()[297]
assert "ancêtre commun" not in lire(cible, dev + "/rKA Analyse.md").splitlines()[297]
assert "tout son historique" in lire(cible, fiche("22")).splitlines()[51]
assert "partir d'une copie" in lire(cible, fiche("44")).splitlines()[54]

def catalogue(rev, dossier):
    texte = lire(rev, dossier + "/rKA Analyse.md")
    ids = [f"{int(n):02d}{suffixe}" for n, suffixe in
           re.findall(r"^### (\d+)([abc]?)\.", texte, re.M)]
    assert len(set(ids)) == len(ids) == 45
    return set(ids)

def fiches(rev, dossier):
    ids = {}
    for p, empreinte in sous(arbre(rev), dossier).items():
        m = re.match(r"^(KR Scénario |rka-scénario-)(\d\d[abc]?)[ -]", p)
        if not m:
            continue
        assert m[2] not in ids
        ids[m[2]] = "KR" if m[1].startswith("KR") else "rKA"
        if ids[m[2]] == "KR":
            assert avant["kunereti/Analyse/" + p] == empreinte
    return ids

annonces = catalogue(cible, dev)
assert catalogue(base, "reteKuneAgi") == catalogue(suivi, dev) == catalogue(precedente, dev) == annonces
for rev, dossier, nb in [(base, "reteKuneAgi", 8), (suivi, dev, 27), (precedente, dev, 31), (cible, dev, 33)]:
    ids = fiches(rev, dossier)
    assert len(ids) == nb and set(ids) <= annonces
    print(rev[:7], nb, "fiches", dict(Counter(ids.values())))
absentes = sorted(annonces - set(ids))
assert absentes == "27a 27b 28 29 30a 30b 31 45 46a 46b 47 52".split()
print("Sans fiche consolidée", absentes)
for n in absentes:
    noms = sous(apres, atelier + "/Analyse")
    assert sum(p.startswith(("rKA Scénario " + n + " ", "rka-scénario-" + n + "-"))
               for p in noms) == 2

def entete(texte):
    return re.match(r"\A---\r?\n(.*?)^---[ \t]*\r?$", texte, re.S | re.M)

actifs = sous(apres, dev)
noms = Counter(Path(p).stem for p in actifs)
uids = defaultdict(list)
liens = Counter()
statuts = Counter()
for p in actifs:
    texte = lire(cible, dev + "/" + p)
    if p == "Readme.md":
        continue
    bloc = entete(texte)
    assert bloc, p
    meta = yaml.safe_load(bloc[1])
    uids[meta["uid"]].append(p)
    statuts[meta["statut"]] += 1
    liens.update(re.findall(r"\[\[([^\[\]\n#|]+)(?:[|#][^\]\n]+)?\]\]", texte))
assert len(actifs) == 37 and len(uids) == 36 and sum(map(len, uids.values())) == 36
sans = {k: v for k, v in liens.items() if not noms[k]}
assert sum(liens.values()) == 60 and sum(sans.values()) == 24 and len(sans) == 15
print("En-têtes", dict(statuts), "liens sans cible", sum(sans.values()), "sur", sum(liens.values()))

partages = defaultdict(list)
for p, objet in apres.items():
    if not p.startswith(atelier + "/"):
        continue
    bloc = entete(lire(cible, p))
    uid = re.search(r"^uid: *(\S+)", bloc[1], re.M) if bloc else None
    if uid and uid[1] in uids:
        partages[uid[1]].append(objet)
divergents = sum(any(b != actifs[uids[u][0]] for b in objets)
                 for u, objets in partages.items())
assert (len(partages), divergents) == (34, 24)
print("UID retrouvés dans les deux dossiers", len(partages), "dont textes différents", divergents)

analyse = lire(cible, dev + "/rKA Analyse.md")
rubriques = re.findall(r"^- \*\*Fiche.*$", analyse, re.M)
assert len(rubriques) == 45 and sum("[[" in l for l in rubriques) == 10
print("Rubriques Fiche, avec lien double crochet", len(rubriques), 10)
presentation = lire(cible, dev + "/présentation_reteKuneAgi.md").splitlines()
exemple = yaml.safe_load("\n".join(presentation[552:566]))
assert isinstance(exemple["ideas"], str)
print("Type de ideas", type(exemple["ideas"]).__name__)
try:
    yaml.safe_load("\n".join(presentation[577:583]))
except yaml.YAMLError as e:
    assert e.problem_mark.line + 578 == 581
    print("Exemple de processus non lisible, ligne", 578 + e.problem_mark.line)
else:
    raise AssertionError("L’exemple a changé, vérifier le constat.")
```

| Mesure obtenue | Résultat |
| --- | --- |
| Fiches dans le dossier rKA puis dans le consolidé | 8 → 27 → 31 → 33 sur 45 |
| Renvois doubles crochets dans les 36 documents | 60 occurrences, dont 24 absentes du dossier pour 15 noms |
| Identifiants dans le consolidé | 36 distincts. Parmi eux 34 reviennent dans le travail préparatoire, dont 24 avec au moins un contenu différent. |
| Exemple d’amendement dans [Présentation, l. 553–566][src-NCP-553-566] | `ideas` est lu comme une chaîne. Écrire une vraie liste YAML si le champ est conservé. |
| Exemple de procédure dans [Présentation, l. 578–583][src-NCP-578-583] | Erreur de syntaxe signalée à la ligne 581. Corriger les échappements dans les blocs de code et vérifier le type des champs. |

<a id="nouveaux"></a>

## Vérifications ajoutées pour 23 et 44

Ces fonctions testent des **propositions de règles** et leurs limites sur des entrées fictives. Pour 23, elles comparent l’effet d’inverser les sources et simulent le déplacement individuel d’un jeton. Pour 44, elles vérifient la convention inclusive sans quorum additionnel, l’exclusion de la personne visée du vote, la fin de validité et une attribution de place par rang. La charte doit encore trancher ces choix.

```python
# Modèles de décision proposés pour tester les limites des scénarios 23 et 44.
from fractions import Fraction
from itertools import permutations

# 23. Comparer les sources sans privilégier celle ouverte en premier.
def section(a, b, origine=None):
    if a == b:
        return ("commune", a)
    if a is None or b is None:
        return ("appariement à examiner", None)
    if origine is None:
        return ("sans origine", None)
    return ("avec origine", origine)

assert section("A", "A") == ("commune", "A")
assert section("A", None) == ("appariement à examiner", None)
assert section("A", "B", "X") == ("avec origine", "X")
assert section("B", "A", "X") == ("avec origine", "X")
ordre = list(permutations(("A", "B")))
assert {section(*p) for p in ordre} == {("sans origine", None)}
assert {p[0] for p in ordre} == {"A", "B"}
print("Sans suffrage ni origine, la règle proposée laisse les deux ordres en attente.")

# Un identifiant de membre et un numéro de jeton forment une paire.
a = {(m, 1) for m in range(1, 13)}
b = {(m, 2) for m in range(10, 19)}
membres = {m for m, numero in a | b}
assert len(a | b) == 21 and len(membres) == 18
assert 5 * len(membres) < 100 < 5 * len(a | b)
print("Avant toute décision de transfert", len(a | b), "jetons pour", len(membres), "personnes")
registre = {**dict.fromkeys(a, "A"), **dict.fromkeys(b, "B")}
assert "C" not in registre.values()
for _ in range(2):  # répéter la même demande
    if registre[(10, 1)] == "A":
        registre[(10, 1)] = "C"
assert len(registre) == 21 and registre[(10, 2)] == "B"
assert list(registre.values()).count("C") == 1

# 44. Hypothèse inclusive, sans quorum de participation supplémentaire.
def decision(oui, non):
    exprimes = oui + non
    if exprimes == 0:
        return "sans décision"
    return "adopté" if 3 * oui >= 2 * exprimes else "rejeté"

assert decision(0, 0) == "sans décision"
assert decision(1, 0) == decision(2, 1) == "adopté"
assert decision(1, 1) == decision(1, 2) == "rejeté"
cas = 0
for n in range(3, 13):  # groupe de 3 à 12, une personne écartée du vote
    for oui in range(n):
        for non in range(n - oui):
            exprimes = oui + non
            if exprimes:
                attendu = Fraction(oui, exprimes) >= Fraction(2, 3)
                assert (decision(oui, non) == "adopté") == attendu
            else:
                assert decision(oui, non) == "sans décision"
            cas += 1
print("Exclusion, répartitions par taille de groupe contrôlées", cas)

def voix_exclusion(participants, cible, suspendus, bulletins):
    electeurs = set(participants) - {cible} - set(suspendus)
    return [v for qui, v in bulletins.items() if qui in electeurs]

voix = voix_exclusion("ABCD", "A", "D", {"A": "non", "B": "oui", "D": "non"})
assert voix == ["oui"]
assert decision(voix.count("oui"), voix.count("non")) == "adopté"

# Admettre au plus une personne sur la dernière place, selon le rang publié.
def admissions(demandes, inscrits, plafond):
    retenus = set(inscrits)
    for rang, identifiant in sorted(demandes):
        if len(retenus) < plafond:
            retenus.add(identifiant)
    return retenus

anciens = set(range(11))
for demandes in permutations([(2, 12), (1, 11)]):
    admis = admissions(demandes, anciens, 12)
    assert admis == anciens | {11}
    assert admissions(demandes, admis, 12) == admis
def bloquee(decision, demande, instant):
    groupe, personne, objet, debut, duree = decision
    return (groupe, personne, objet) == demande and debut <= instant < debut + duree

refus = ("G1", "C", "entree", 70, 30)
requete = ("G1", "C", "entree")
assert [bloquee(refus, requete, t) for t in (99, 100, 101)] == [True, False, False]
assert not bloquee(refus, ("G2", "C", "entree"), 99)
assert not bloquee(refus, ("G1", "B", "entree"), 99)
print("Dernière place, les deux ordres donnent le même groupe de douze.")
```

| Contrôle | Résultat observé |
| --- | --- |
| Deux problèmes indépendants, aucune réponse | Le choix du premier dépôt dépend de l’ordre. Le maintien en attente proposé donne le même résultat dans les deux sens. |
| 12 jetons et 9 jetons, trois personnes en commun | 21 jetons, 18 personnes. Le déplacement répété d’un même jeton ne donne qu’un soutien à la destination. |
| Exclusion à deux tiers | 360 répartitions vérifiées, de 3 à 12 participants, une personne écartée. Chaque cas est une taille de groupe et un couple de nombres de oui et de non. Les abstentions se déduisent de l’effectif. |
| Électorat et relecture | La voix de la personne visée et celle du membre suspendu sont ignorées. La borne d’expiration autorise la demande à l’instant exact retenu. |
| Deux demandes, une place | Avec un rang commun, les deux ordres de réception donnent les mêmes douze participants, y compris après répétition. |

<a id="calculs"></a>

## Calculs de seuils et cas limites

La première valeur de `selection` modélise les conditions de l’analyse pour une action seule en tête. La seconde indique si les **trois valeurs numériques** du glossaire sont atteintes. On ne déduit pas de cette seconde valeur que le glossaire décide en faveur d’une action classée deuxième. Les avis utilisent `+` pour favorable, `-` pour défavorable et `0` pour absence de réponse. Dans les deux exemples de capacité, les appareils lisent le même état avant les deux dépôts.

Pour l’annuaire, chaque numéro de case forme un cycle parcourant tous les membres. Une insertion coupe un arc dans chaque cycle, avec des origines et destinations distinctes. Un départ retire la même lettre des deux cycles. Chaque arc est orienté vers le contact aval. À chaque étape, le modèle conserve exactement deux entrées et deux sorties par personne, mais les contacts peuvent se répéter. Il s’agit d’une famille de contre-exemples à la conservation des voisins distincts, sans modélisation du réseau ou des délais.

```python
from itertools import product

# 31. Juge-t-on exactement 20 % de jetons suffisants ?
# Une action seule en tête. Quorum et mention atteints. Éviter les flottants.
def selection(n, jetons, jugements, mention, premiere):
    commun = 5 * jugements >= n and mention >= 4  # Bien vaut 4
    return (commun and premiere and 5 * jetons >= n, commun and 5 * jetons > n)

assert selection(100, 19, 21, 5, True) == (False, False)
assert selection(100, 20, 20, 4, True) == (True, False)
assert selection(100, 21, 19, 5, True) == (False, False)
assert selection(100, 21, 20, 4, True) == (True, True)
assert selection(100, 21, 21, 3, True) == (False, False)
assert selection(100, 21, 21, 4, False) == (False, True)

def minima(n):
    return (n + 4) // 5, n // 5 + 1

for n in [5, 6, 10, 30, 99, 100, 101]:
    print(n, "membres, jetons nécessaires (analyse, glossaire)", minima(n))
assert [n for n in range(1, 101) if minima(n)[0] != minima(n)[1]] == list(range(5, 101, 5))

# 20. Deux bulletins complets. Échelle croissante de 0 à 6.
# Ces deux lectures illustrent le choix à documenter.
a, b = (2, 6), (3, 4)
assert a[0] < b[0] and a[1] > b[1]
print("Médiane basse, B devant A. Médiane haute, A devant B.")

# 03b et 41. Comparer les règles à échéance. 0 signifie sans avis.
def avis(votes):
    pour, contre = votes.count("+"), votes.count("-")
    return pour > contre, contre <= pour  # 03b et 41 à échéance

for v in ["000", "+-0", "+00", "-00", "++-", "--+"]:
    print(v, "admission, modération", avis(v))
assert avis("000") == avis("+-0") == (False, True)
assert avis("+00") == (True, True) and avis("-00") == (False, False)
assert 6 < 7 and 6 + 2 > 7  # deux dépôts concurrents sur la dernière place
assert 4 < 5 and 4 + 2 > 5  # deux promotions concurrentes sur liste d’attente

# 03c et 38b. Deux cycles orientés, un par numéro de case.
# Dans chaque cycle, les lettres se suivent et la dernière renvoie à la première.
def aval(cycle):
    return dict(zip(cycle, cycle[1:] + cycle[:1]))

def sans_doublon(x, y):
    a, b = aval(x), aval(y)
    return all(a[u] != b[u] for u in a)

def inserer(x, y, nouveau):
    # Couper deux arcs dont les origines et les destinations sont distinctes.
    for i, j in product(range(len(x)), range(len(y))):
        if x[i-1] != y[j-1] and x[i] != y[j]:
            yield x[:i] + nouveau + x[i:], y[:j] + nouveau + y[j:]

def voisins(x, y, u):
    return aval(x)[u] + aval(y)[u]

depart = ("ABC", "ACB")
quatre = set(inserer(*depart, "D"))
cinq = {g for paire in quatre for g in inserer(*paire, "E")}
assert len(cinq) == 24 and all(sans_doublon(*paire) for paire in cinq)
# Un départ raccorde dans chaque cycle le prédécesseur au successeur.
def sortir(paire, membre):
    return tuple(c.replace(membre, "") for c in paire)

essais = [sortir(paire, membre) for paire in cinq for membre in "ABCDE"]
assert len(essais) == 120 and sum(not sans_doublon(*p) for p in essais) == 48
print("Configurations, retraits simulés, retraits avec doublon",
      len(cinq), len(essais), sum(not sans_doublon(*p) for p in essais))
exemple = next(g for g in cinq if all(voisins(*g,u) == v for u,v in
               dict(A="EC", B="CD", C="AE", D="BA", E="DB").items()))
assert voisins(*sortir(exemple, "A"), "C") == "EE"
assert sans_doublon("BEDC", "BCDE")
assert {u: voisins("BEDC", "BCDE", u) for u in "BCDE"} == dict(B="EC", C="BD", D="CE", E="DB")
```

| Cas testé | Résultat du calcul |
| --- | --- |
| Seuil de 20 % | L’égalité change le minimum de jetons pour les 20 multiples de cinq entre 1 et 100. À 100 membres, les minima sont 20 et 21. |
| Deux mentions par candidat | La convention basse donne B devant A, la haute A devant B. |
| Trois avis absents ou un pour et un contre | Pas de majorité favorable en 03b. Publication en 41 à échéance selon sa règle explicite. |
| Capacités concurrentes | Les deux actes passent séparément le contrôle local. Ensemble, ils donnent huit dépôts ou six groupes. |
| Annuaire | 24 configurations à cinq membres, 120 retraits simulés, 48 avec doublon. Le graphe de remplacement du [chapitre 03](03-identites-et-decisions.md#annuaire) conserve deux cycles complets. |

## Ce qui reste à tester sur une réalisation

La [matrice des 45 scénarios](01-fichiers-et-scenarios.md#matrice) décrit des essais proposés. Les trois programmes reproduisent des lectures de règles et des comptages. Ils ne mesurent ni la probabilité d’un incident, ni le comportement d’un service en fonctionnement. Aucune candidature, aucun vote réel et aucun échange de données personnelles n’ont été réalisés.

Pour une première séance, confier à deux lecteurs les mêmes données fictives dans des ordres différents. Leur demander séparément le gagnant, le solde de chaque jeton, la liste des lecteurs et la version finale après rapprochement. Pour tout désaccord, consigner la révision, la règle retenue et l’exemple qui départage les interprétations avant d’automatiser le contrôle.

[src-NCP-553-566]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L553-L566
[src-NCP-578-583]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/pr%C3%A9sentation_reteKuneAgi.md?plain=1#L578-L583
