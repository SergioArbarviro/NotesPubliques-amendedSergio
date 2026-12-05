---
statut: brouillon
para: projet
domaines:
  - recherche
auteurs:
  - Sergio Arbarviro
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: "rKA Scénario 14a : Créer la première version d’un Problème ou d’une Proposition d’Action"
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - reteKuneAgi
resume: "Alice souhaite soulever un Problème ou faire une Proposition d’Action. Elle choisit la catégorie de document et la Nature d’Action correspondante. L’application lui fournit le modèle approprié, qu’elle remplit directement, même de façon très parcellaire. Elle ajoute des étiquettes et, lorsqu’elle est satisfaite de son premier texte, le soumet à la modération distribuée avant publication."
schema_version: 1
langue: fr
metadata_verifiees: false
---

# rKA Scénario 14a : Créer la première version d’un Problème ou d’une Proposition d’Action

## Résumé

Alice souhaite soulever un Problème dans la Coopérative des Tilleuls : les vélos des personnes se rendant à la coopérative ne peuvent pas être stockés au sec et en sécurité.

Elle ouvre la fonction de contribution de son application et choisit de créer un document de type **Problème**. Elle sélectionne ensuite la Nature d’Action à laquelle ce Problème se rapporte. L’application lui fournit une copie du modèle de document correspondant, défini dans la Charte de la communauté.

Alice rédige directement son texte dans ce modèle, en répondant aux questions et en suivant les indications fournies pour chacune des sections. Elle peut ne remplir que les sections sur lesquelles elle est en mesure de contribuer : il n’est pas nécessaire que son premier texte soit complet.

Elle associe ensuite une ou plusieurs étiquettes au document, en les choisissant dans la liste fixe définie par la Charte. Elle peut éventuellement s’aider d’un outil d’Intelligence Artificielle pour choisir ces étiquettes, mais cette assistance n’est pas nécessaire au fonctionnement de l’application.

Lorsqu’elle estime que son texte constitue une première version suffisamment avancée, ou lorsqu’elle ne parvient plus à le faire progresser seule, Alice le publie. Cette publication, qui engage sa signature, soumet le document à la modération distribuée décrite dans le scénario 41.

Si Alice souhaite créer une Proposition d’Action plutôt qu’un Problème, elle suit le même processus, mais choisit le modèle correspondant. Elle doit alors rattacher sa Proposition d’Action à au moins un Problème déjà publié.

La création de cette première version ne crée pas encore le groupe de travail : celui-ci sera ouvert après validation du document par la modération, selon le scénario 14b.

## Acteurs en jeu

- **Alice** : membre de la Coopérative des Tilleuls qui souhaite soulever un Problème ou proposer une Action.
- **Application reteKuneAgi d’Alice** : lui fournit le modèle correspondant à son choix, conserve son brouillon dans sa copie personnelle et lui permet de publier son document.
- **Dépôt de la communauté** : contient la Charte, les modèles de documents et la liste fixe des étiquettes.
- **Modérateurs tirés au sort** : examinent le document après sa soumission, selon le scénario 41.

## Prérequis

- Alice est membre de la Coopérative des Tilleuls.
- La Charte de la communauté définit :
  - les Natures d’Action possibles ;
  - un modèle de document pour chacune des deux catégories (Problème et Proposition d’Action) et pour chaque Nature d’Action ;
  - la liste fixe des étiquettes utilisables pour indexer les documents.
- Si Alice souhaite créer une Proposition d’Action, au moins un Problème auquel la rattacher a déjà été publié.

## Étapes du scénario

1. **Choix de la catégorie de document.** Alice ouvre la fonction de contribution de son application. Elle indique si elle souhaite créer un document de type Problème ou Proposition d’Action.

2. **Choix de la Nature d’Action.** Alice sélectionne la Nature d’Action correspondant au sujet de sa contribution, parmi celles définies dans la Charte de la communauté.

3. **Obtention du modèle de document.** L’application récupère dans le dépôt de la communauté le modèle correspondant à la combinaison choisie :
   - catégorie du document : Problème ou Proposition d’Action ;
   - Nature d’Action.

   Ce modèle contient la structure du document, c’est-à-dire la liste de ses sections, ainsi que les indications et les questions destinées à aider Alice à rédiger chacune d’elles.

4. **Rédaction de la première version.** L’application fournit à Alice une copie du modèle dans sa copie personnelle. Alice rédige directement son document en répondant aux questions et en suivant les indications des différentes sections.

   Pour un **Problème**, le modèle l’aide notamment à décrire la situation jugée négativement, à expliquer pourquoi elle constitue un problème, à en quantifier éventuellement l'ampleur, à identifier les personnes affectées et à proposer une première analyse de ses causes.

   Pour une **Proposition d’Action**, le modèle l'aide notamment à décrire l'action envisagée, à expliquer pourquoi elle devrait résoudre ou atténuer le Problème auquel elle répond, à préciser comment elle agirait sur les causes identifiées, à quantifier si possible ses effets et ses coûts, et à présenter les solutions alternatives envisagées ainsi que les raisons pour lesquelles elles n'ont pas été retenues.

   Alice n'est pas tenue de remplir toutes les sections. Elle peut laisser certaines d'entre elles vides si elle ne dispose pas encore des éléments nécessaires. Le document constitue néanmoins une première version dès lors qu'elle a commencé à le rédiger.

