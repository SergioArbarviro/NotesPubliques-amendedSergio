---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 22 — Dupliquer une proposition'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - cryptographie
  - reteKuneAgi
resume: 'Scénario de duplication du dépôt d’un groupe de travail : copie du contenu et de son historique, conservation de la paternité des contributions, création d’un nouveau groupe indépendant et recensement de son dépôt dans la communauté.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Dupliquer une proposition

## Résumé

Fatou ne partage pas l'orientation prise par le groupe de travail autour du Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité ». Elle n'est pas parvenue à convaincre les autres participants de retenir ses amendements en faveur des vélos-cargos et des tricycles couchés.

Plutôt que de poursuivre un travail collectif dont elle ne partage plus l'orientation, elle duplique le dépôt du groupe, avec son historique, et ouvre un nouveau groupe de travail concurrent. Le groupe d'origine poursuit son propre travail sans être modifié ni perturbé par cette opération.

Les deux groupes disposent ainsi de dépôts indépendants et peuvent faire évoluer séparément leurs propositions. Les contenus issus de ces travaux pourront ensuite être soumis à la communauté.

## Acteurs en jeu

- **Fatou** : membre qui souhaite dupliquer le dépôt d'un groupe de travail.
- **L'application reteKuneAgi** : elle effectue la copie, crée le nouveau dépôt et le fait recenser dans le dépôt de communauté.
- **Le dépôt du groupe d'origine** : dépôt dont le contenu et l'historique sont copiés.
- **Le nouveau dépôt de groupe** : copie indépendante à partir de laquelle le nouveau groupe de travail est constitué.
- **Le dépôt de communauté** : il recense le nouveau groupe de travail.

## Prérequis

- Fatou est membre de la communauté dans laquelle le nouveau groupe de travail sera constitué.
- Fatou dispose d'une place disponible parmi les groupes de travail auxquels elle peut participer (cinq au maximum par défaut).
- Le dépôt du groupe d'origine est accessible en lecture à Fatou.
- Le dépôt d'origine contient un Problème ou une Proposition d’Action, ainsi que l'historique du travail collectif correspondant.
- Le groupe d'origine peut être encore actif ou avoir été clos : son dépôt reste disponible pour être dupliqué.

## Étapes du scénario

1. **Choisir de dupliquer le dépôt d'un groupe de travail.**

   Fatou consulte le Problème ou la Proposition d’Action sur lequel travaille le groupe d'origine et choisit de partir d'une copie de son dépôt.

   Cette opération lui permet de poursuivre le travail dans un nouveau groupe, sans avoir à modifier le dépôt d'origine ni à obtenir l'accord de ses participants.

2. **Copier le dépôt du groupe d'origine.**

   L'application crée une copie intégrale du dépôt, avec son historique.

   La copie comprend notamment :
   - les différentes versions du Problème ou de la Proposition d’Action ;
   - les fichiers des sections du document ;
   - les amendements et leur historique ;
   - les traces des votes et des décisions conservées dans le dépôt ;
   - les contributions et leur historique de paternité.

   La paternité de chaque contribution reste attribuée à son auteur d'origine. La duplication ne transforme donc pas Fatou en auteure des contributions antérieures.

3. **Créer un nouveau dépôt de groupe indépendant.**

   L'application crée une notice propre au nouveau dépôt, avec un nouvel identifiant.

   Cette notice référence le dépôt d'origine ainsi que la version précise du document à partir de laquelle la duplication a été effectuée.

   Le nouveau dépôt est indépendant du dépôt d'origine : les modifications ultérieures apportées à l'un ne modifient pas l'autre.

4. **Constituer le nouveau groupe de travail.**

   Fatou devient la première participante du nouveau groupe de travail.

   Les autres participants du groupe d'origine ne sont pas automatiquement inscrits dans le nouveau groupe. Ils pourront le rejoindre s'ils le souhaitent, selon les modalités du scénario 15.

   Les scrutins en cours dans le groupe d'origine ne sont pas transférés comme scrutins actifs dans le nouveau groupe. Les traces historiques conservées dans la copie restent consultables, mais les décisions à prendre dans le nouveau groupe relèvent de ses propres participants.

