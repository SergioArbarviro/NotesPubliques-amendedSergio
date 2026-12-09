---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 20 : Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - cryptographie
  - reteKuneAgi
resume: 'Scénario de clôture et de dépouillement du Jugement Majoritaire : liste des bulletins figée, calcul déterministe reproductible par les participants, résultat co-signé et fusion des amendements retenus pour produire une nouvelle version du document.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version

## Résumé

À la clôture du scrutin de Jugement Majoritaire, la liste des bulletins reçus est figée. Le dépouillement détermine, pour chaque ensemble d’amendements concurrents portant sur les mêmes passages, la version retenue : celle qui obtient la meilleure mention médiane.

Chaque participant peut reproduire le calcul sur son propre appareil. Le résultat n'est valable que lorsqu'il a été co-signé par plusieurs participants l'ayant vérifié. Les amendements retenus sont alors appliqués au texte de départ pour produire une nouvelle version du Problème ou de la Proposition d’Action.

En l’absence de jugement sur un amendement, le texte d’origine est conservé par défaut.

## Acteurs en jeu

- **Les participants du groupe de travail** : ils reproduisent le dépouillement et co-signent son résultat.
- **L’autorité du groupe de travail** : elle administre le dépôt et effectue la fusion des amendements dont la transition a été reconnue comme légale.
- **Le dépôt du groupe de travail** : il conserve les bulletins, la définition du scrutin, le résultat du dépouillement, les amendements et les différentes versions du document.
- **Le vérificateur logiciel** : il contrôle la validité des fichiers et des transitions, et peut reproduire le calcul du dépouillement.

## Prérequis

- Le groupe de travail fonctionne en mode avec amendements.
- L'itération est arrivée à son terme et les amendements ont été soumis au scrutin de Jugement Majoritaire, conformément au scénario 19.
- Les amendements portant sur les mêmes passages ont été regroupés dans les scrutins correspondants ; chaque scrutin compare les amendements concurrents et le texte d'origine.
- Chaque scrutin comporte une définition précisant notamment les candidats, le corps électoral, la méthode de vote et les conditions de clôture.
- Les bulletins sont des fichiers signés par leurs auteurs.
- La version du texte servant de référence aux amendements est identifiable par son empreinte.

## Étapes du scénario

1. **Clôturer le scrutin et figer les bulletins.**

   Lorsque la clôture du scrutin peut être établie conformément aux règles applicables, l'autorité du groupe signe l'opération de clôture.

   La liste des bulletins reçus est alors figée. Son empreinte est enregistrée dans la définition du scrutin. Un bulletin qui ne figure pas dans cette liste ne peut plus être pris en compte dans le dépouillement.

2. **Vérifier les bulletins.**

   Le dépouillement écarte les bulletins qui ne satisfont pas aux conditions du scrutin, notamment :
   - les bulletins émis par une personne qui ne figure pas dans le corps électoral ;
   - les bulletins dont la signature est absente ou invalide ;
   - les bulletins qui ne respectent pas le format attendu.

   Les bulletins valides sont ceux qui peuvent être pris en compte dans le calcul.

3. **Calculer le résultat du Jugement Majoritaire.**

   Pour chaque scrutin, le calcul porte sur les amendements concurrents et sur le texte d'origine.

   Chaque bulletin attribue une mention à chacune des versions en concurrence, parmi les sept mentions suivantes, classées de la meilleure à la moins bonne :

   - Excellent ;
   - Très bien ;
   - Bien ;
   - Assez bien ;
   - Passable ;
   - Insuffisant ;
   - À rejeter.

   Pour chaque version, le dépouillement détermine la mention médiane à partir de l'ensemble des mentions valides qui lui ont été attribuées.

   La version dont la mention médiane est la meilleure est retenue. En cas d'égalité de mention médiane, le dépouillement applique la règle de départage du Jugement Majoritaire.

   En l'absence de jugement sur un amendement, le texte d'origine est conservé par défaut.

4. **Rendre le résultat lisible et vérifiable.**

   Le résultat du scrutin est enregistré dans sa définition.

   Pour chaque amendement et pour le texte d'origine, l'application présente une visualisation des jugements reçus :
   - les différentes mentions sont représentées par des couleurs ;
   - les jugements sont représentés sous forme d'une barre horizontale, dans l'ordre des mentions ;
   - la mention médiane apparaît sous la forme d'une droite verticale.

   Cette représentation permet de visualiser la distribution des jugements et de comprendre comment la mention médiane détermine le résultat.

