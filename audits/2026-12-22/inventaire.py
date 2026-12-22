"""Inventaire en lecture seule du dossier consolidé. Python 3, PyYAML et Git."""

import re
import subprocess
from collections import Counter
from pathlib import Path

import yaml


RACINE = Path(__file__).resolve().parents[2]
DOSSIER = "Consolidé - à utiliser pour dev"
AVANT = "3641ec5281d7e12929519b99ffc688e68ee26dc1"
APRES = "2e09c7633918a1cfa026f7e8532349eecc970d92"
FICHE = re.compile(r"^(KR Scénario |rka-scénario-)(\d{2}[abc]?)(?: |–|-)")
TITRE = re.compile(r"^### (\d+)([abc]?)\. ", re.M)
LIEN = re.compile(r"\[\[([^\[\]\n]+)\]\]")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=RACINE, encoding="utf-8")


def documents(revision):
    noms = git("ls-tree", "-r", "--name-only", "-z", revision, "--", DOSSIER).split("\0")
    return {Path(nom).stem: git("show", f"{revision}:{nom}") for nom in noms if nom}


def inventorier(revision):
    fichiers = git("ls-tree", "-r", "--name-only", "-z", revision).split("\0")
    print("Racine", dict(Counter(f.split("/")[0] for f in fichiers if f)))
    docs = documents(revision)
    analyse = docs["rKA Analyse"]
    ids = [f"{int(n):02d}{suffixe}" for n, suffixe in TITRE.findall(analyse)]
    fiches = {}
    types = Counter()
    for nom, texte in docs.items():
        match = FICHE.match(nom)
        if match:
            numero = match[2]
            assert numero not in fiches, ("Doublon", numero)
            fiches[numero] = nom
            types["KR" if match[1].startswith("KR") else "rKA"] += 1
            for rubrique in ("Résumé", "Acteurs", "Prérequis", "Étapes", "Diagramme"):
                assert "## " + rubrique in texte, (numero, rubrique)
            assert texte.count("```mermaid") == 1
            sequence = re.search(r"```mermaid\n(sequenceDiagram.+?)\n```", texte, re.S)
            assert sequence, numero
            acteurs = re.findall(r"^\s*participant (\w+)", sequence[1], re.M)
            messages = re.findall(r"^\s*(\w+)-+>+[+-]?(\w+)\s*:", sequence[1], re.M)
            assert len(acteurs) == len(set(acteurs)), numero
            assert {a for paire in messages for a in paire} == set(acteurs), numero
    assert len(set(ids)) == len(ids) and set(fiches) <= set(ids)
    print(revision[:7], len(docs), "fichiers,", len(ids), "scénarios,", dict(types))
    print("Sans fiche", sorted(set(ids) - set(fiches)))
    entetes = {nom: yaml.safe_load(texte.split("---\n", 2)[1])
               for nom, texte in docs.items() if texte.startswith("---\n")}
    assert set(docs) - set(entetes) == {"Readme"}
    uids = [h["uid"] for h in entetes.values()]
    assert all(uids) and len(set(uids)) == len(uids)
    print(len(entetes), "en-têtes et UID distincts, (statut, métadonnées vérifiées)",
          dict(Counter((h["statut"], h["metadata_verifiees"]) for h in entetes.values())))
    atypiques = [nom for nom, h in entetes.items()
                 if not re.fullmatch(r"[0-7][0-9A-HJKMNP-TV-Z]{25}", h["uid"], re.I)]
    print("Hors format ULID si exigé", sorted(atypiques))
    cibles = [lien.split("|")[0].split("#")[0]
              for texte in docs.values() for lien in LIEN.findall(texte)]
    absents = Counter(cible for cible in cibles if cible not in docs)
    print("Liens doubles crochets", len(cibles), "dont sans cible",
          sum(absents.values()), "vers", len(absents), "noms distincts")
    lignes = [l for l in analyse.splitlines() if "**Fiche**" in l]
    print("Lignes Fiche", len(lignes), "dont avec lien", sum("[[" in l for l in lignes))
    return docs, fiches, absents


def exemples(presentation):
    print("Renvois échappés aux croquis", presentation.count(r"!\[\[réflexions/"))
    exemple, processus = re.findall(r"```yaml\n(.*?)```", presentation, re.S)
    entete = yaml.safe_load(exemple.split("---\n")[1])
    print("Amendement", type(entete["ideas"]).__name__, list(entete["targets"][0]),
          entete["workflows"]["amendment"])
    try:
        yaml.safe_load(processus)
    except yaml.YAMLError as exc:
        ligne = presentation[:presentation.index(processus)].count("\n") + 1
        print("Processus", type(exc).__name__, "ligne", ligne + exc.problem_mark.line)
    else:
        print("Processus lisible")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Exécuter sans -O pour conserver les contrôles.")
    base, anciennes, _ = inventorier(AVANT)
    docs, fiches, absents = inventorier(APRES)
    print("Nouvelles fiches", sorted(fiches.keys() - anciennes.keys()))
    print("Modifiés", sorted(nom for nom in docs.keys() & base.keys()
                             if docs[nom] != base[nom]))
    print("Supprimés", sorted(base.keys() - docs.keys()))
    print("Renvois non résolus", dict(sorted(absents.items())))
    print("Révisions", git("rev-list", "--count", f"{AVANT}..{APRES}").strip())
    print(git("diff", "--shortstat", AVANT, APRES).strip())
    exemples(docs["présentation_reteKuneAgi"])
