"""Cas fictifs de l'audit du 22 décembre. Aucune implémentation rKA requise."""

import subprocess
from collections import Counter
from itertools import permutations, product
from pathlib import Path
from tempfile import TemporaryDirectory


def premier_unanime(vue):
    """Cas borné à des notes identiques par action, sans règle de départage."""
    assert vue and all(len(set(notes)) == 1 for notes in vue.values())
    meilleure = max(notes[0] for notes in vue.values())
    return {action for action, notes in vue.items() if notes[0] == meilleure}


def decisions():
    # 20 % exact, sans arrondi en virgule flottante.
    for n in (5, 6, 99, 100, 101):
        inclusif = next(j for j in range(n + 1) if 5 * j >= n)
        strict = next(j for j in range(n + 1) if 5 * j > n)
        print(n, "membres, minima inclusif et strict", inclusif, strict)
        assert strict - inclusif == int(n % 5 == 0)
    # 1 = À rejeter, 4 = Assez bien, 5 = Bien, 7 = Excellent.
    mentions = [4] * 10 + [5] * 10
    assert mentions[9] < 5 <= mentions[10]
    # Chaque liste est homogène. Le dépouillement ne demande aucun départage.
    notes = {"A": [7] * 19, "B": [5] * 20}
    quorum = {k: v for k, v in notes.items() if len(v) >= 20}
    assert premier_unanime(notes).isdisjoint(quorum)
    assert premier_unanime(quorum) == {"B"}
    print("Rang avant quorum, aucune action. Filtrage préalable, B.")
    # Deux copies du même état à 21 jetons, 20 avis par action et trois
    # cosignataires distincts de chaque côté. Leurs jugements locaux divergent.
    gauche = {"A": [5] * 20, "B": [4] * 20}
    droite = {"A": [4] * 20, "B": [5] * 20}
    for vue, attendu in ((gauche, "A"), (droite, "B")):
        assert premier_unanime(vue) == {attendu}
        assert len(vue[attendu]) >= 20 and vue[attendu][0] >= 5
    ensemble = {a: sorted(gauche[a] + droite[a]) for a in gauche}
    assert ensemble["A"] == ensemble["B"]
    signatures = (set(range(3)), set(range(3, 6)))
    assert all(len(s) == 3 for s in signatures) and not set.intersection(*signatures)

    # Un seul jeton libre, deux affectations indépendantes. Premier arrivé gagne.
    def appliquer(ordre):
        soldes = {}
        for jeton, probleme in ordre:
            if jeton not in soldes:
                soldes[jeton] = probleme
        return soldes

    allocations = ((7, "P"), (7, "Q"))
    assert {appliquer(p)[7] for p in permutations(allocations)} == {"P", "Q"}
    assert len(set(range(12)) | set(range(9, 18))) == 18 < 20 < 12 + 9
    print("Vues locales A et B. Jeton selon ordre P ou Q. Fusion 21 jetons, 18 membres.")


def groupes():
    compte = Counter()
    for votes in product("+-0", repeat=3):
        oui, non = votes.count("+"), votes.count("-")
        # + soutient l'admission, la publication ou le maintien.
        compte[oui > non, oui >= non] += 1
    assert compte == {(True, True): 10, (False, True): 7, (False, False): 10}
    print("27 profils, admission et maintien/publication", dict(compte))
    # Hypothèse explicite de majorité qualifiée inclusive, sans quorum.
    def majorite(oui, non):
        return oui + non > 0 and 3 * oui >= 2 * (oui + non)

    assert not majorite(0, 0) and majorite(1, 0) and majorite(2, 1)
    assert not majorite(2, 2)
    for taille in (3, 5, 12):
        print("Groupe", taille, "avec trois contrôleurs extérieurs, minimum", taille + 3)
    assert 5 - 3 < 3 <= 6 - 3
    for utilises, limite in ((4, 5), (11, 12), (6, 7)):
        assert utilises + 1 <= limite < utilises + 2
    # Une appréciation dans chaque sens, puis un calcul à T et 2T.
    for n in (3, 12):
        assert len(set(permutations(range(n), 2))) == n * (n - 1)
    valeurs = [(0, 1), (180, -1)]

    def note(jour):
        return sum(v * 2 ** (-(jour - date) / 180) for date, v in valeurs if date <= jour)

    assert (note(0), note(180), note(360)) == (1, -0.5, -0.25)
    print("Notes à J0, J180 et J360", [note(j) for j in (0, 180, 360)])


