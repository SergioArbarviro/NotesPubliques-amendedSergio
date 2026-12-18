---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 41 — Modérer de façon distribuée un contenu avant sa publication'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - decentralisation
  - reteKuneAgi
resume: 'Un Problème ou une Proposition d’Action soumis par un membre est relu avant publication par trois membres tirés au sort. Ceux-ci vérifient uniquement le respect des personnes et de la Charte. Le contenu est publié en l’absence de majorité d’avis défavorables ; tout avis défavorable doit être motivé par la citation du passage concerné et de la règle enfreinte.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# rKA Scénario 41 — Modérer de façon distribuée un contenu avant sa publication

## Résumé

La Charte de la Coopérative des Tilleuls prévoit que tout nouveau contenu est modéré avant d'être affiché aux membres de la communauté.

Le Problème ou la Proposition d’Action soumis par Alice est examiné par trois membres tirés au sort de façon vérifiable. Ils ne jugent ni le fond, ni la pertinence, ni la qualité du contenu : ils vérifient seulement le respect des personnes et de la Charte.

Chaque modérateur dépose un avis signé, favorable ou défavorable. Un avis défavorable doit citer le passage concerné et la disposition de la Charte qui n'est pas respectée.

À l'échéance fixée par la Charte, ou dès que les trois modérateurs ont répondu, le contenu est refusé si une majorité des avis exprimés est défavorable. Dans tous les autres cas, y compris si aucun modérateur ne s'est prononcé, il est publié.

## Acteurs en jeu

- **Alice** : membre qui a soumis le Problème ou la Proposition d’Action.
- **Trois modérateurs** : membres de la communauté désignés par tirage au sort vérifiable.
- **Application rKA** : organise la modération, recueille les avis et applique le résultat.
- **Dépôt de la communauté** : conserve le contenu soumis, les avis et le résultat de la modération.

## Prérequis

- La Charte de la communauté active l'option de modération avant publication.
- La Charte fixe le nombre de modérateurs — trois dans ce scénario — et la durée de la procédure.
- Alice a créé un Problème ou une Proposition d’Action et l'a soumis à publication selon le scénario 14a.
- Le contenu n'a pas encore été rendu accessible aux membres de la communauté comme contenu publié.

## Étapes du scénario

1. **Soumission à la modération**

   Alice soumet son contenu à publication selon le scénario 14a. L'application enregistre cette soumission et déclenche la procédure de modération avant publication.

   Tant que la modération n'est pas achevée, le contenu n'est pas affiché aux membres de la communauté comme contenu publié.

2. **Désignation des modérateurs**

   L'application désigne trois membres par tirage au sort vérifiable, à l'exclusion d'Alice, auteure du contenu.

   Le tirage peut être refait par les membres de la communauté à partir de la valeur publique imprévisible utilisée pour le calcul.

3. **Notification des modérateurs**

   Les applications des trois membres désignés leur signalent qu'un contenu leur est soumis pour modération et leur indiquent l'échéance fixée par la Charte.

   Un rappel leur est adressé avant cette échéance.

4. **Examen du contenu**

   Chaque modérateur prend connaissance du contenu et vérifie uniquement :
   - le respect des personnes ;
   - le respect de la Charte.

   Il ne se prononce pas sur le fond du Problème ou de la Proposition d’Action, ni sur sa pertinence ou sa qualité.

5. **Dépôt des avis**

   Chaque modérateur peut déposer un avis signé :
   - **conforme**, s'il estime que le contenu respecte les personnes et la Charte ;
   - **non conforme**, s'il estime qu'une disposition n'est pas respectée.

   Un avis non conforme n'est recevable que s'il cite précisément :
   - l'extrait du contenu concerné ;
   - la disposition de la Charte à laquelle cet extrait contrevient.

