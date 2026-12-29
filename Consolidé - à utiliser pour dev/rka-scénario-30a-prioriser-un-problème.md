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
titre: 'rKA Scénario 30a : Prioriser un Problème'  
type: document  
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi  
resume: 'Scénario de priorisation d''un Problème publié : Chloé, membre, veut allouer l''un de ses sept Jetons de Priorité au Problème des vélos, mais ils sont tous alloués ; elle doit en reprendre un sur un autre Problème pour l''allouer ici. Allouer ou retirer un jeton, c''est signer ; allouer un jeton et le retirer sont deux opérations signées distinctes, qui peuvent aussi être faites séparément : un membre peut retirer un jeton sans le réallouer immédiatement, ou allouer directement un jeton encore disponible. Les déplacements sont conservés, montrant l''évolution des priorités dans le temps ; les pseudonymes des membres ayant alloué leur Jeton de Priorité au Problème, le numéro d''ordre du jeton alloué, et, pour chaque membre, la liste des Problèmes qu''il a priorisés, sont visibles de tous les autres membres. Les actes stables et leurs remplacements alimentent les vues hachées du scénario 31a.'  
schema_version: 1  
uid: 01M9ZZ7C4MWQ3H8T5R2XD9KNBE  
date_creation: 2026-12-11  
langue: fr  
date_modification: 2026-12-29  
metadata_verifiees: false

---

# **Prioriser un Problème**

## Résumé

Le Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité » a été publié par son groupe de travail et est soumis à la priorisation de la communauté. Chloé veut l'inclure parmi ses priorités, mais ses sept Jetons de Priorité sont tous alloués : elle doit en reprendre un ailleurs pour l'allouer ici. Allouer ou retirer un jeton, c'est signer. Allouer un jeton et le retirer sont deux opérations distinctes, chacune signée et conservée : Chloé peut aussi retirer un jeton sans le réallouer immédiatement, ou allouer directement un jeton encore disponible. Les déplacements sont conservés, ce qui montre l'évolution des priorités dans le temps. Les pseudonymes des membres ayant alloué leur Jeton de Priorité au Problème, ainsi que le numéro d'ordre du Jeton de Priorité du membre alloué à ce Problème, sont visibles de tous les autres membres ; pour chaque membre, la liste des Problèmes auxquels il a alloué ses Jetons de Priorité, avec le numéro du Jeton alloué à chaque Problème, est visible de tous les autres membres.

Les allocations et les retraits portent des identifiants stables. Les vues utilisées par le scénario 31a contiennent les actes courants et les références de remplacement, sérialisés et hachés selon [[rKA Dossiers de calcul et seuils entiers]]. Ce scénario ne définit aucun seuil local.

## Acteurs en jeu

- **Chloé** : la membre qui priorise le Problème.
- **Application reteKuneAgi** : affiche les Problèmes publiés et leurs Jetons de Priorité, prépare les fichiers signés.
- **Dépôt de communauté** : porte les Problèmes publiés et les jetons qui leur sont alloués.
- **Vérificateur** : contrôle, au moyen de scripts hors dépôts, que les règles d'allocation et de retrait des jetons sont respectées.

## Prérequis

- Chloé est membre de la Coopérative des Tilleuls (scénarios 2, puis 3a ou 3b).
- Le Problème a été publié par son groupe de travail (scénario 21) et validé par le contrôle de conformité (scénario 47).
- La charte donne à chaque membre sept Jetons de Priorité (valeur par défaut du Glossaire métier).

## Étapes du scénario

1. Chloé ouvre le Problème publié et veut y allouer un Jeton de Priorité.
2. L'application constate que ses sept Jetons de Priorité sont tous alloués et affiche les sept Problèmes qui les portent.
3. Chloé choisit de reprendre le jeton alloué à un Problème qui l'intéresse moins.
4. L'application crée deux fichiers signés par Chloé, un par opération : le retrait du premier jeton et l'allocation du nouveau au Problème des vélos. Chaque fichier porte un identifiant stable et, s'il remplace un acte, la référence de cet acte. Les deux opérations sont indépendantes : Chloé peut s'arrêter au retrait, le jeton retiré redevient alors disponible pour une allocation ultérieure, et, si l'un de ses jetons était disponible, elle aurait pu faire l'allocation seule.
5. Elle les propose au dépôt de communauté.
6. Le Vérificateur contrôle que chaque fichier est bien signé par Chloé, que le jeton concerné lui appartient et se trouve dans l'état que l'opération suppose, alloué au Problème d'où on le retire ou disponible avant l'allocation ; il contrôle aussi que Chloé n'a jamais plus de sept jetons alloués et qu'elle n'en a qu'un sur ce Problème.
7. Les compteurs de Jetons de Priorité des deux Problèmes sont recalculés par chaque application.
8. Le jeton porte le pseudonyme de Chloé et le numéro d'ordre du Jeton de Priorité qu'elle a alloué au Problème : ces informations sont visibles de tous les autres membres, ainsi que, pour chaque membre, la liste des Problèmes auxquels il a alloué ses Jetons de Priorité, avec le numéro du Jeton alloué à chacun.
9. Les déplacements sont conservés, ce qui montre l'évolution des priorités dans le temps. Les Jetons de Priorité alloués au Problème seront restitués à leurs propriétaires si une Proposition d'Action qui y répond est sélectionnée (scénario 31a).

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Ch as Chloé
    participant A as Application reteKuneAgi
    participant C as Dépôt de communauté
    participant V as Vérificateur
    Ch->>A: Veut allouer un Jeton de Priorité au Problème
    A->>Ch: Sept jetons alloués, lequel reprendre ?
    Ch->>A: Choisit le jeton à reprendre
    A->>A: Signe le retrait et l'allocation
    A->>C: Propose les deux fichiers
    C->>V: Demande le contrôle
    V-->>C: Plafond de sept respecté, un seul jeton sur ce Problème
    C-->>Ch: Priorité enregistrée, jeton visible de tous
```

Ce diagramme illustre la rupture avec KuneReti : là-bas, le jeton était un soutien (ou une opposition), dont la courbe saisonnière serait lue plus tard par le comité de pilotage, qui rendait seul un avis en feu tricolore (scénario 31 de KuneReti) ; ici, le Jeton de Priorité ne soutient pas, il priorise un Problème publié parmi tous, et personne n'arbitre à la place des membres : le seuil de la charte et le Jugement Majoritaire (scénarios 30b et 31a) font la sélection. L'astuce sociale conservée de Nova-Ideo reste la rareté : sept jetons seulement, qui obligent à arbitrer, chaque déplacement étant signé et conservé, ce qui montre l'évolution des priorités dans le temps. Le retrait et l'allocation restent toutefois deux opérations indépendantes : un membre peut reprendre un jeton sans avoir déjà choisi le Problème qui le recevra, ou allouer un jeton encore disponible sans rien retirer ; l'histoire de Chloé, où les sept jetons sont déjà alloués, enchaîne les deux en un transfert. La transparence est totale : le pseudonyme de chaque membre ayant alloué un jeton, le numéro d'ordre du jeton alloué, et la liste des Problèmes priorisés par chaque membre sont visibles de tous, là où un serveur aurait pu ne montrer que des compteurs ; chaque application recalcule les compteurs à partir des fichiers signés, sans y croire sur parole.

Cas d'utilisation : « Soutenir et sélectionner ». Retour à l'analyse : [[rKA Analyse]].