5. **Rattachement aux Problèmes, dans le cas d'une Proposition d'Action.** Si Alice a choisi de créer une Proposition d’Action, elle sélectionne au moins un Problème déjà publié auquel elle souhaite rattacher sa proposition. Elle peut en sélectionner plusieurs, dans la limite éventuellement définie par les paramètres de la communauté.

   Cette étape ne s'applique pas à la création d'un Problème.

6. **Association des étiquettes.** Alice associe au document une ou plusieurs étiquettes choisies dans la liste fixe définie par la Charte. Elle peut éventuellement utiliser une assistance par Intelligence Artificielle pour identifier les étiquettes pertinentes. Cette assistance est facultative : la sélection des étiquettes peut être réalisée directement par Alice, sans IA.

7. **Conservation du brouillon.** Tant qu'Alice n'a pas décidé de publier son document, son brouillon reste dans sa copie personnelle. Elle peut le modifier librement avant publication.

8. **Publication de la première version.** Lorsqu'elle estime son document suffisamment avancé, ou lorsqu'elle ne parvient plus à le faire progresser seule, Alice décide de le publier. L'application signe le document avec la clé privée de signature d'Alice et soumet cette première version à la modération distribuée, selon le scénario 41.

   La publication constitue un engagement de son auteure : elle ne se limite pas à enregistrer un brouillon.

9. **Suite du processus.** Si le document est validé par la modération distribuée, l'application permet d'ouvrir un groupe de travail autour de celui-ci, selon le scénario 14b. Ce groupe aura pour objet de poursuivre collectivement l'élaboration du Problème ou de la Proposition d'Action.

## Diagramme de séquence Mermaid

```mermaid id="rka14a"
sequenceDiagram
    actor Alice
    participant A as Application d'Alice
    participant D as Dépôt de la communauté
    participant M as Modérateurs

    Alice->>A: Choisit Problème ou Proposition d'Action
    Alice->>A: Sélectionne la Nature d'Action
    A->>D: Récupère le modèle correspondant
    D-->>A: Modèle et indications de rédaction
    A-->>Alice: Présente le modèle à remplir

    Alice->>A: Rédige les sections qu'elle souhaite
    opt Proposition d'Action
        A->>D: Consulte les Problèmes publiés
        D-->>A: Liste des Problèmes disponibles
        Alice->>A: Rattache la proposition à au moins un Problème
    end

    Alice->>A: Associe une ou plusieurs étiquettes
    Note over Alice,A: Assistance par IA facultative

    loop Tant que le document n'est pas publié
        Alice->>A: Modifie son brouillon
        Note over A: Brouillon conservé dans la copie personnelle
    end

    Alice->>A: Décide de publier
    A->>A: Signe le document
    A->>M: Soumet le document à la modération
    Note over M: Scénario 41
    M-->>A: Résultat de la modération
    Note over A: Si validation, ouverture du groupe selon le scénario 14b
```

## Conclusion

La première version d'un Problème ou d'une Proposition d'Action est rédigée directement par un membre, à partir du modèle correspondant à la catégorie du document et à sa Nature d'Action.

Le document peut être très parcellaire : il n'est pas nécessaire de disposer d'une description complète ou d'une solution aboutie pour commencer à contribuer. Le travail collectif ultérieur permettra de l'enrichir et de l'améliorer au sein d'un groupe de travail.

Ce scénario se distingue fondamentalement du processus de création d'un groupe de travail de KuneReti :

- Il n'existe pas de phase préalable de génération, de collecte ou de maturation d'idées.
- Le membre ne part pas d'une idée préexistante ni d'un agrégateur d'idées.
- Il rédige directement le document qui sera l'objet du travail collectif : un Problème ou une Proposition d'Action.
- La création du document, sa modération et l'ouverture du groupe de travail constituent trois étapes distinctes, décrites respectivement dans les scénarios 14a, 41 et 14b.

La publication de la première version est donc le point de départ du processus collectif : elle soumet le document à la modération distribuée et, après validation, permet la constitution d'un groupe de travail chargé de le faire évoluer.

## Références

- Présentation générale de reteKuneAgi, notamment :
  - § 4.2 : Deux catégories de documents : Problèmes et Propositions d'Action ;
  - § 4.3 : Les Natures d'Action ;
  - § 4.4 : La première contribution.
- rKA Analyse, scénario 14a : Créer la première version d’un Problème ou d’une Proposition d’Action.
- rKA Glossaire métier :
  - Charte ;
  - Problème ;
  - Proposition d’Action ;
  - Nature d’Action ;
  - Étiquette ;
  - Copie personnelle (fork).
- KR Scénario 14 : Ouvrir un groupe de travail (scénario d'origine, dont le mécanisme de création à partir d'une idée mûre n'est pas repris dans reteKuneAgi).
- rKA Scénario 41 : Modérer de façon distribuée un contenu avant sa publication.
- rKA Scénario 14b : Ouvrir un groupe de travail.
