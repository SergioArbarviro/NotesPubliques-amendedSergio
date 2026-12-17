---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 30b — Porter un jugement sur une Proposition d’Action'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - cryptographie
  - reteKuneAgi
resume: 'Un membre porte un jugement sur une Proposition d’Action publiée en lui attribuant une mention parmi les sept prévues par le Jugement Majoritaire. Son jugement est signé et enregistré à la fois sur son compte et sur le document de la Proposition d’Action. Il peut le modifier jusqu’à la clôture du vote dans le processus de sélection.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Porter un jugement sur une Proposition d’Action

## Résumé

La Proposition d’Action « Louer un garage à vélos mobile à la municipalité », qui répond au Problème du manque de stockage sûr pour les vélos se rendant à la Coopérative des Tilleuls, a été publiée.

Driss a une expérience négative de ces garages à vélos mobiles. Il estime néanmoins que la proposition mérite d'être examinée et lui attribue la mention « Passable ».

Il porte son jugement au moyen du Jugement Majoritaire : il choisit une mention parmi les sept prévues, de « Excellent » à « À rejeter ». Son jugement est signé et enregistré à la fois sur son compte et sur le document de la Proposition d’Action. Il peut le modifier à tout moment jusqu'à la clôture du vote dans le processus de sélection décrit au scénario 31.

## Acteurs en jeu

- **Driss** : membre de la communauté, qui porte un jugement sur la Proposition d’Action.
- **Application rKA** : présente la Proposition d’Action, recueille le jugement de Driss et prépare son enregistrement.
- **Dépôt de communauté** : conserve les fichiers relatifs aux membres et aux Propositions d’Action publiées.

## Prérequis

- Driss est membre de la Coopérative des Tilleuls.
- La Proposition d’Action « Louer un garage à vélos mobile à la municipalité » a été publiée dans la communauté.
- Cette Proposition d’Action est reliée au Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité ».

## Étapes du scénario

1. Driss consulte la Proposition d’Action publiée et prend connaissance de son contenu ainsi que du Problème auquel elle répond.

2. Il choisit de porter un jugement sur cette Proposition d’Action.

3. L’application lui présente les sept mentions possibles du Jugement Majoritaire, dans leur ordre :
   - Excellent ;
   - Très bien ;
   - Bien ;
   - Assez bien ;
   - Passable ;
   - Insuffisant ;
   - À rejeter.

4. Driss sélectionne la mention « Passable », qui correspond à son appréciation de la Proposition d’Action.

5. L’application prépare un fichier contenant le jugement de Driss, identifié par son pseudonyme et associé à la Proposition d’Action. Driss signe ce fichier avec sa clé privée de signature.

6. L’application enregistre le jugement signé :
   - sur le compte de Driss, dans la liste des jugements qu’il a portés ;
   - dans le document de la Proposition d’Action, avec les autres jugements reçus.

7. Le jugement étant signé, il est consultable par tous les membres de la communauté.

8. Tant que le vote du processus de sélection du scénario 31 n'est pas clos, Driss peut modifier son jugement à tout moment. Dans ce cas, l'application prépare un nouveau fichier contenant la mention choisie, que Driss signe. Le nouveau jugement est enregistré sur son compte et sur le document de la Proposition d’Action, en remplacement de son jugement précédent.

9. À la prochaine synchronisation, les modifications sont échangées avec le dépôt de communauté. Le jugement devient ainsi disponible dans les copies du dépôt.

10. Driss peut consulter le jugement qu'il a porté et vérifier qu'il est bien enregistré.

Les jugements recueillis auprès des membres seront dépouillés et présentés selon les règles du Jugement Majoritaire. La comparaison des Propositions d’Action répondant à un même Problème et leur éventuelle sélection relèvent du scénario 31. À la clôture du vote dans ce scénario, les membres ne peuvent plus modifier leurs jugements.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant D as Driss
    participant A as Application rKA
    participant C as Dépôt de communauté

    D->>A: Consulte la Proposition d’Action publiée
    A-->>D: Présente le contenu et le Problème associé
    D->>A: Choisit de porter un jugement
    A-->>D: Présente les sept mentions du Jugement Majoritaire
    D->>A: Sélectionne « Passable »
    A->>A: Prépare le fichier de jugement
    D->>A: Signe le fichier
    A->>A: Enregistre le jugement sur le compte de Driss
    A->>A: Enregistre le jugement sur le document de la Proposition d’Action
    A->>C: Propose les fichiers signés à la synchronisation
    C-->>A: Confirme la prise en compte des fichiers
    A-->>D: Confirme l'enregistrement du jugement

    opt Modification avant la clôture du vote (scénario 31)
        D->>A: Choisit une nouvelle mention
        A->>A: Prépare le nouveau fichier de jugement
        D->>A: Signe le nouveau fichier
        A->>A: Remplace le jugement précédent sur le compte de Driss
        A->>A: Remplace le jugement précédent sur le document de la Proposition d’Action
        A->>C: Propose le nouveau fichier signé à la synchronisation
        C-->>A: Confirme la prise en compte du fichier
    end
```

## Conclusion

Le Jugement Majoritaire permet à chaque membre d'exprimer une appréciation graduée de chaque Proposition d’Action, plutôt que de devoir simplement la soutenir ou la rejeter.

Le jugement individuel est signé et conservé à deux endroits : sur le compte du membre qui l'a porté et sur le document de la Proposition d’Action concernée. Il est donc consultable par tous les membres de la communauté.

Chaque membre peut modifier son jugement aussi souvent qu'il le souhaite, jusqu'à la clôture du vote dans le processus de sélection du scénario 31. Les jugements sont alors figés et peuvent être dépouillés pour déterminer la mention médiane de la Proposition d’Action et la comparer à celles des propositions concurrentes.

## Références

- Présentation générale de reteKuneAgi.
- rKA Analyse :
  - Scénario 30b — Porter un jugement sur une Proposition d’Action.
  - Scénario 31 — Sélectionner une Proposition d’Action.
- rKA Glossaire métier : Jugement Majoritaire, Mention, Bulletin, Dépouillement, Signature, Proposition d’Action.
- KuneReti Scénario 30 — Soutenir ou rejeter une proposition (source d'inspiration générale, dont le mécanisme de jetons de soutien et d'opposition n'est pas repris).
