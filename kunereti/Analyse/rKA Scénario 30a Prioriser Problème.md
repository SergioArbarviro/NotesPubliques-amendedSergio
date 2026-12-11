---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 30a — Prioriser un Problème'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - reteKuneAgi
resume: 'Un membre peut retirer un Jeton de Priorité d’un Problème auquel il était affecté et le rendre disponible, puis éventuellement l’affecter à un autre Problème. Il peut également affecter directement un jeton encore disponible. Chaque retrait et chaque affectation constituent une opération distincte, signée et conservée dans l’historique.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Prioriser un Problème

## Résumé

Le Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité » a été publié dans la communauté. Chloé souhaite le faire figurer parmi les Problèmes auxquels elle accorde le plus d'importance.

Elle dispose de sept Jetons de Priorité. Certains sont déjà affectés à des Problèmes, tandis que d'autres peuvent être encore disponibles.

Chloé peut effectuer deux opérations distinctes :

- **Retirer un jeton** d'un Problème auquel il était affecté. Le jeton redevient alors disponible.
- **Affecter un jeton disponible** à un Problème publié.

Ces opérations peuvent être réalisées indépendamment ou successivement. Un transfert d'un Problème A vers un Problème B consiste donc à retirer d'abord le jeton du Problème A, puis à l'affecter au Problème B.

Chaque Jeton de Priorité est identifié individuellement. Chaque retrait et chaque affectation constituent une opération signée par le membre qui détient le jeton. Les opérations antérieures ne sont pas effacées : les retraits et les affectations successifs sont conservés dans l'historique.

Les Jetons de Priorité expriment exclusivement un soutien positif à la priorité de résolution d'un Problème. Ils ne permettent pas de s'opposer à un Problème ni de le rejeter.

## Acteurs en jeu

- **Chloé** : membre de la communauté, qui souhaite modifier l'affectation de ses Jetons de Priorité.
- **Application rKA** : présente les Problèmes et les affectations de jetons, prépare et signe les opérations à la demande de Chloé.
- **Dépôt de communauté** : conserve les affectations de Jetons de Priorité, leur historique et les informations permettant de calculer les priorités des Problèmes.
- **Vérificateur logiciel** : contrôle la validité des opérations.

## Prérequis

- Chloé est membre de la communauté.
- Le Problème auquel elle souhaite affecter un jeton a été publié et est accessible dans le dépôt de communauté.
- Chloé dispose du nombre de Jetons de Priorité défini par la Charte (sept par défaut).
- Les affectations actuelles de ses jetons sont enregistrées dans le dépôt de communauté.

## Étapes du scénario

1. **Consulter les Problèmes publiés**

   Chloé ouvre l'application et consulte les Problèmes publiés dans la communauté.

   Elle sélectionne le Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité », auquel elle souhaite éventuellement affecter un Jeton de Priorité.

   L'application lui présente le nombre de Jetons de Priorité actuellement affectés à ce Problème et les pseudonymes des membres qui les ont apportés, avec le numéro d'ordre de chacun de leurs jetons.

2. **Consulter ses propres Jetons de Priorité**

   Chloé demande à consulter ses propres Jetons de Priorité.

   L'application lui présente la liste de ses jetons, en indiquant pour chacun :
   - son numéro ;
   - le Problème auquel il est actuellement affecté, le cas échéant ;
   - s'il est disponible, c'est-à-dire non affecté à un Problème.

   Chloé peut ainsi identifier les jetons qu'elle pourrait retirer d'un Problème ou ceux qu'elle peut directement affecter à un nouveau Problème.

3. **Retirer un Jeton de Priorité d'un Problème (opération facultative)**

   Si Chloé estime qu'un Problème auquel elle avait affecté un jeton ne mérite plus autant de priorité, elle peut décider de retirer ce jeton.

   Elle sélectionne le Problème concerné et le jeton qu'elle souhaite en retirer.

   L'application prépare un fichier signé par Chloé qui enregistre le retrait de ce jeton du Problème.

   Le dépôt de communauté et le vérificateur logiciel contrôlent notamment :
   - que le fichier est correctement signé par Chloé ;
   - que le jeton appartient bien à Chloé ;
   - que ce jeton est effectivement affecté au Problème dont le retrait est demandé.

   Si les contrôles sont satisfaisants, le retrait est enregistré. Le jeton redevient disponible pour une affectation ultérieure.

   Chloé peut s'arrêter à cette opération : elle n'est pas obligée de réaffecter immédiatement le jeton à un autre Problème.

