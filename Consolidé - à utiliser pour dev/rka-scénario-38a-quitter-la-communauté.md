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
titre: 'rKA Scénario 38a : Quitter la communauté'  
type: document  
themes:
- genie-logiciel
- scenarios
- gouvernance
- cryptographie
- kuneagi  
resume: 'Scénario de démission d''un membre : demande signée, délai de réflexion, confirmation, révocation de la clé avec enregistrement de la date de sortie, perte du statut d''autorité du dépôt de la communauté, sortie des groupes, retrait des jetons, historique attribué au pseudonyme et, en mode d''admission robuste, quarantaine appliquée par le hashcode du triplet identifiant. La démission versionne la liste des membres et préserve les dossiers clos.'  
schema_version: 1  
uid: 01M9ZEGR40NFK6P4WP2YXTJ2CT  
date_creation: 2026-12-05  
langue: fr  
date_modification: 2026-12-29  
metadata_verifiees: false
---

# **Quitter la communauté**

## Résumé

Bob quitte la Coopérative des Tilleuls. Il confirme sa démission après un délai de réflexion \[au terme de la durée fixée par la charte / *lors de son deuxième passage sur l'interface de démission*\] ; sa clé est révoquée, il perd son statut d'autorité du dépôt de la communauté, il sort de ses groupes et ses jetons sont retirés. Ce qu'il a écrit reste attribué à son pseudonyme : un historique signé et copié ne s'efface pas. En mode d'admission robuste, une quarantaine l'empêche de revenir aussitôt sous une identité vierge et un nouveau pseudonyme, ou avec le même pseudonyme; en mode léger, il est impossible de la faire respecter.

La démission produit une nouvelle version canonique de la liste des membres et une nouvelle empreinte, selon [[rKA Dossiers de calcul et seuils entiers]]. Les bulletins des scrutins clos et leurs dossiers restent inchangés. Pour les scrutins ouverts, l'exclusion des bulletins de Bob est appliquée avant de figer leur vue des actes. Les nouveaux scrutins et les calculs qui reconstruisent leur vue à chaque évaluation, comme le scénario 31a, utilisent la nouvelle liste, qui ne comprend plus Bob parmi les membres susceptibles de voter. Un scrutin qui fige son corps électoral à l'ouverture, comme le scénario 05, conserve son dénominateur `M` ; le retrait des bulletins de Bob modifie seulement sa mesure `X`.

## Acteurs en jeu

- **Bob** : le membre qui démissionne.
- **Application reteKuneAgi** : dépose la demande signée, enregistre la confirmation et révocationne la clé.
- **Dépôt de communauté** et **dépôts des groupes** de Bob.
- **Groupes de travail de Bob** : prennent acte de son départ et, le cas échéant, admettent la première personne de leur liste d'attente (scénario 15).
- **Autorité** : fusionne la démission dans les dépôts.
- **Vérificateur** : les scripts de contrôle, hébergés hors des dépôts, qui contrôlent la légalité de la transition avant la fusion.

## Prérequis

- Bob est membre de la Coopérative des Tilleuls (scénario 2, puis 3a ou 3b) ; en mode robuste, son enregistrement dans la liste des membres porte le hashcode de son triplet identifiant.
- La charte fixe le mode de confirmation de la démission \[au terme d'une durée fixée par la charte, repérée grâce à l'horloge centrale / *lors du deuxième passage de Bob sur l'interface de démission*\] et la durée de la quarantaine (180 jours par défaut, valeur du Glossaire métier).
- Bob a été prévenu, à son admission, que ses publications ne pourraient pas être effacées.

## Étapes du scénario

1. Bob choisit « Quitter la communauté » dans l'application. Elle lui présente les conséquences de sa décision, ce qui va se passer et ce qui ne peut pas être défait : la révocation de sa clé, son retrait des groupes de travail, le retrait de ses Jetons de Priorité, ses écrits qui resteront attribués à son pseudonyme, et ses bulletins des scrutins déjà clos qui resteront comptés.
2. L'application dépose dans le dépôt de communauté une demande de démission signée. Bob dispose du délai de réflexion pour changer d'avis ; sans confirmation \[au terme de la durée fixée par la charte / *lors de son deuxième passage sur l'interface de démission*\], la demande est annulée et rien d'autre n'est écrit.
3. Bob confirme sa démission. Le vérificateur contrôle la légalité de la transition, puis une autorité la fusionne dans le dépôt : la fiche de Bob passe à l'état `resigned`, sa clé publique est révoquée, avec la date, et, en mode d'admission robuste, son enregistrement dans la liste des membres reçoit la date à laquelle il a démissionné de la communauté et l’information qu’il est démissionnaire. En quittant la communauté, Bob perd son statut d'autorité du dépôt de la communauté.
4. Il est retiré de ses groupes de travail; la première personne de chaque liste d'attente, si elle existe, prend sa place selon les règles de contrôle de la composition choisies par le groupe (scénario 15).
5. Ses Jetons de Priorité, dont le nombre est fixé par la charte de la communauté, sont retirés. Ses bulletins des scrutins déjà clos restent comptés ; ceux des scrutins ouverts sont écartés.
6. Ses contributions, messages et amendements restent dans l'historique, attribués à son pseudonyme, que les applications affichent désormais comme « ancien membre » : un historique signé et copié ne s'efface pas.
7. En mode d'admission robuste, la quarantaine (définie par la Charte, 180 jours par défaut d’après le Glossaire métier) s'ouvre : pendant ce délai, les deux propositions du scénario 3b refusent le retour de Bob — la proposition A, parce que le hashcode de son triplet identifiant figure dans la liste des membres existants ou ayant quitté la communauté depuis une durée inférieure ou égale à la durée de quarantaine ; la proposition B, parce que la date de démission est enregistrée dans son enregistrement et que la durée écoulée depuis cette date est inférieure ou égale à la durée de la quarantaine. Lorsque la durée écoulée depuis sa démission est strictement supérieure à la durée de la quarantaine, Bob peut revenir sur son propre enregistrement, par la proposition B, avec son pseudonyme, ou avec un nouveau pseudonyme et une nouvelle identité, par la proposition A. L'examen est automatique, les vérificateurs d'identité n'ont pas à le mener. En mode léger, la communauté ne conserve aucune donnée permettant de faire respecter une quarantaine : Bob peut se réinscrire immédiatement sous un autre pseudonyme (scénario 3a).
8. Si l'Annuaire Distribué est actif, les substitutions de ses membres « amont » et « aval » suivent le scénario 38b ; Bob n'est pas notifié, sa clé étant révoquée.
9. L'application de Bob lui indique que sa démission est enregistrée. Bob supprime l'application ; ses clés privées disparaissent avec elle.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant B as Bob
    participant A as Application reteKuneAgi
    participant C as Dépôt de communauté
    participant G as Dépôts des groupes
    participant U as Autorité
    B->>A: Demande à quitter la communauté
    A->>C: Dépose la demande de démission signée
    B->>A: Confirme après le délai de réflexion
    U->>C: Fusionne la transition contrôlée par le vérificateur
    C->>C: Fiche à resigned, clé révoquée, date de sortie enregistrée, statut d'autorité perdu
    C->>C: Retire les Jetons de Priorité
    C-->>G: Bob sort de ses groupes
    G->>G: Promeut les listes d'attente (scénario 15)
    C-->>B: Démission enregistrée (quarantaine si mode robuste)
```

Ce diagramme illustre la démission en deux temps de KuneAgi, transposée dans reteKuneAgi : la demande signée, le délai de réflexion, puis la confirmation, qui seule déclenche la révocation. Il met au jour la difficulté la plus sérieuse du projet face au droit à l'effacement : KuneAgi réattribuait les contenus à « Anonyme » et effaçait l'identité au terme de la quarantaine ; reteKuneAgi, comme KuneReti, ne peut que rompre le lien entre le pseudonyme et la personne, puisqu'il ne stocke aucune identité, et la confrontation de cette règle aux législations sur la protection des données reste à faire. Là où KuneReti laissait en suspens le respect de la quarantaine sans registre d'identités, reteKuneAgi le résout en mode robuste : c'est la machine qui l'applique, par le hashcode de l'enregistrement de Bob, qui fait échouer la proposition A du scénario 3b, et par la date de démission enregistrée, qui fait échouer la proposition B tant que la durée écoulée n'est pas strictement supérieure à la durée de la quarantaine, et non les vérificateurs d'identité, qui n'ont pas à rechercher les comptes multiples ; lorsque la durée écoulée depuis sa démission est strictement supérieure à la durée de la quarantaine, revenir sur son propre enregistrement, par la proposition B, redevient possible, de même que le retour sous une identité vierge , avec un nouveau pseudonyme (proposition A). En mode léger, la quarantaine disparaît avec le moyen de la faire respecter : c'est le prix de l'absence de toute donnée d'identité, symétrique de la vulnérabilité aux comptes multiples (scénario 3a). Ce départ est aussi le pendant du scénario 04b : la date enregistrée dans la liste des membres sert au calcul de la quarantaine dans les procédures d'admission, et le scénario 38b enchaîne les substitutions de l'Annuaire Distribué quand il est actif. Deux points restent à trancher : le mode de confirmation de la démission, une durée fixée par la charte supposant une horloge centrale (un serveur de temps libre comme freeTSA, fournissant des certificats compatibles RFC 3161, peut la fournir) tandis que le deuxième passage sur l'interface de démission n'exige aucune horloge ; et le sort des messages privés adressés à Bob, dont la liste reste dans le dépôt : peut-on en déposer à un membre démissionnaire, et ses anciens messages restent-ils lisibles à quelqu'un qui aurait conservé ses clés.

Cas d'utilisation : « Faire vivre la communauté ». Retour à l'analyse : [[rKA Analyse]].