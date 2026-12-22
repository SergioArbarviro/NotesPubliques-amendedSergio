# Audit de reteKuneAgi · 22 décembre 2026

**Avis — commencer un prototype sur données fictives. Différer les votes engageant des ressources réelles et la collecte de justificatifs d’identité.**

Avec 100 membres, 20 jetons sur un problème, 20 jugements « Bien » sur l’unique action et trois cosignataires disponibles, **deux équipes peuvent suivre les spécifications et prendre des décisions opposées**. La fiche 31 permet de clore le vote. Le glossaire exige un jeton de plus. Même une fois ce seuil harmonisé, deux forges qui n’ont pas reçu les mêmes jugements peuvent encore désigner des gagnants différents. [31, l. 51–53][src-31-51-53] · [Glossaire, l. 84–87][src-G-84-87] · [Calcul et cas de concurrence](01-decisions.md#v1)

**Périmètre.** Audit des spécifications sur [master à la révision 2e09c76](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/tree/2e09c7633918a1cfa026f7e8532349eecc970d92), datée du 21 décembre à 23 h 07. Les 48 fichiers du dossier consolidé ont été examinés. Le projet se déclare sans implémentation. Les vérifications portent sur les textes, des calculs reproductibles et une expérience Git indépendante. Elles ne mesurent ni le fonctionnement en production ni la conformité juridique d’un déploiement. [Guide, l. 1–4][src-R-1-4] · [Analyse, l. 38–39][src-A-38-39]

## Ce qui a progressé

**44 parcours sur 45 ont maintenant une fiche**, contre 33 lors de la relecture du 19 décembre. Le scénario 52, qui doit permettre de retrouver la communauté si toutes les forges disparaissent, reste décrit uniquement dans l’analyse. Parmi les [25 constats suivis depuis le 16](06-referentiel.md#suivi), 20 ont une réponse partielle et 5 restent ouverts. La couverture documentaire ne mesure pas la capacité à prendre une décision valide.

Trois acquis méritent de servir de base au prototype.

- **La priorité d’un problème et la qualité d’une solution sont distinctes.** Chaque membre peut retirer un jeton sans le réallouer et ne peut en placer qu’un par problème. Le vote sur une action est modifiable avant clôture. [30a, l. 56–61][src-30a-56-61] · [30b, l. 51–56][src-30b-51-56]
- **Le groupe peut reprendre un travail refusé.** Les durées et le mode de la prochaine itération sont choisis en même temps que la publication et réutilisés si le contrôle final échoue. [21, l. 52–62][src-21-52-62] · [47, l. 56–58][src-47-56-58]
- **La sélection exige désormais des cosignatures.** La fiche 31 en demande trois par défaut, contre deux pour intégrer des amendements. Une désélection sans équipe n’entraîne pas de deuxième restitution. [Glossaire, l. 83–90][src-G-83-90] · [31, l. 53–56][src-31-53-56]

## Les décisions prioritaires

| Situation vérifiée | Conséquence | Première décision à prendre |
| --- | --- | --- |
| [Seuil et classement](01-decisions.md#v1) · 20 jetons sur 100, ou meilleure action sous le quorum | Selon l’ordre des opérations, le vote reste ouvert ou se clôt. | Retenir une formule unique, définir la population, la médiane, le départage et le traitement des actions sous quorum. |
| [Deux clôtures possibles](01-decisions.md#v2) · deux forges, trois cosignataires distincts de chaque côté | Deux calculs locaux peuvent engager les mêmes jetons. Un gel sans troisième signature peut aussi durer indéfiniment. | Définir le dossier commun de clôture, le traitement des désaccords, les reçus, les recours et la reprise avant toute restitution. |
| [Perte des clés](02-identites.md#i4) · Bob n’a plus ni téléphone ni phrase de secours | Il doit échanger des messages signés avant la génération de ses nouvelles clés. | Créer un dossier de vérification à droits limités puis activer le remplacement après succès, sans nouvelle dotation. |
| [Confidentialité](03-groupes.md#g5) · un texte en attente est envoyé en clair puis refusé | Un clone complet effectué après le refus conserve la version initiale. La duplication peut aussi diffuser des discussions réservées. | Fixer les lecteurs avant le premier envoi, séparer les espaces de dépôt et définir la copie publique minimale. |
| [Composition et maintien des groupes](03-groupes.md#g2) · un oui et dix abstentions, ou un mois de travail uniquement en wiki | Une voix peut suffire pour exclure. Un contributeur régulier peut être déclaré inactif. | Décider du minimum de participation et des actes reconnus comme contributions. |
| [Annuaire et reprise](04-architecture.md#i6) · retrait dans un modèle à cinq membres et deux contacts | 48 des 120 retraits simulés produisent un doublon. Aucun de ces 48 cas ne se répare en permutant les seuls voisins concernés sans créer de boucle ou de doublon. | Vérifier les liens et la capacité de joindre tous les membres. Rédiger 52 et éprouver deux initiatives de reprise concurrentes. |

Les 48 cas sont un décompte sur un modèle fini. Ils ne donnent pas un taux de panne prévisionnel. Un second exemple reproduit le problème avec les cinq contacts par défaut.

## Ordre de travail recommandé

| Étape | Responsabilité suggérée | Preuve permettant de passer à la suite |
| --- | --- | --- |
| 1 · Arrêter les règles d’une séance | Collectif et rédacteurs | Une charte d’essai, des versions de référence et des résultats attendus aux seuils, en cas d’égalité et sans suffrage. |
| 2 · Éprouver le calcul et la reprise | Équipe de développement et deux lecteurs indépendants | Les deux lecteurs retrouvent les mêmes résultats, droits et soldes à partir des mêmes actes reçus en ordre différent. Un conflit non résolu reste visible et sans effet définitif. |
| 3 · Délimiter les copies | Responsables du traitement et équipe technique | Inventaire des données par lecteur, historique inclus. Vérification du premier échange après perte des clés et du traitement d’une candidature abandonnée. |
| 4 · Jouer le parcours complet | Groupe pilote | À six personnes éligibles, trois rédigent et trois autres contrôlent. Rejouer un refus, une coupure, une sélection puis une désélection sans double restitution. |
| 5 · Préparer l’usage réel | Collectif, exploitation et conseil compétent | Recours, succession des autorités, restauration, droits des personnes, accessibilité et charge validés dans le contexte choisi. Si l’annuaire reste désactivé, préciser le moyen de reprise disponible. |

## Dossier de l’audit

1. [Décisions, jetons et dépouillement](01-decisions.md) — seuils, votes permanents, amendements, charte et contestations.
2. [Identités et données](02-identites.md) — admission, récupération, suspensions, lecteurs autorisés, conservation et points de vigilance RGPD.
3. [Groupes et publication](03-groupes.md) — file d’attente, réputation, fusion, trois contrôles de contenu, traduction et agents.
4. [Architecture et reprise](04-architecture.md) — fonctionnement hors ligne, temps, mandats, annuaire, capacité et accessibilité.
5. [Recette des 45 scénarios](05-recette.md) — 26 tests issus des textes, 12 comportements proposés et 7 arbitrages. Une séance complète est décrite en fin de document.
6. [Référentiel et suivi des constats](06-referentiel.md) — changements depuis le 19, qualité documentaire, traçabilité et méthode.

Les deux programmes fournis ont été exécutés. [Inventaire](inventaire.py) · [Cas limites](cas_limites.py) · [Commandes et limites](06-referentiel.md#controles)

[src-31-51-53]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31-s%C3%A9lectionner-une-proposition-d-action.md?plain=1#L51-L53
[src-G-84-87]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L84-L87
[src-R-1-4]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/Readme.md?plain=1#L1-L4
[src-A-38-39]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Analyse.md?plain=1#L38-L39
[src-30a-56-61]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30a-prioriser-un-probl%C3%A8me.md?plain=1#L56-L61
[src-30b-51-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-30b-porter-un-jugement-sur-une-proposition-d-action.md?plain=1#L51-L56
[src-21-52-62]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-21-clore-l-it%C3%A9ration-publier-ou-continuer.md?plain=1#L52-L62
[src-47-56-58]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-47-contr%C3%B4ler-la-conformit%C3%A9-d-un-contenu-avant-sa-soumission.md?plain=1#L56-L58
[src-G-83-90]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rKA%20Glossaire%20m%C3%A9tier.md?plain=1#L83-L90
[src-31-53-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/2e09c7633918a1cfa026f7e8532349eecc970d92/Consolid%C3%A9%20-%20%C3%A0%20utiliser%20pour%20dev/rka-sc%C3%A9nario-31-s%C3%A9lectionner-une-proposition-d-action.md?plain=1#L53-L56