5. **Faire reproduire le dépouillement par les participants.**

   Après synchronisation avec le dépôt du groupe, chaque participant peut refaire le calcul sur son téléphone ou son ordinateur, à partir :
   - de la définition du scrutin ;
   - de l'empreinte de la liste figée des bulletins ;
   - des bulletins valides ;
   - de la règle de calcul du Jugement Majoritaire.

   Le calcul étant déterministe, tous les participants qui l'effectuent correctement doivent obtenir le même résultat.

6. **Co-signer le résultat.**

   Les participants qui ont reproduit le dépouillement et obtenu le même résultat le co-signent.

   Le résultat ne devient valable que lorsque le nombre de co-signatures exigé est atteint. En l'absence de cette co-signature, le résultat ne peut pas produire de transition légale.

7. **Valider les transitions des amendements.**

   Le vérificateur logiciel contrôle que le résultat du scrutin est valide et que les transitions correspondantes sont autorisées.

   L'amendement retenu peut alors passer à l'état `accepted`. Les amendements non retenus passent à l'état `rejected`.

   Lorsque le texte d'origine est retenu, ou qu'aucun amendement n'a reçu de jugement, aucun amendement n'est appliqué au passage concerné.

8. **Appliquer les amendements retenus.**

   Une fois les transitions validées, l'autorité du groupe fusionne les amendements retenus dans le document.

   Les sections concernées sont mises à jour et leurs empreintes recalculées. Les passages qui ne font l'objet d'aucune modification retenue restent inchangés.

   Chaque modification de la nouvelle version conserve une référence vers l'amendement et le scrutin qui l'ont produite.

9. **Publier la nouvelle version dans le dépôt du groupe.**

   La nouvelle version du Problème ou de la Proposition d’Action est enregistrée dans le dépôt du groupe de travail.

   Elle devient la version de référence pour la suite du travail collectif. Elle sera soumise au vote du groupe sur la publication du contenu ou la poursuite du travail, conformément au scénario 21.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant A as Autorité du groupe
    participant D as Dépôt du groupe
    participant P as Participants
    participant V as Vérificateur logiciel

    A->>D: Signe la clôture du scrutin
    D->>D: Fige la liste des bulletins et son empreinte
    D->>D: Vérifie les bulletins
    D->>D: Calcule les mentions médianes et le résultat

    P->>D: Synchronisent les données du scrutin
    P->>P: Reproduisent le dépouillement
    P->>D: Co-signent le résultat

    D->>V: Soumet le résultat et les co-signatures au contrôle
    V->>V: Vérifie le calcul et la légalité des transitions
    V-->>D: Confirme les transitions autorisées

    A->>D: Fusionne les amendements retenus
    D->>D: Met à jour les sections et leurs empreintes
    D->>D: Enregistre la nouvelle version
    D-->>P: Rend disponible la nouvelle version