def arcs(cycle):
    return dict(zip(cycle, cycle[1:] + cycle[:1]))


def inserer(cycles, nouveau):
    x, y = cycles
    for i, j in product(range(len(x)), range(len(y))):
        if x[i - 1] != y[j - 1] and x[i] != y[j]:
            yield x[:i] + nouveau + x[i:], y[:j] + nouveau + y[j:]


def raccordements(cases, partant):
    # Chaque case est une permutation du même ensemble, sans boucle.
    membres = set(cases[0])
    for liens in cases:
        assert set(liens) == set(liens.values()) == membres
        assert all(i != j for i, j in liens.items())
    assert all(len({liens[m] for liens in cases}) == len(cases) for m in membres)
    amont = [next(m for m in liens if liens[m] == partant) for liens in cases]
    aval = [liens[partant] for liens in cases]
    autres = {(i, j) for liens in cases for i, j in liens.items()
              if partant not in (i, j)}
    # La première permutation est la substitution de 38b. Les autres sont
    # des hypothèses alternatives à degrés constants sans autre modification.
    return [all(i != j and (i, j) not in autres for i, j in zip(amont, ordre))
            for ordre in permutations(aval)]


def annuaire():
    quatre = set(inserer(("ABC", "ACB"), "D"))
    cinq = {g for paire in quatre for g in inserer(paire, "E")}
    assert len(cinq) == 24 and ("ABDEC", "EACDB") in cinq
    essais = [raccordements([arcs(x), arcs(y)], m)
              for x, y in cinq for m in "ABCDE"]
    echecs = sum(not r[0] for r in essais)
    impossibles = sum(not any(r) for r in essais)
    assert (len(essais), echecs, impossibles) == (120, 48, 48)
    assert raccordements([arcs("ABDEC"), arcs("EACDB")], "A") == [False, False]
    assert all(arcs("BEDC")[m] != arcs("BCDE")[m] for m in "BCDE")
    print("N=2, retraits, doublons, aucun raccordement local admissible",
          len(essais), echecs, impossibles)
    # Exemple à N=5, les cinq cycles sur sept sommets avancent de 1 à 5.
    cases = [{m: (m + k) % 7 for m in range(7)} for k in range(1, 6)]
    essais = raccordements(cases, 0)
    assert cases[0][6] == 0 and cases[0][0] == cases[1][6] == 1
    assert not essais[0] and sum(essais) == 1
    print("N=5, retrait de 0, permutations localement admissibles", sum(essais),
          "sur", len(essais))
    # Deux composantes séparées peuvent avoir le bon nombre de contacts.
    graphe = {m: set(trio) - {m} for trio in ("ABC", "DEF") for m in trio}
    atteints = {"A"}
    while True:
        avant = atteints.copy()
        atteints.update(*(graphe[m] for m in avant))
        if avant == atteints:
            break
    assert len(atteints) == 3 and all(len(v) == 2 for v in graphe.values())
    print("Deux triangles indépendants, membres atteints", len(atteints), "sur 6")


def historique():
    # Deux versions d'un texte fictif dans un dépôt jetable, sans réseau.
    with TemporaryDirectory() as dossier:
        def git(*args):
            return subprocess.check_output(
                ["git", "-c", "user.name=Essai", "-c", "user.email=essai@example.invalid",
                 "-c", "commit.gpgSign=false", "-c", "core.hooksPath=/dev/null", *args],
                cwd=dossier, encoding="utf-8").strip()

        git("init", "-q", "source")
        texte = Path(dossier, "source", "avis.txt")
        for version in ("BROUILLON FICTIF", "CONTENU RETIRE"):
            texte.write_text(version + "\n", encoding="utf-8")
            git("-C", "source", "add", "avis.txt")
            git("-C", "source", "commit", "-qm", "Nouvelle version")
        git("clone", "-q", "--no-local", "source", "copie")
        assert git("-C", "copie", "show", "HEAD:avis.txt") == "CONTENU RETIRE"
        assert git("-C", "copie", "show", "HEAD~1:avis.txt") == "BROUILLON FICTIF"
        print("Clone complet après retrait, première version toujours présente.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Exécuter sans -O pour conserver les contrôles.")
    decisions()
    groupes()
    annuaire()
    historique()