4. **Affecter un Jeton de Priorité à un Problème (opération facultative)**

   Chloé peut affecter un jeton disponible au Problème qu'elle souhaite désormais prioriser.

   Elle sélectionne le Problème concerné et le jeton disponible qu'elle souhaite lui affecter.

   L'application prépare un fichier signé par Chloé qui enregistre cette affectation.

   Le dépôt de communauté et le vérificateur logiciel contrôlent notamment :
   - que le fichier est correctement signé par Chloé ;
   - que le jeton appartient bien à Chloé ;
   - que le jeton n'est pas déjà affecté à un autre Problème ;
   - que le Problème concerné est publié.

   Si les contrôles sont satisfaisants, l'affectation est enregistrée.

   Chloé peut affecter un jeton qui était déjà disponible avant le début du scénario, ou un jeton qu'elle vient de retirer d'un autre Problème à l'étape précédente.

5. **Actualiser les priorités**

   Après chaque opération acceptée, le dépôt de communauté conserve le fichier signé correspondant, sans supprimer les opérations antérieures de l'historique.

   Les applications recalculent le nombre de Jetons de Priorité actuellement affectés aux Problèmes concernés :
   - un retrait diminue d'un jeton le nombre affecté au Problème concerné ;
   - une affectation augmente d'un jeton le nombre affecté au Problème concerné.

   Les listes des affectations visibles par les membres sont actualisées. Elles indiquent notamment le pseudonyme de Chloé et le numéro du jeton concerné.

6. **Consulter l'évolution des priorités**

   Chloé peut consulter la répartition actuelle des Jetons de Priorité entre les Problèmes publiés.

   Elle peut également retrouver l'historique des retraits et des affectations de ses jetons. Cet historique permet de suivre l'évolution des priorités exprimées par les membres au fil du temps.

   Les Problèmes ayant reçu le plus grand nombre de Jetons de Priorité apparaissent en tête du classement.

## Diagramme de séquence Mermaid

```mermaid id="p30ap1"
sequenceDiagram
    participant Ch as Chloé
    participant A as Application rKA
    participant C as Dépôt de communauté
    participant V as Vérificateur

    Ch->>A: Consulte les Problèmes publiés
    A->>C: Consulte les affectations de Jetons de Priorité
    C-->>A: Renvoie les affectations et les compteurs
    A-->>Ch: Présente les Problèmes et leurs priorités
    Ch->>A: Consulte ses propres jetons
    A->>C: Recherche les affectations de Chloé
    C-->>A: Renvoie ses jetons et leurs affectations
    A-->>Ch: Présente les jetons affectés et disponibles

    opt Retrait d'un jeton
        Ch->>A: Choisit un jeton à retirer d'un Problème
        A->>A: Prépare et signe le retrait
        A->>C: Soumet le retrait signé
        C->>V: Demande le contrôle du retrait
        V->>V: Vérifie signature, propriété et affectation
        V-->>C: Valide ou rejette le retrait
        C->>C: Enregistre le retrait dans l'historique
        C->>C: Rend le jeton disponible
    end

    opt Affectation d'un jeton disponible
        Ch->>A: Choisit un jeton disponible et un Problème
        A->>A: Prépare et signe l'affectation
        A->>C: Soumet l'affectation signée
        C->>V: Demande le contrôle de l'affectation
        V->>V: Vérifie signature, propriété et disponibilité
        V-->>C: Valide ou rejette l'affectation
        C->>C: Enregistre l'affectation dans l'historique
        C->>C: Actualise les affectations et les compteurs
    end

    C-->>A: Communique les opérations acceptées
    A-->>Ch: Présente les priorités actualisées
```

Ce scénario permet à chaque membre d'exprimer et de faire évoluer ses priorités en affectant un nombre limité de jetons aux Problèmes publiés. La possibilité de retirer un jeton sans devoir immédiatement l'affecter ailleurs permet à un membre de revoir ses priorités sans avoir nécessairement déjà choisi un autre Problème à soutenir. La possibilité d'affecter un jeton disponible permet également de soutenir un nouveau Problème sans devoir en retirer un autre.

Les Jetons de Priorité expriment uniquement une appréciation positive : ils indiquent les Problèmes auxquels les membres souhaitent accorder davantage d'attention. Aucun mécanisme de rejet ou d'opposition n'est associé à ces jetons.

## Points restant à préciser

- **Concurrence des opérations :** les règles de traitement de deux opérations concurrentes portant sur un même jeton restent à préciser.

## Références

- Présentation générale de reteKuneAgi, notamment § 4.2.2 « Sélection et regroupement des Problèmes » et § 5.11 « La sélection des Problèmes ou des Propositions d'Action ».
- rKA Analyse, scénarios 30a, 30b et 31.
- rKA Glossaire métier : *Jeton de Priorité*, *Membre*, *Problème*.
- KuneReti, scénario 30 — « Soutenir ou rejeter une proposition » (source d'inspiration pour le mécanisme de gestion des jetons, mais dont la logique de soutien et d'opposition n'est pas reprise dans reteKuneAgi).