```

## Conclusion

Le dépouillement du Jugement Majoritaire permet de déterminer, de façon reproductible et vérifiable par les participants, quels amendements sont retenus pour chaque ensemble de passages concurrents.

La co-signature du résultat garantit que celui-ci ne dépend pas de la confiance accordée à une application ou à une autorité particulière : plusieurs participants doivent avoir pu refaire le calcul et en confirmer le résultat.

L'autorité du groupe n'intervient ensuite que pour exécuter la fusion des amendements dont l'acceptation a été validée par le processus. Elle ne décide pas elle-même des amendements à retenir.

La nouvelle version du document est enfin soumise au processus de clôture de l'itération décrit dans le scénario 21.

## Points restant à préciser

- **Clôture du scrutin sans serveur de temps central** : le scrutin doit être clos au terme de la durée prévue, mais aucun mécanisme n'est actuellement spécifié pour déterminer de façon univoque et incontestable cet instant en l'absence d'horloge centrale.
- **Nombre de co-signatures requis** : le nombre exact de participants devant co-signer le résultat reste à préciser.

## Références

- Présentation générale de reteKuneAgi :
  - § 5.7 — Le travail par itérations ;
  - § 5.8 — Le jugement majoritaire dans le vote sur les amendements.
- rKA Analyse :
  - Scénario 18 — Préparer et soumettre un amendement ;
  - Scénario 19 — Voter les amendements au jugement majoritaire ;
  - Scénario 20 — Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version ;
  - Scénario 21 — Clore l'itération : publier ou continuer.
- rKA Glossaire métier :
  - Amendement ;
  - Empreinte ;
  - Scrutin ;
  - Bulletin ;
  - Jugement majoritaire ;
  - Mention ;
  - Dépouillement ;
  - Co-signature ;
  - Autorité ;
  - Vérificateur.
- KuneReti :
  - Scénario 20 — Dépouiller le scrutin et produire la nouvelle version.---
titre: rKA Scénario 20 — Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version
type: scenario
statut: brouillon
---

# Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version

## Résumé

À la clôture du scrutin de Jugement Majoritaire, la liste des bulletins reçus est figée. Le dépouillement détermine, pour chaque ensemble d’amendements concurrents portant sur les mêmes passages, la version retenue : celle qui obtient la meilleure mention médiane.

Chaque participant peut reproduire le calcul sur son propre appareil. Le résultat n'est valable que lorsqu'il a été co-signé par plusieurs participants l'ayant vérifié. Les amendements retenus sont alors appliqués au texte de départ pour produire une nouvelle version du Problème ou de la Proposition d’Action.

En l’absence de jugement sur un amendement, le texte d’origine est conservé par défaut.

## Acteurs en jeu

- **Les participants du groupe de travail** : ils reproduisent le dépouillement et co-signent son résultat.
- **L’autorité du groupe de travail** : elle administre le dépôt et effectue la fusion des amendements dont la transition a été reconnue comme légale.
- **Le dépôt du groupe de travail** : il conserve les bulletins, la définition du scrutin, le résultat du dépouillement, les amendements et les différentes versions du document.
- **Le vérificateur logiciel** : il contrôle la validité des fichiers et des transitions, et peut reproduire le calcul du dépouillement.

## Prérequis

- Le groupe de travail fonctionne en mode avec amendements.
- L'itération est arrivée à son terme et les amendements ont été soumis au scrutin de Jugement Majoritaire, conformément au scénario 19.
- Les amendements portant sur les mêmes passages ont été regroupés dans les scrutins correspondants ; chaque scrutin compare les amendements concurrents et le texte d'origine.
- Chaque scrutin comporte une définition précisant notamment les candidats, le corps électoral, la méthode de vote et les conditions de clôture.
- Les bulletins sont des fichiers signés par leurs auteurs.
- La version du texte servant de référence aux amendements est identifiable par son empreinte.

## Étapes du scénario

1. **Clôturer le scrutin et figer les bulletins.**

   Lorsque la clôture du scrutin peut être établie conformément aux règles applicables, l'autorité du groupe signe l'opération de clôture.

   La liste des bulletins reçus est alors figée. Son empreinte est enregistrée dans la définition du scrutin. Un bulletin qui ne figure pas dans cette liste ne peut plus être pris en compte dans le dépouillement.

2. **Vérifier les bulletins.**

   Le dépouillement écarte les bulletins qui ne satisfont pas aux conditions du scrutin, notamment :
   - les bulletins émis par une personne qui ne figure pas dans le corps électoral ;
   - les bulletins dont la signature est absente ou invalide ;
   - les bulletins qui ne respectent pas le format attendu.

   Les bulletins valides sont ceux qui peuvent être pris en compte dans le calcul.

3. **Calculer le résultat du Jugement Majoritaire.**

   Pour chaque scrutin, le calcul porte sur les amendements concurrents et sur le texte d'origine.

   Chaque bulletin attribue une mention à chacune des versions en concurrence, parmi les sept mentions suivantes, classées de la meilleure à la moins bonne :

   - Excellent ;
   - Très bien ;
   - Bien ;
   - Assez bien ;
   - Passable ;
   - Insuffisant ;
   - À rejeter.

   Pour chaque version, le dépouillement détermine la mention médiane à partir de l'ensemble des mentions valides qui lui ont été attribuées.

   La version dont la mention médiane est la meilleure est retenue. En cas d'égalité de mention médiane, le dépouillement applique la règle de départage du Jugement Majoritaire.

   En l'absence de jugement sur un amendement, le texte d'origine est conservé par défaut.

4. **Rendre le résultat lisible et vérifiable.**

   Le résultat du scrutin est enregistré dans sa définition.

   Pour chaque amendement et pour le texte d'origine, l'application présente une visualisation des jugements reçus :
   - les différentes mentions sont représentées par des couleurs ;
   - les jugements sont représentés sous forme d'une barre horizontale, dans l'ordre des mentions ;
   - la mention médiane apparaît sous la forme d'une droite verticale.

   Cette représentation permet de visualiser la distribution des jugements et de comprendre comment la mention médiane détermine le résultat.

5. **Faire reproduire le dépouillement par les participants.**

   Après synchronisation avec le dépôt du groupe, chaque participant peut refaire le calcul sur son téléphone ou son ordinateur, à partir :
   - de la définition du scrutin ;
   - de l'empreinte de la liste figée des bulletins ;
   - des bulletins valides ;
   - de la règle de calcul du Jugement Majoritaire.

   Le calcul étant déterministe, tous les participants qui l'effectuent correctement doivent obtenir le même résultat.

6. **Co-signer le résultat.**

   Les participants qui ont reproduit le dépouillement et obtenu le même résultat le co-signent.

   Le résultat ne devient valable que lorsque le nombre de co-signatures exigé est atteint. En l'absence de cette co-signature, le résultat ne peut pas produire de transition légale.

7. **Valider les transitions des amendements.**

   Le vérificateur logiciel contrôle que le résultat du scrutin est valide et que les transitions correspondantes sont autorisées.

   L'amendement retenu peut alors passer à l'état `accepted`. Les amendements non retenus passent à l'état `rejected`.

   Lorsque le texte d'origine est retenu, ou qu'aucun amendement n'a reçu de jugement, aucun amendement n'est appliqué au passage concerné.

8. **Appliquer les amendements retenus.**

   Une fois les transitions validées, l'autorité du groupe fusionne les amendements retenus dans le document.

   Les sections concernées sont mises à jour et leurs empreintes recalculées. Les passages qui ne font l'objet d'aucune modification retenue restent inchangés.

   Chaque modification de la nouvelle version conserve une référence vers l'amendement et le scrutin qui l'ont produite.

9. **Publier la nouvelle version dans le dépôt du groupe.**

   La nouvelle version du Problème ou de la Proposition d’Action est enregistrée dans le dépôt du groupe de travail.

   Elle devient la version de référence pour la suite du travail collectif. Elle sera soumise au vote du groupe sur la publication du contenu ou la poursuite du travail, conformément au scénario 21.

## Diagramme de séquence Mermaid

```mermaid id="u9yfp7"
sequenceDiagram
    participant A as Autorité du groupe
    participant D as Dépôt du groupe
    participant P as Participants
    participant V as Vérificateur logiciel

    A->>D: Signe la clôture du scrutin
    D->>D: Fige la liste des bulletins et son empreinte
    D->>D: Vérifie les bulletins
    D->>D: Calcule les mentions médianes et le résultat

    P->>D: Synchronisent les données du scrutin
    P->>P: Reproduisent le dépouillement
    P->>D: Co-signent le résultat

    D->>V: Soumet le résultat et les co-signatures au contrôle
    V->>V: Vérifie le calcul et la légalité des transitions
    V-->>D: Confirme les transitions autorisées

    A->>D: Fusionne les amendements retenus
    D->>D: Met à jour les sections et leurs empreintes
    D->>D: Enregistre la nouvelle version
    D-->>P: Rend disponible la nouvelle version
