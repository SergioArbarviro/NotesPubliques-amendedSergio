---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 20 — Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - cryptographie
  - reteKuneAgi
resume: 'À la clôture du scrutin sur les amendements concurrents, l’application fige la liste des bulletins reçus, calcule les résultats selon le Jugement Majoritaire et produit une nouvelle version du document en appliquant les amendements retenus. Le calcul est reproductible et vérifiable par les participants.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version

## Résumé

À la fin de la période de vote, les participants du groupe de travail disposent des résultats du scrutin de Jugement Majoritaire portant sur les amendements concurrents et le texte d’origine.

Le scrutin se clôt au terme de la durée du vote fixée au démarrage du groupe (scénario 14b) ou, pour les itérations suivantes, au terme de la durée du vote fixée lors de l’itération précédente (scénario 21).

L’application fige alors la liste des bulletins reçus et calcule les résultats. Pour chaque ensemble d’amendements concurrents, la version retenue est celle dont la mention médiane est la meilleure. En l’absence de jugement sur un amendement, le texte d’origine est conservé par défaut.

Les résultats sont présentés sous forme de visualisations permettant à chaque participant de vérifier le calcul et de le reproduire sur son propre appareil. Le résultat est signé par plusieurs participants et contrôlé par le vérificateur logiciel.

Les amendements retenus sont ensuite appliqués au document pour produire une nouvelle version, qui devient la base de travail de l’itération suivante.

## Acteurs

- Les participants du groupe de travail, qui ont voté sur les amendements.
- L’application reteKuneAgi, qui clôt le scrutin, calcule les résultats et produit la nouvelle version.
- Le vérificateur logiciel, qui contrôle la validité du dépouillement et des transitions d’état.
- L’autorité chargée de la fusion des amendements retenus dans le dépôt du groupe.

## Prérequis

- Le groupe de travail est actif.
- Le document est travaillé en mode avec amendements.
- Les amendements concurrents ont été soumis et enregistrés selon le scénario 18.
- Les participants ont voté sur les amendements selon le scénario 19.
- La durée du vote a été fixée au démarrage du groupe (scénario 14b) ou lors de l’itération précédente (scénario 21).
- Les bulletins sont des fichiers signés.

## Déroulement

1. **Clôture du scrutin**

   Le scrutin se clôt au terme de la durée du vote fixée au démarrage du groupe (scénario 14b) ou, pour les itérations suivantes, au terme de la durée du vote fixée lors de l’itération précédente (scénario 21).

   À cet instant, la liste des bulletins reçus est figée. Aucun nouveau bulletin ni remplacement de bulletin ne peut être pris en compte pour ce scrutin.

2. **Constitution de la liste des bulletins**

   L’application rassemble les bulletins reçus avant la clôture du scrutin et vérifie leur signature ainsi que leur recevabilité.

   Les bulletins recevables constituent la base du dépouillement. Le scrutin ne comporte pas de quorum de participation.

3. **Calcul des résultats du Jugement Majoritaire**

   Pour chaque scrutin portant sur des amendements concurrents, l’application calcule la mention médiane obtenue par chaque version soumise au jugement.

   Les sept mentions possibles, ordonnées de la meilleure à la moins bonne, sont :
   - Excellent ;
   - Très bien ;
   - Bien ;
   - Assez bien ;
   - Passable ;
   - Insuffisant ;
   - À rejeter.

   La version retenue est celle dont la mention médiane est la meilleure, selon les règles de calcul du Jugement Majoritaire.

4. **Traitement de l’absence de jugement**

   Lorsqu’un participant n’a pas exprimé de jugement sur un amendement, cette absence de jugement ne vaut ni approbation ni rejet.

   En l’absence de jugement sur un amendement, le texte d’origine est conservé par défaut.

5. **Présentation des résultats**

   L’application présente les résultats de chaque scrutin sous forme d’une visualisation en couleurs : chaque mention est représentée par une couleur et les jugements sont ordonnés sur une barre horizontale.

   La médiane apparaît sous la forme d’une droite verticale. Son intersection avec la représentation des jugements permet de visualiser la mention médiane et de comprendre le résultat.

   Chaque participant peut refaire le calcul sur son téléphone ou son ordinateur à partir des bulletins disponibles.

