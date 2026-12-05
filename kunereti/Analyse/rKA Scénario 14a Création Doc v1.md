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
resume: Un membre crée la première version d'un Problème ou d'une Proposition d'Action à partir du modèle correspondant défini dans la Charte. Le nombre de contenus qu'il peut soumettre à la modération est limité par la Charte sur une période glissante de sept jours, afin de prévenir les abus et de préserver la capacité de modération de la communauté.
schema_version: 1
langue: fr
---

# rKA Scénario 14a : Créer la première version d’un Problème ou d’une Proposition d’Action

## Résumé

Alice souhaite soulever un Problème ou faire une Proposition d’Action au sein de la Coopérative des Tilleuls.

Pour prévenir les abus et éviter la saturation de la capacité de modération de la communauté, la Charte fixe un nombre maximal de Problèmes et de Propositions d’Action qu'un même membre peut soumettre pendant une période glissante de sept jours. Cette limite s'applique indistinctement aux deux catégories de contenus. Sa valeur par défaut est de sept contenus par période de sept jours.

Si Alice n'a pas atteint cette limite, elle peut créer un nouveau document en choisissant son type et sa Nature d’Action. L'application lui fournit alors le modèle correspondant, défini dans la Charte. Alice rédige son texte, associe les étiquettes appropriées et, s'il s'agit d'une Proposition d’Action, la rattache à au moins un Problème déjà publié.

Lorsqu'elle estime sa première version suffisamment aboutie, ou qu'elle ne parvient pas à aller plus loin, Alice la soumet à la modération distribuée (scénario 41). Ce n'est qu'après validation par cette modération que le groupe de travail correspondant pourra être ouvert (scénario 14b).

## Acteurs en jeu

- **Alice** : membre de la Coopérative des Tilleuls, auteure du nouveau contenu.
- **Application reteKuneAgi** : application utilisée par Alice pour créer, rédiger et soumettre son document.
- **Dépôt de la communauté** : dépôt contenant notamment la Charte, les modèles de documents et les contenus publiés.

## Prérequis

- Alice est membre de la Coopérative des Tilleuls.
- La Charte définit les modèles de documents de Problème et de Proposition d’Action, les Natures d’Action et la liste des étiquettes disponibles.
- La Charte fixe le nombre maximal de contenus qu'un membre peut soumettre pendant une période glissante de sept jours. La valeur par défaut est de sept contenus.
- Si Alice souhaite créer une Proposition d’Action, au moins un Problème auquel elle pourra la rattacher est déjà publié.

## Étapes du scénario

1. **Vérification du quota de publication**

   Alice souhaite soulever un Problème ou faire une Proposition d’Action.

   Avant de lui permettre de créer un nouveau document, l'application vérifie le nombre de Problèmes et de Propositions d’Action qu'Alice a déjà soumis au cours des sept jours précédents.

   Si ce nombre a atteint la limite fixée par la Charte, l'application l'informe qu'elle ne peut pas soumettre de nouveau contenu pour le moment. Elle lui indique la limite applicable et le motif du refus.

   Si elle n'a pas atteint cette limite, Alice peut poursuivre.

   Cette limite est commune aux Problèmes et aux Propositions d’Action : elle ne dispose pas d'un quota distinct pour chacune de ces catégories.

2. **Choix du type de document et de la Nature d’Action**

   Alice choisit dans l'application si elle souhaite créer :
   - un Problème ;
   - une Proposition d’Action.

   Elle choisit également la Nature d’Action concernée, parmi celles définies dans la Charte.

   L'application récupère dans le dépôt de la communauté le modèle de document correspondant à ces choix.

3. **Rédaction de la première version**

   L'application fournit à Alice une copie du modèle de document correspondant.

   Alice rédige son texte sur son ordinateur ou son téléphone, en répondant aux indications et aux questions du modèle pour l'aider à structurer sa réflexion.

   Selon la nature du document :

   - **Pour un Problème**, le modèle l'aide notamment à décrire la situation jugée négativement, les raisons pour lesquelles elle constitue un problème, les personnes affectées, les causes possibles et, le cas échéant, les éléments permettant de la quantifier.
   - **Pour une Proposition d’Action**, le modèle l'aide notamment à décrire l'action envisagée, les raisons pour lesquelles elle pourrait être efficace, la façon dont elle agirait sur les causes du Problème, les effets et les coûts éventuels, ainsi que les alternatives envisagées et les raisons de leur rejet.

   Alice peut ne remplir que les sections qu'elle estime utiles à ce stade. Sa première version peut donc être très parcellaire.

   Le brouillon est conservé dans sa copie personnelle. Elle peut le modifier librement tant qu'elle ne l'a pas soumis.

