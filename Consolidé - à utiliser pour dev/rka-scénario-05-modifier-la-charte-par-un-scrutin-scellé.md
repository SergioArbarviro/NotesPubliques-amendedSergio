---
statut: brouillon
para: projet
domaines:
- recherche
auteurs:
- Michaël Launay
- Sergio Arbarviro
confidentialite: publique
publication:
- notes-publiques
rag: true
titre: 'rKA Scénario 05 : Modifier la charte par un scrutin scellé'
type: document
themes:
- genie-logiciel
- scenarios
- gouvernance
- democratie
- kuneagi
resume: 'Scénario de modification de la charte par un scrutin scellé, avec corps électoral figé, quorum calculé sur les engagements valides et dossier de calcul vérifiable ; en cas de réduction du nombre de jetons, les allocations existantes sont maintenues jusqu''à leur retrait délibéré ou leur restitution et seules les nouvelles allocations sont plafonnées au nouveau nombre.'
schema_version: 1
uid: 01MAZHHG001EYQAHFE07T5CVDE
date_creation: 2026-12-29
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Modifier la charte par un scrutin scellé**

## Résumé

Alice propose de porter de sept à neuf le nombre de jetons par membre. La charte se modifie par un scrutin de la communauté. Pour que les premiers résultats n'influencent pas les derniers votants, les bulletins sont scellés pendant le vote, puis révélés après la clôture.

L'ouverture fige par empreinte la version de la charte, le corps électoral et les règles du scrutin. Le quorum est calculé sur les **engagements valides** reçus avant la clôture. Le dossier de calcul permet de rejouer séparément le quorum et la majorité.

Lorsque la modification réduit le nombre de jetons, par exemple de sept à cinq, les allocations existantes restent valides et conservent leur poids selon la population figée du calcul jusqu'à leur retrait délibéré par leur titulaire (scénario 30a) ou leur restitution lors de la sélection d'une Proposition d'Action (scénario 31a). Aucun retrait automatique n'est effectué. Seules les nouvelles allocations sont plafonnées au nouveau nombre : une allocation est refusée si le total résultant des allocations courantes effectives dépasse ce plafond. Les anciens dépouillements restent rejouables avec l'empreinte de l'ancienne charte et l'ancienne liste de membres.

Règles communes de listes, d'empreintes et de seuils entiers : [[rKA Dossiers de calcul et seuils entiers]].

## Acteurs en jeu

- **Alice** : la membre qui propose la modification.
- **Les membres** : les personnes appartenant au corps électoral figé à l'ouverture.
- **Autorité** : ouvre et clôt le scrutin, puis applique le résultat validé sans provoquer de retrait automatique des allocations maintenues après une réduction du nombre de jetons.
- **Dépôt de communauté** : porte les versions courante et antérieures de la charte, le scrutin, les engagements, les révélations et le dossier de calcul.

## Prérequis

- Alice appartient au corps électoral défini par la charte en vigueur.
- La charte prévoit sa procédure de modification : durée, quorum sous forme de fraction entière, règle de majorité et mode « scellé puis révélé ».
- Les règles et les listes utilisées sont figées à l'ouverture. Elles ne changent pas pendant le scrutin.
- Les versions antérieures de la charte, les listes de membres et les vues certifiées sont conservées pour permettre le rejeu des anciens calculs.

## Étapes du scénario

1. Alice rédige la modification de la notice `_Community.md` dans sa copie personnelle et la soumet avec sa justification.
2. Une autorité ouvre le scrutin. La définition contient la question, les dates, la version et l'empreinte de la charte, l'empreinte du corps électoral, le quorum et la règle de majorité. Ces règles restent inchangées jusqu'à la clôture.
3. Chaque membre choisit sa mention. Son application publie un engagement signé contenant l'empreinte du bulletin mêlée à un aléa, sans publier le bulletin.
4. À l'échéance, l'autorité signe la clôture et fige la vue des engagements. Sont valides les engagements bien formés, signés par un membre du corps électoral et reçus avant la clôture, avec au plus un engagement courant par membre selon les règles communes.
5. Le quorum utilise `M`, le nombre de membres du corps électoral figé, et `X`, le nombre d'engagements valides. La fraction et la comparaison sont celles de la charte. Le calcul entier et le dossier sont définis dans [[rKA Dossiers de calcul et seuils entiers]].
6. Chaque application révèle alors le bulletin et l'aléa. Le dépouillement vérifie la correspondance avec l'engagement. Un bulletin non révélé, ou dont la révélation ne correspond pas, est nul pour la majorité. Son engagement valide demeure néanmoins compté dans `X` pour le quorum.
7. La majorité est calculée sur les bulletins révélés et valides selon la règle figée à l'ouverture. Elle est distincte du quorum et possède sa propre assiette.
8. Le dépouillement et les deux calculs sont rejoués et vérifiés selon [[rKA Scénario 20 : Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version]] et [[rKA Scénario 51 : Faire vérifier un scrutin par un tiers]].
9. Si le quorum et la majorité sont atteints, la transition est légale : la nouvelle charte est mise à jour et signée avec la référence du dossier. Sinon, la charte reste inchangée.
10. À leur prochaine synchronisation, les applications appliquent la nouvelle charte. Si elle réduit le nombre de jetons, les allocations existantes restent valides et conservent leur poids selon la population figée du calcul jusqu'à leur retrait délibéré (scénario 30a) ou leur restitution lors d'une sélection (scénario 31a) ; aucun retrait automatique n'est effectué. Seule une nouvelle allocation est refusée si le total résultant des allocations courantes retenues dans la vue certifiée dépasse le nouveau plafond. Les anciens scrutins et dépouillements restent rejouables avec l'empreinte de l'ancienne charte et l'ancienne liste de membres. Les actes tardifs alimentent une vue ultérieure et ne modifient pas le dossier clos.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Al as Alice
    participant U as Autorité
    participant C as Dépôt de communauté
    participant M as Membres
    Al->>C: Soumet la modification de la charte
    U->>C: Ouvre le scrutin avec charte et corps électoral figés
    M->>C: Déposent leurs engagements signés
    U->>C: Signe la clôture et fige les engagements
    U->>C: Calcule le quorum sur les engagements valides
    M->>C: Révèlent bulletin et aléa
    M->>M: Rejouent le quorum et la majorité
    U->>C: Publie le dossier de résultat vérifiable
    U->>C: Applique la charte modifiée si les seuils sont atteints
    opt Réduction du nombre de jetons
        C->>C: Conserve les allocations existantes sans retrait automatique
        C->>C: Plafonne seulement les nouvelles allocations
        C->>C: Conserve l'ancienne charte et l'ancienne liste pour le rejeu
    end
```

Le scellement protège du vote suiveur, pas du regard d'autrui après révélation. Le secret complet du vote reste une question ouverte du projet.

Le maintien transitoire évite qu'une réduction du nombre de jetons réécrive des priorités déjà exprimées. Le nouveau plafond gouverne seulement les allocations postérieures ; les allocations antérieures restent valides jusqu'à leur retrait délibéré ou leur restitution, et les anciens calculs conservent leurs références de charte et de population.

Cas d'utilisation : « Faire vivre la communauté ». Retour à l'analyse : [[rKA Analyse]].