6. **Clôture et décision**

   La procédure prend fin :
   - à l'échéance fixée par la Charte ;
   - ou dès que les trois modérateurs ont déposé leur avis.

   Le contenu est refusé si la majorité des avis exprimés est défavorable. Il est publié dans tous les autres cas, notamment :
   - si les avis favorables sont majoritaires ;
   - si les avis exprimés ne font pas apparaître de majorité défavorable ;
   - si aucun modérateur ne s'est prononcé à l'échéance.

7. **Enregistrement et notification du résultat**

   L'application enregistre le résultat de la modération et les avis signés dans le dépôt de la communauté.

   Les avis sont présentés avec le pseudonyme de leur auteur. Ils restent associés au contenu et peuvent être vérifiés par les membres de la communauté.

   Alice est informée du résultat. En cas de refus, elle reçoit les avis défavorables et les motifs correspondants.

8. **Conséquences du résultat**

   - **Si le contenu est publié :** l'application poursuit le processus en ouvrant le groupe de travail correspondant, selon le scénario 14b.
   - **Si le contenu est refusé :** il n'est pas affiché comme contenu publié, mais son existence et les traces de la procédure restent dans l'historique du dépôt. Alice peut préparer une nouvelle version et la soumettre à nouveau selon le scénario 14a.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant A as Alice
    participant D as Dépôt de communauté
    participant App as Application rKA
    participant M as Trois modérateurs

    A->>App: Soumet le contenu à publication (scénario 14a)
    App->>D: Enregistre la soumission à modération
    Note over D: Le contenu n'est pas encore publié

    App->>App: Tire au sort trois modérateurs
    App-->>M: Notifications et échéance
    App-->>M: Rappel avant l'échéance

    M->>D: Dépose chacun un avis signé
    Note over M: Avis défavorable motivé par le passage et la règle concernés

    alt Les trois avis sont déposés
        App->>App: Examine les avis exprimés
    else L'échéance est atteinte
        App->>App: Examine les avis reçus
    end

    alt Majorité des avis exprimés défavorable
        App->>D: Enregistre le refus et les avis
        D-->>A: Notifie le refus et ses motifs
        Note over D: Contenu non publié, historique conservé
    else Pas de majorité défavorable
        App->>D: Enregistre la validation et les avis
        D-->>A: Notifie la publication
        App->>D: Ouvre le groupe de travail (scénario 14b)
    end
```

## Conclusion

La modération distribuée permet à la communauté de contrôler les contenus avant leur publication sans confier cette décision à une autorité centrale. Trois membres tirés au sort examinent chaque contenu, mais leur rôle est limité au respect des personnes et de la Charte : ils ne jugent pas son fond.

Le mécanisme privilégie la possibilité de s'exprimer : le silence des modérateurs ne bloque pas la publication. Seule une majorité d'avis défavorables entraîne le refus du contenu, et tout avis défavorable doit être précisément motivé.

Les avis sont publics et attribués à leurs auteurs par leur pseudonyme. La modération avant publication est distincte du signalement, qui intervient après qu'un contenu a été publié.

## Points restant à préciser

1. **Clôture sans horloge centrale :** comment déterminer de manière univoque et incontestable l'échéance de la procédure lorsque la communauté ne dispose pas de serveur de temps central ? En l'absence de réponse, la fin de la procédure ne peut pas être déterminée de façon certaine lorsque tous les modérateurs n'ont pas répondu.

## Références

- **Présentation générale de reteKuneAgi** : organisation des dépôts, fonctionnement réparti, signatures et processus.
- **rKA Analyse** :
  - Scénario 14a — Créer la première version d’un Problème ou d’une Proposition d’Action.
  - Scénario 41 — Modérer de façon distribuée un contenu avant sa publication.
  - Scénario 14b — Ouvrir un groupe de travail.
- **rKA Glossaire métier** : Modération avant publication, Avis, Tirage au sort vérifiable, Charte, Vérificateur, Processus, Transition.
- **KuneReti Scénario 41 — Modérer une contribution avant sa publication** : scénario générique dont est adapté le présent scénario.