4. **Rattachement à un ou plusieurs Problèmes, dans le cas d'une Proposition d’Action**

   Si Alice rédige une Proposition d’Action, elle doit la rattacher à au moins un Problème déjà publié dans la communauté.

   Elle peut la rattacher à plusieurs Problèmes, dans la limite maximale définie par la Charte.

   Cette étape ne s'applique pas à la création d'un Problème.

5. **Association des étiquettes**

   Alice associe à son document une ou plusieurs étiquettes choisies dans la liste prédéfinie par la Charte.

   Ces étiquettes permettront aux autres membres de repérer les contenus correspondant à leurs centres d'intérêt.

   L'application peut éventuellement lui proposer une assistance par intelligence artificielle pour choisir les étiquettes, mais cette assistance n'est pas nécessaire au fonctionnement du processus.

6. **Soumission du document**

   Lorsqu'elle est satisfaite de sa première version, ou lorsqu'elle estime ne plus pouvoir l'améliorer seule, Alice décide de la soumettre.

   L'application signe le document avec sa clé privée et le soumet à la modération distribuée, conformément au scénario 41.

   Cette soumission consomme une unité du quota de contenus d'Alice pour la période glissante de sept jours. Le quota porte sur les soumissions à la modération, et non uniquement sur les contenus qui seront finalement publiés : un contenu refusé a donc également mobilisé la capacité de modération.

   Le contenu n'est pas encore publié et ne peut pas encore donner lieu à l'ouverture d'un groupe de travail.

7. **Modération et suite du processus**

   La modération distribuée est effectuée conformément au scénario 41.

   - Si le contenu est validé, il est publié et l'application peut ouvrir le groupe de travail correspondant, conformément au scénario 14b.
   - Si le contenu est refusé, il est occulté : son existence reste apparente dans le dépôt, mais il n'est plus visible. Les modalités de présentation éventuelle d'une nouvelle version restent celles décrites dans le scénario 41.

## Diagramme de séquence Mermaid

```mermaid id="rka14a"
sequenceDiagram
    actor Alice
    participant App as Application reteKuneAgi
    participant Depot as Dépôt de la communauté

    Alice->>App: Demande de création d'un contenu
    App->>Depot: Consultation des soumissions d'Alice<br/>sur les 7 derniers jours
    Depot-->>App: Nombre de contenus soumis

    alt Quota atteint
        App-->>Alice: Refus temporaire : limite de la Charte atteinte
    else Quota disponible
        App-->>Alice: Autorisation de créer un contenu
        Alice->>App: Choix Problème ou Proposition d'Action<br/>et Nature d'Action
        App->>Depot: Récupération du modèle correspondant
        Depot-->>App: Modèle de document
        App-->>Alice: Présentation du modèle
        Alice->>App: Rédaction de la première version
        opt Proposition d'Action
            Alice->>App: Rattachement à au moins un Problème publié
        end
        Alice->>App: Association des étiquettes
        App->>App: Conservation du brouillon<br/>dans la copie personnelle
        Alice->>App: Décision de soumettre
        App->>App: Signature du document
        App->>Depot: Soumission du contenu à la modération
        Note over App,Depot: Une unité du quota de 7 jours est consommée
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

La limitation du nombre de contenus qu'un membre peut soumettre pendant une période glissante de sept jours vise à prévenir les abus et à protéger la capacité de traitement de la modération distribuée. Elle s'applique à l'ensemble des Problèmes et des Propositions d’Action soumis par ce membre, et non séparément à chaque catégorie.

Trois étapes restent distinctes :
- la création et la soumission de la première version (présent scénario 14a) ;
- la modération distribuée préalable à la publication (scénario 41) ;
- l'ouverture du groupe de travail après validation (scénario 14b).

## Références

- Présentation générale de reteKuneAgi, notamment les sections relatives aux Problèmes, aux Propositions d’Action, aux Natures d’Action et aux étiquettes.
- rKA Analyse, scénario 14a : « Créer la première version d’un Problème ou d’une Proposition d’Action ».
- rKA Glossaire métier : « Charte », « Problème », « Proposition d’Action », « Nature d’Action », « Étiquette », « Copie personnelle ».
- rKA Scénario 41 : « Modérer de façon distribuée un contenu avant sa publication ».
- rKA Scénario 14b : « Ouvrir un groupe de travail ».
- KR Scénario 41 : « Modérer une contribution avant sa publication » (pour le principe général de modération préalable, adapté au fonctionnement de reteKuneAgi).
```