```

## Conclusion

Le dépouillement du Jugement Majoritaire permet de déterminer, de façon reproductible et vérifiable par les participants, quels amendements sont retenus pour chaque ensemble de passages concurrents.

La co-signature du résultat garantit que celui-ci ne dépend pas de la confiance accordée à une application ou à une autorité particulière : plusieurs participants doivent avoir pu refaire le calcul et en confirmer le résultat.

L'autorité du groupe n'intervient ensuite que pour exécuter la fusion des amendements dont l'acceptation a été validée par le processus. Elle ne décide pas elle-même des amendements à retenir.

La nouvelle version du document est enfin soumise au processus de clôture de l'itération décrit dans le scénario 21.

## Points restant à préciser

- **Clôture du scrutin sans serveur de temps central** : le scrutin doit être clos au terme de la durée prévue, mais aucun mécanisme n'est actuellement spécifié pour déterminer de façon univoque et incontestable cet instant en l'absence d'horloge centrale.
- **Nombre de co-signatures requis** : le nombre exact de participants devant co-signer le résultat reste à préciser.

## Références

- Présentation générale de reteKuneAgi :
  - § 5.7 — Le travail par itérations ;
  - § 5.8 — Le jugement majoritaire dans le vote sur les amendements.
- rKA Analyse :
  - Scénario 18 — Préparer et soumettre un amendement ;
  - Scénario 19 — Voter les amendements au jugement majoritaire ;
  - Scénario 20 — Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version ;
  - Scénario 21 — Clore l'itération : publier ou continuer.
- rKA Glossaire métier :
  - Amendement ;
  - Empreinte ;
  - Scrutin ;
  - Bulletin ;
  - Jugement majoritaire ;
  - Mention ;
  - Dépouillement ;
  - Co-signature ;
  - Autorité ;
  - Vérificateur.
- KuneReti :
  - Scénario 20 — Dépouiller le scrutin et produire la nouvelle version.