6. **Signature du résultat**

   Le résultat du dépouillement est enregistré sous forme d’un fichier signé par plusieurs participants.

   Le nombre de co-signatures nécessaires reste à fixer.

7. **Contrôle par le vérificateur logiciel**

   Le vérificateur logiciel contrôle notamment :
   - la conformité des bulletins pris en compte ;
   - la reproductibilité du calcul du Jugement Majoritaire ;
   - la cohérence entre les résultats calculés et les amendements déclarés retenus ;
   - la légalité des transitions d’état des amendements.

   Il refuse toute écriture qui ne respecte pas les règles définies.

8. **Application des amendements retenus**

   L’autorité chargée de la fusion applique les amendements retenus au texte d’origine.

   Les amendements retenus passent à l’état `accepted` et les amendements concurrents non retenus passent à l’état `rejected`.

   En l’absence de jugement sur un amendement, le texte d’origine correspondant est conservé.

9. **Production de la nouvelle version**

   L’application enregistre la nouvelle version du document dans le dépôt du groupe.

   Elle met à jour les empreintes des fichiers concernés. Chaque modification conserve une référence à l’amendement et au scrutin dont elle résulte.

   Cette nouvelle version devient la version de référence pour la suite du travail du groupe, notamment pour le scénario 21.

## Diagramme de séquence

```mermaid id="r20dep"
sequenceDiagram
    participant P as Participants
    participant A as Application rKA
    participant V as Vérificateur logiciel
    participant D as Dépôt du groupe
    participant U as Autorité chargée de la fusion

    Note over P,A: Durée du vote fixée au scénario 14b ou 21
    A->>A: Clôture le scrutin à l'échéance
    A->>D: Fige la liste des bulletins reçus
    A->>A: Vérifie les signatures et la recevabilité des bulletins
    A->>A: Calcule les mentions médianes
    A->>A: Détermine les amendements retenus
    Note over A: En l'absence de jugement, le texte d'origine est conservé
    A-->>P: Présente les résultats et les visualisations
    P->>P: Peut reproduire le calcul localement
    P->>D: Co-signe le résultat du dépouillement
    D->>V: Soumet le résultat au contrôle
    V->>V: Vérifie le calcul et les transitions d'état
    V-->>D: Valide le résultat
    D->>U: Rend disponibles les amendements retenus
    U->>D: Applique les amendements retenus
    U->>D: Marque les amendements retenus accepted
    U->>D: Marque les autres amendements rejected
    D->>D: Enregistre la nouvelle version et ses empreintes
    D-->>P: Rend disponible la nouvelle version de référence
```

## Conclusion

Le dépouillement du Jugement Majoritaire permet de départager les amendements concurrents et de produire une nouvelle version du document.

Le scrutin se clôt au terme de la durée du vote fixée au démarrage du groupe ou lors de l’itération précédente. La liste des bulletins reçus est alors figée. Le calcul est reproductible par les participants et contrôlé par le vérificateur logiciel.

Les amendements retenus sont appliqués au document ; les autres sont rejetés. En l’absence de jugement sur un amendement, le texte d’origine est conservé par défaut.

La nouvelle version, enregistrée avec ses empreintes et les références aux amendements et scrutins correspondants, devient la base de travail de l’itération suivante (scénario 21).

## Points restant à préciser

1. **Clôture du scrutin sans horloge centrale :** la durée du vote est désormais déterminée, mais il reste à établir comment fixer de manière univoque et incontestable l’instant de clôture du scrutin en l’absence d’horloge centrale.
2. **Nombre de co-signatures :** déterminer le nombre de signatures nécessaires pour valider le résultat du dépouillement.

## Références

- Présentation générale de reteKuneAgi.
- Analyse succincte de reteKuneAgi : scénarios 14b, 18, 19, 20 et 21.
- Glossaire métier de reteKuneAgi : Amendement, Jugement Majoritaire, Itération, Mode avec amendements, Version.
- KuneReti, scénario 20 — Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version.
