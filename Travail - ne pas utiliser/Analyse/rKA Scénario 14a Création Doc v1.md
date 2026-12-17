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
titre: rKA Scénario 14a — Créer la première version d’un Problème ou d’une Proposition d’Action
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - decentralisation
resume: Un membre crée la première version d'un Problème ou d'une Proposition d'Action à partir du modèle correspondant défini dans la Charte. Le nombre de contenus qu'il peut publier est limité par la Charte sur une période glissante de sept jours.
schema_version: 1
langue: fr
---

# rKA Scénario 14a : Créer la première version d’un Problème ou d’une Proposition d’Action

## Résumé

Alice souhaite soulever un Problème ou faire une Proposition d’Action au sein de la Coopérative des Tilleuls.

Pour limiter les abus et éviter la saturation de la capacité de modération, la Charte fixe un nombre maximal de Problèmes et de Propositions d’Action qu'un même membre peut publier pendant une période glissante de sept jours. Cette limite est commune aux deux catégories de contenus. Sa valeur par défaut est de sept contenus par période de sept jours.

Alice choisit dans l'application le type de document qu'elle souhaite créer : Problème ou Proposition d’Action. L'application lui fournit alors une copie du modèle correspondant, défini dans la Charte.

Alice rédige son texte, associe les étiquettes appropriées et, s'il s'agit d'une Proposition d’Action, la rattache à au moins un Problème déjà publié.

Lorsqu'elle est satisfaite de sa première version, ou qu'elle ne parvient pas à aller plus loin, Alice peut décider de publier son contenu. Avant cette publication, l'application vérifie qu'elle n'a pas dépassé le nombre maximal de contenus qu'elle a le droit de publier pendant la période glissante de sept jours. Si cette condition est remplie, le contenu est soumis à la Modération distribuée (scénario 41). Ce n'est qu'après validation par cette modération que le groupe de travail correspondant pourra être ouvert (scénario 14b).

## Acteurs en jeu

- **Alice** : membre de la Coopérative des Tilleuls, auteure du nouveau contenu.
- **Application reteKuneAgi** : application utilisée par Alice pour créer, rédiger et publier son document.
- **Dépôt de la communauté** : dépôt contenant notamment la Charte, les modèles de documents et les contenus publiés.

## Prérequis

- Alice est membre de la Coopérative des Tilleuls.
- La Charte définit les modèles de documents de Problème et de Proposition d’Action, les Natures d’Action et la liste des étiquettes disponibles.
- La Charte fixe le nombre maximal de contenus qu'un membre peut publier pendant une période glissante de sept jours (sept par défaut).
- Si Alice souhaite créer une Proposition d’Action, au moins un Problème auquel elle pourra la rattacher est déjà publié.

## Étapes du scénario

1. **Choix du type de document et de la Nature d’Action**

   Alice choisit dans l'application si elle souhaite créer :
   - un Problème ;
   - une Proposition d’Action.

   Elle choisit également la Nature d’Action concernée, parmi celles définies dans la Charte.

   L'application lui fournit une copie du modèle de document correspondant à ses choix.

2. **Rédaction de la première version**

   Alice rédige son texte sur son ordinateur ou son téléphone, en répondant aux indications et aux questions du modèle pour l'aider à structurer sa réflexion.

   Selon la nature du document :

   - **Pour un Problème**, le modèle l'aide notamment à décrire la situation jugée négativement, les raisons pour lesquelles elle constitue un problème, les personnes affectées, les causes possibles et, le cas échéant, les éléments permettant de la quantifier.
   - **Pour une Proposition d’Action**, le modèle l'aide notamment à décrire l'action envisagée, les raisons pour lesquelles elle pourrait être efficace, la façon dont elle agirait sur les causes du Problème, les effets et les coûts éventuels, ainsi que les alternatives envisagées et les raisons de leur rejet.

   Alice peut ne remplir que les sections qu'elle estime utiles à ce stade. Sa première version peut donc être très parcellaire.

3. **Rattachement à un ou plusieurs Problèmes, dans le cas d'une Proposition d’Action**

   Si Alice rédige une Proposition d’Action, elle doit la rattacher à au moins un Problème déjà publié dans la communauté.

   Elle peut la rattacher à plusieurs Problèmes, dans la limite maximale définie par la Charte.

   Cette étape ne s'applique pas à la création d'un Problème.

4. **Association des étiquettes**

   Alice associe à son document une ou plusieurs étiquettes choisies dans la liste fixe définie par la Charte.

   Ces étiquettes permettront aux autres membres de repérer les contenus correspondant à leurs centres d'intérêt.

   L'application peut éventuellement lui proposer une assistance par intelligence artificielle pour choisir les étiquettes, mais cette assistance n'est pas nécessaire au fonctionnement du processus.

