# reteKuneAgi · Mise à jour de l’audit au 19 décembre 2026

**Version relue** · [`master` à 23 h 53 le 18 décembre, `3641ec5`](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/tree/3641ec5281d7e12929519b99ffc688e68ee26dc1) · [Changements depuis `d8a3369`](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/compare/d8a3369938e599ba3705a65ec5b21df0e143039c...3641ec5281d7e12929519b99ffc688e68ee26dc1) · [Audit initial intégré](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/tree/3641ec5281d7e12929519b99ffc688e68ee26dc1/audits/2026-12-16)

**33 des 45 scénarios disposent désormais d’une fiche consolidée.** Deux fiches précisent comment réunir des problèmes et comment décider de la composition d’un groupe. Pour la prochaine relecture, je recommande de commencer par deux cas concrets. Quel texte conserver lorsque deux groupes n’ont pas d’original commun et que personne ne vote ? Une seule voix exprimée peut-elle exclure un membre d’un groupe de douze ?

[Lire la relecture détaillée des scénarios 23 et 44](06-fusion-et-admission.md) · [Consulter les 45 parcours](01-fichiers-et-scenarios.md#matrice) · [Reproduire les nouveaux calculs](05-controles.md#nouveaux)

## Changements depuis le rapport du 18

| Fichier | Apport vérifié | Décision restante |
| --- | --- | --- |
| [Analyse](01-fichiers-et-scenarios.md) | La fusion de deux problèmes n’exige plus qu’ils aient un ancêtre commun. Le renvoi de 46b vers 22 a été actualisé. | Identifier les sections correspondantes et le texte de référence, ou signaler explicitement son absence. |
| [22 · Duplication](06-fusion-et-admission.md#copie) | Le résumé de Fatou a été revu. Les étapes de copie de l’historique sont inchangées. | Une personne en attente, refusée ou exclue peut-elle remettre les fils du groupe à de nouveaux lecteurs ? |
| [23 · Fusion de problèmes](06-fusion-et-admission.md#fusion) | Un nouveau groupe conserve les provenances et vote les divergences au premier cycle. | La présentation fait voter les groupes d’origine. La nouvelle fiche fait voter le groupe de fusion. Distinguer une synthèse indépendante d’une fusion approuvée. |
| [44 · Admission et exclusion](06-fusion-et-admission.md#admission) | Le texte précise qui vote, le droit de réponse, le délai de validité et le remplacement par la file d’attente. | Fixer le minimum de participation, le cas sans suffrage, le recrutement avant quorum et le traitement d’une candidature sans note. |

Les huit autres fichiers apparus dans le dépôt sont ceux de la [PR nº 3](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/pull/3), intégrés à l’identique. Le dossier de travail préparatoire n’a pas changé depuis le relevé précédent.

## Trois cas à rejouer en premier

1. **Fusion sans original.** Alice parle de pluie, Fatou de places pour vélos cargos. Si les deux sections sont indépendantes et qu’aucun vote n’est reçu, conserver le « texte d’origine » est indéterminé. Inverser les entrées ne doit pas changer le résultat. Garder la section en attente tant qu’aucun texte n’a été choisi.
2. **Fusion et jetons.** Douze jetons sur un problème, neuf sur l’autre, trois porteurs communs. Cela représente 21 jetons mais 18 personnes. Sur 100 membres, ce choix de comptage suffit à déplacer le résultat de part et d’autre du seuil de priorité de 20 %. [Proposition](06-fusion-et-admission.md#jetons) · Garder les affectations d’origine et laisser chacun déplacer ses jetons.
3. **Exclusion et abstentions.** Sur douze participants, la personne visée ne vote pas. Si dix autres s’abstiennent, un seul oui représente la totalité des suffrages exprimés. Cette voix suffit sous l’hypothèse des deux tiers sans minimum de participation. Choisir explicitement si cette conséquence est souhaitée et prévoir le cas de zéro suffrage.

## Avancement de la consolidation

| Indicateur | 16 déc. | 18 déc. à 12 h 10 | 18 déc. à 18 h 46 | 18 déc. à 23 h 53 |
| --- | ---: | ---: | ---: | ---: |
| Scénarios du catalogue | 45 | 45 | 45 | 45 |
| Fiches rKA dans le dossier dédié | 8 | 17 | 21 | 23 |
| Fiches KR reprises dans ce dossier | 0 | 10 | 10 | 10 |
| Total des fiches de ce dossier | **8** | **27** | **31** | **33** |
| Scénarios sans fiche dans ce dossier | 37 | 18 | 14 | **12** |

Les douze parcours à consolider sont **27a, 27b, 28, 29, 30a, 30b, 31, 45, 46a, 46b, 47 et 52**. Ils ont chacun un résumé dans l’analyse et deux textes préparatoires. Le [guide du dossier consolidé](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/Readme.md) détermine les documents utilisables pour le développement. Une fiche absente du consolidé ne signifie donc pas que le sujet est ignoré.

## Points du 18 toujours d’actualité

| Parcours | Constat à reprendre au fil de la consolidation |
| --- | --- |
| [14a et 41 · Modération](02-groupes-et-scrutins.md#moderation) | Une copie reçue avant le refus peut contenir le texte en clair. Définir les droits dès le premier envoi. |
| [19 et 20 · Scrutin](02-groupes-et-scrutins.md#depouillement) | Fixer les résultats quand l’original gagne, qu’aucun bulletin n’est reçu ou que les candidats sont à égalité. |
| [30a à 31 · Sélection](03-identites-et-decisions.md#selection) | Pour 100 membres et 20 jetons, l’analyse inclut la borne et le glossaire l’exclut encore. |
| [04b et 27b · Reprise du compte](03-identites-et-decisions.md#reprise) | L’échange privé de vérification précède la création des nouvelles clés de membre. |
| [03c, 38b et 52 · Annuaire](03-identites-et-decisions.md#annuaire) | Le premier raccordement produit encore des doublons dans 48 des 120 retraits du modèle à cinq membres. |

Les [25 constats initiaux](04-suivi-du-16.md) restent répartis entre **16 avancées partielles et 9 questions ouvertes**. Les nouveaux textes font progresser G2 et G4 sans en résoudre toutes les sous-questions. Les 36 en-têtes YAML du consolidé sont lisibles. Le [contrôle de navigation](01-fichiers-et-scenarios.md#navigation) relève 24 renvois sur 60 sans cible dans ce dossier.

**Portée.** Ce bilan intermédiaire examine les spécifications pendant leur consolidation. Le projet reste au stade décrit par [Analyse, l. 38–39][src-NCA-38-39]. Les contrôles de fichiers et les calculs des [trois programmes](05-controles.md) ont été exécutés. Les essais sur les comportements d’une application restent proposés pour la recette.

[src-NCA-38-39]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/3641ec5281d7e12929519b99ffc688e68ee26dc1/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L38-L39
