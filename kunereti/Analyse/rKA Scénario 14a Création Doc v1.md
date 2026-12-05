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

Si Alice n'a pas atteint cette limite, elle choisit dans l'application le type de document qu'elle souhaite créer : Problème ou Proposition d’Action. L'application lui fournit alors une copie du modèle correspondant, défini dans la Charte.

Alice rédige son texte, associe les étiquettes appropriées et, s'il s'agit d'une Proposition d’Action, la rattache à au moins un Problème déjà publié.

Lorsqu'elle est satisfaite de sa première version, ou qu'elle ne parvient pas à aller plus loin, Alice publie son contenu. Celui-ci est alors soumis à la modération distribuée (scénario 41). Ce n'est qu'après validation par cette modération que le groupe de travail correspondant pourra être ouvert (scénario 14b).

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

1. **Vérification du nombre de contenus déjà publiés**

   Avant de lui permettre de créer un nouveau document, l'application vérifie le nombre de Problèmes et de Propositions d’Action qu'Alice a publiés pendant les sept jours précédents.

   Si ce nombre a atteint la limite fixée par la Charte, l'application informe Alice qu'elle ne peut pas publier de nouveau contenu pour le moment.

   Si elle n'a pas atteint cette limite, Alice peut poursuivre.

   Cette limite est commune aux Problèmes et aux Propositions d’Action : elle ne dispose pas d'un quota distinct pour chacune de ces catégories.

2. **Choix du type de document et de la Nature d’Action**

   Alice choisit dans l'application si elle souhaite créer :
   - un Problème ;
   - une Proposition d’Action.

   Elle choisit également la Nature d’Action concernée, parmi celles définies dans la Charte.

   L'application lui fournit une copie du modèle de document correspondant à ses choix.

3. **Rédaction de la première version**

   Alice rédige son texte sur son ordinateur ou son téléphone, en répondant aux indications et aux questions du modèle pour l'aider à structurer sa réflexion.

   Selon la nature du document :

   - **Pour un Problème**, le modèle l'aide notamment à décrire la situation jugée négativement, les raisons pour lesquelles elle constitue un problème, les personnes affectées, les causes possibles et, le cas échéant, les éléments permettant de la quantifier.
   - **Pour une Proposition d’Action**, le modèle l'aide notamment à décrire l'action envisagée, les raisons pour lesquelles elle pourrait être efficace, la façon dont elle agirait sur les causes du Problème, les effets et les coûts éventuels, ainsi que les alternatives envisagées et les raisons de leur rejet.

   Alice peut ne remplir que les sections qu'elle estime utiles à ce stade. Sa première version peut donc être très parcellaire.

4. **Rattachement à un ou plusieurs Problèmes, dans le cas d'une Proposition d’Action**

   Si Alice rédige une Proposition d’Action, elle doit la rattacher à au moins un Problème déjà publié dans la communauté.

   Elle peut la rattacher à plusieurs Problèmes, dans la limite maximale définie par la Charte.

   Cette étape ne s'applique pas à la création d'un Problème.

5. **Association des étiquettes**

   Alice associe à son document une ou plusieurs étiquettes choisies dans la liste fixe définie par la Charte.

   Ces étiquettes permettront aux autres membres de repérer les contenus correspondant à leurs centres d'intérêt.

   L'application peut éventuellement lui proposer une assistance par intelligence artificielle pour choisir les étiquettes, mais cette assistance n'est pas nécessaire au fonctionnement du processus.

6. **Conservation du brouillon**

   Tant qu'Alice n'a pas décidé de publier son document, celui-ci reste un brouillon conservé dans sa copie personnelle.

   Elle peut le modifier librement et revenir dessus autant de fois qu'elle le souhaite. La création ou la modification d'un brouillon ne consomme pas son quota de publications.

7. **Publication du document**

   Lorsqu'elle est satisfaite de sa première version, ou lorsqu'elle estime ne plus pouvoir l'améliorer seule, Alice décide de publier son document.

   L'application signe le document avec sa clé privée et le soumet à la modération distribuée, conformément au scénario 41.

   Cette publication compte dans le nombre maximal de contenus qu'Alice peut publier pendant une période glissante de sept jours. Le quota porte sur l'ensemble des Problèmes et des Propositions d’Action publiés par Alice.

8. **Modération et suite du processus**

   La modération distribuée est effectuée conformément au scénario 41.

   - Si le contenu est validé, il est publié et l'application peut ouvrir le groupe de travail correspondant, conformément au scénario 14b.
   - Si le contenu est refusé, il est occulté : son existence reste apparente dans le dépôt, mais il n'est plus visible.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    actor Alice
    participant App as Application reteKuneAgi
    participant Depot as Dépôt de la communauté

    Alice->>App: Demande de création d'un contenu
    App->>Depot: Vérification des contenus publiés par Alice<br/>pendant les 7 derniers jours
    Depot-->>App: Nombre de contenus publiés

    alt Limite fixée par la Charte atteinte
        App-->>Alice: Information : limite de publication atteinte
    else Limite non atteinte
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
        Alice->>App: Décision de publier
        App->>App: Signature du document
        App->>Depot: Publication et soumission à la modération
        Note over App,Depot: Une unité du quota de publication est consommée
        Note over App,Depot: Modération distribuée selon le scénario 41
        alt Contenu validé
            Depot->>Depot: Publication du contenu
            Note over App,Depot: Ouverture du groupe selon le scénario 14b
        else Contenu refusé
            Depot->>Depot: Contenu occulté, mais non effacé
        end
    end
```

## Conclusion

La création d'un Problème ou d'une Proposition d’Action est une démarche directe : le membre rédige lui-même son document à partir du modèle correspondant défini dans la Charte. Il n'existe pas d'étape préalable de dépôt d'idées, de collecte d'idées ou de maturation d'idées.

La limitation du nombre de contenus qu'un membre peut publier pendant une période glissante de sept jours vise à prévenir les abus et à protéger la capacité de traitement de la modération distribuée. Elle s'applique à l'ensemble des Problèmes et des Propositions d’Action publiés par ce membre.

Trois étapes restent distinctes :
- la création et la publication de la première version (présent scénario 14a) ;
- la modération distribuée préalable à la publication effective (scénario 41) ;
- l'ouverture du groupe de travail après validation (scénario 14b).

## Références

- Présentation générale de reteKuneAgi, notamment les sections relatives aux Problèmes, aux Propositions d’Action, aux Natures d’Action et aux étiquettes.
- rKA Analyse, scénario 14a : « Créer la première version d’un Problème ou d’une Proposition d’Action ».
- rKA Glossaire métier : « Charte », « Problème », « Proposition d’Action », « Nature d’Action », « Étiquette », « Copie personnelle ».
- rKA Scénario 41 : « Modérer de façon distribuée un contenu avant sa publication ».
- rKA Scénario 14b : « Ouvrir un groupe de travail ».
```