5. **Conservation du brouillon**

   Tant qu'Alice n'a pas décidé de publier son document, celui-ci reste un brouillon conservé dans sa copie personnelle.

   Elle peut le modifier librement et revenir dessus autant de fois qu'elle le souhaite. Elle peut également créer et conserver autant de brouillons qu'elle le souhaite : leur création et leur modification ne sont soumises à aucune limite quantitative et ne consomment pas son quota de publication.

6. **Vérification du nombre de contenus déjà publiés**

   Lorsqu'Alice décide de publier son document, l'application vérifie le nombre de Problèmes et de Propositions d’Action qu'elle a déjà publiés pendant la période glissante de sept jours précédant cette nouvelle publication.

   Si ce nombre a atteint la limite fixée par la Charte, l'application informe Alice qu'elle ne peut pas publier de nouveau contenu pour le moment. Son brouillon reste conservé dans sa copie personnelle et elle peut continuer à le modifier.

   Si elle n'a pas atteint cette limite, Alice peut poursuivre la publication.

   Cette limite est commune aux Problèmes et aux Propositions d’Action : elle ne dispose pas d'un quota distinct pour chacune de ces catégories.

7. **Publication du document**

   Si le quota de publication le permet, Alice confirme sa décision de publier.

   L'application signe le document avec sa clé privée et le soumet à la Modération distribuée, conformément au scénario 41.

   Cette soumission consomme une unité du quota de publication d'Alice pour la période glissante de sept jours. Le quota porte sur les contenus soumis à la modération, qu'ils soient ensuite validés ou refusés.

8. **Modération et suite du processus**

   La Modération distribuée est effectuée conformément au scénario 41.

   - Si le contenu est validé, il est publié et l'application peut ouvrir le groupe de travail correspondant, conformément au scénario 14b.
   - Si le contenu est refusé, il est occulté : son existence reste apparente dans le dépôt, mais il n'est plus visible.

## Diagramme de séquence Mermaid

```mermaid id="gb7cs1"
sequenceDiagram
    actor Alice
    participant App as Application reteKuneAgi
    participant Depot as Dépôt de la communauté

    Alice->>App: Choix du type de document<br/>et de la Nature d'Action
    App->>Depot: Récupération du modèle correspondant
    Depot-->>App: Modèle de document
    App-->>Alice: Présentation du modèle

    Alice->>App: Rédaction de la première version
    opt Proposition d'Action
        Alice->>App: Rattachement à au moins un Problème publié
    end
    Alice->>App: Association des étiquettes
    App->>App: Conservation du brouillon<br/>dans la copie personnelle
    Note over Alice,App: Création et modification de brouillons<br/>sans limitation quantitative

    Alice->>App: Décision de publier
    App->>Depot: Vérification des contenus publiés par Alice<br/>pendant les 7 derniers jours
    Depot-->>App: Nombre de contenus publiés

    alt Limite fixée par la Charte atteinte
        App-->>Alice: Publication refusée pour le moment<br/>Le brouillon reste disponible
    else Limite non atteinte
        Alice->>App: Confirmation de la publication
        App->>App: Signature du document
        App->>Depot: Publication et soumission à la modération
        Note over App,Depot: Une unité du quota de publication est consommée
        Note over App,Depot: Modération distribuée selon le scénario 41
        alt Contenu validé
            Depot->>Depot: Contenu publié
            Note over App,Depot: Ouverture du groupe selon le scénario 14b
        else Contenu refusé
            Depot->>Depot: Contenu occulté, mais non effacé
        end
    end
```

## Conclusion

La création d'un Problème ou d'une Proposition d’Action est une démarche directe : le membre rédige lui-même son document à partir du modèle correspondant défini dans la Charte. Il n'existe pas d'étape préalable de dépôt d'idées, de collecte d'idées ou de maturation d'idées.

La limitation du nombre de contenus qu'un membre peut publier pendant une période glissante de sept jours vise à prévenir les abus et à protéger la capacité de traitement de la Modération distribuée. Elle ne s'applique qu'au moment de la publication : un membre peut rédiger et conserver autant de brouillons qu'il le souhaite dans sa copie personnelle.

Trois étapes restent distinctes :
- la création et la publication de la première version (présent scénario 14a) ;
- la Modération distribuée préalable à la publication effective (scénario 41) ;
- l'ouverture du groupe de travail après validation (scénario 14b).

## Références

- Présentation générale de reteKuneAgi, notamment les sections relatives aux Problèmes, aux Propositions d’Action, aux Natures d’Action et aux étiquettes.
- rKA Analyse, scénario 14a : « Créer la première version d’un Problème ou d’une Proposition d’Action ».
- rKA Glossaire métier : « Charte », « Problème », « Proposition d’Action », « Nature d’Action », « Étiquette », « Copie personnelle ».
- rKA Scénario 41 : « Modérer de façon distribuée un contenu avant sa publication ».
- rKA Scénario 14b : « Ouvrir un groupe de travail ».
```