5. **Définir les modalités de fonctionnement du nouveau groupe.**

   Fatou définit les caractéristiques du nouveau groupe selon les règles décrites dans le scénario 14b, notamment :
   - le contrôle de composition du groupe (a priori, a posteriori, ou les deux) ;
   - le mode d'écriture collaborative ;
   - la durée de la première itération.

   Le nouveau groupe attend ensuite l'arrivée d'autres participants. Il devient actif lorsque son quorum est atteint, conformément aux règles décrites dans le scénario 14b.

6. **Publier et recenser le nouveau dépôt.**

   L'application publie le nouveau dépôt selon les modalités habituelles de création d'un groupe de travail et le fait recenser dans le dépôt de communauté.

   Le dépôt d'origine reste inchangé et continue d'être utilisé par son groupe de travail, si celui-ci est encore actif.

7. **Rendre visibles les deux propositions concurrentes.**

   Le dépôt de communauté référence désormais les deux groupes de travail et leurs dépôts respectifs.

   Le lien entre les deux dépôts permet d'identifier leur origine commune et la version du document dont le nouveau groupe est parti.

   Les deux groupes poursuivent indépendamment leur travail. Leurs propositions pourront être soumises aux procédures de publication, de priorisation ou de jugement de la communauté, selon qu'il s'agit d'un Problème ou d'une Proposition d’Action.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant F as Fatou
    participant A as Application rKA
    participant O as Dépôt du groupe d'origine
    participant N as Nouveau dépôt de groupe
    participant C as Dépôt de communauté

    F->>A: Choisit de dupliquer le dépôt
    A->>O: Récupère le dépôt et son historique
    O-->>A: Transmet les fichiers et l'historique
    A->>N: Crée la copie indépendante
    A->>N: Crée une nouvelle notice avec référence à l'origine
    A->>N: Inscrit Fatou comme première participante
    F->>A: Définit les modalités du nouveau groupe
    A->>C: Publie et recense le nouveau groupe
    C-->>F: Confirme le recensement
    Note over O,N: Les deux dépôts évoluent indépendamment
```

## Conclusion

La duplication permet à un membre de reprendre un travail collectif existant et de lui donner une orientation différente, sans bloquer ni perturber le groupe d'origine.

La copie conserve le contenu et l'historique du dépôt, notamment la paternité des contributions antérieures. En revanche, elle constitue un nouveau groupe de travail : les anciens participants ne sont pas automatiquement inscrits et les scrutins en cours ne sont pas transférés.

Les deux groupes peuvent ainsi poursuivre leur travail en parallèle et produire des propositions concurrentes, qui pourront être soumises à l'appréciation de la communauté.

## Références

- Présentation générale de reteKuneAgi :
  - § 5.2 — Le fork des contenus ;
  - § 5.4 — Les groupes de travail ;
  - § 5.7 — Le travail par itérations.
- rKA Analyse :
  - Scénario 01b — Fonder une communauté à partir d'une communauté existante ;
  - Scénario 14b — Ouvrir un groupe de travail ;
  - Scénario 15 — Rejoindre ou quitter un groupe de travail ;
  - Scénario 21 — Clore l'itération : publier ou continuer ;
  - Scénario 22 — Dupliquer une proposition ;
  - Scénario 23 — Fusionner deux Problèmes concurrents ;
  - Scénario 46b — Constater l'inactivité d'un groupe.
- rKA Glossaire métier :
  - Dépôt ;
  - Copie personnelle (fork) ;
  - Problème ;
  - Proposition d’Action ;
  - Groupe de travail ;
  - Participant ;
  - Itération.
- KuneReti :
  - Scénario 22 — Dupliquer une proposition.
