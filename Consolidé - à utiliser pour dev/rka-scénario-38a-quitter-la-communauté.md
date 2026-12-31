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
resume: 'Scénario de démission d''un membre : demande signée, délai de réflexion, confirmation, révocation de la clé avec enregistrement de la date de sortie, perte du statut d''autorité du dépôt de la communauté, sortie des groupes, retrait des jetons et historique signé conservé. En mode robuste, le compte démissionnaire ne peut jamais être réactivé par B. Juste après le terme inclus de la quarantaine, une transition certifiée le marque destroyed et retire son pseudonyme et son hashcode de la liste courante, sans réécrire l''historique Git, après le retrait certifié de sa copie. Toute nouvelle admission passe par A avec un nouveau membre_id et le contrôle d''unicité de la fusion finale du scénario 03b.'  
schema_version: 1  
uid: 01M9ZEGR40NFK6P4WP2YXTJ2CT  
date_creation: 2026-12-05  
langue: fr  
date_modification: 2026-12-31  
metadata_verifiees: false
---

# **Quitter la communauté**

## Résumé

Bob quitte la Coopérative des Tilleuls. Il confirme sa démission après un délai de réflexion \[au terme de la durée fixée par la charte / *lors de son deuxième passage sur l'interface de démission*\] ; sa clé est révoquée, il perd son statut d'autorité du dépôt de la communauté, il sort de ses groupes et ses jetons sont retirés. Ce qu'il a écrit reste attribué à son pseudonyme : un historique signé et copié ne s'efface pas. En mode d'admission robuste, une quarantaine l'empêche de revenir aussitôt sous une identité vierge et un nouveau pseudonyme, ou avec le même pseudonyme; en mode léger, il est impossible de la faire respecter.

La démission produit une nouvelle version canonique de la liste des membres et une nouvelle empreinte, selon [[rKA Dossiers de calcul et seuils entiers]]. Les bulletins des scrutins clos et leurs dossiers restent inchangés. Pour les scrutins ouverts, l'exclusion des bulletins de Bob est appliquée avant de figer leur vue des actes. Les nouveaux scrutins et les calculs qui reconstruisent leur vue à chaque évaluation, comme le scénario 31a, utilisent la nouvelle liste, qui ne comprend plus Bob parmi les membres susceptibles de voter. Un scrutin qui fige son corps électoral à l'ouverture, comme le scénario 05, conserve son dénominateur `M` ; le retrait des bulletins de Bob modifie seulement sa mesure `X`.

Dès que la démission de Bob est validée, le retrait de son unique copie est déclenché automatiquement, sans décision d'enrôlement distincte. Ce retrait est une transition du registre certifiée sous le registre source à une époque supérieure selon [[rKA Coordination des vues et certificats de quorum]]. La copie sort du registre et `C` diminue de un après certification. Le quorum reste calculé sur le registre source, copie sortante comprise ; si elle est hors ligne et indispensable au quorum, la démission est validée mais le retrait et la diminution de `C` restent en attente. Jusque-là, le registre source continue de gouverner les décisions déjà engagées, qui conservent le registre et le `C` référencés par leurs attestations.

En mode robuste, le compte démissionnaire ne peut jamais être réactivé par B. Pendant la quarantaine et tant que sa destruction certifiée n'a pas été fusionnée, A est refusée pour tout pseudonyme ou hashcode encore porté par ce compte non détruit. Juste après le terme inclus de la quarantaine, toute application qui synchronise peut proposer sa destruction. Le Vérificateur contrôle la référence temporelle et le retrait préalablement certifié de sa copie, puis la transition est certifiée selon [[rKA Coordination des vues et certificats de quorum]] avant sa fusion. Ce report éventuel ne rouvre jamais B et ne permet pas de contourner la quarantaine par A. Après la destruction, toute nouvelle admission passe par A avec un nouveau `membre_id`, et la fusion finale du scénario 03b refuse deux comptes actifs portant le même hashcode.

La destruction remplace la fiche courante par une notice technique minimale contenant le `membre_id`, l'état `destroyed`, la date de destruction et l'empreinte de la transition. Le pseudonyme, le hashcode et les clefs sont retirés de la liste courante. Cette transition n'efface ni les versions antérieures ni l'historique Git. Les anciens contenus restent liés à l'ancien `membre_id` et affichés comme ceux d'un ancien membre. Le pseudonyme redevient disponible, mais sa réutilisation ne transfère aucun droit et les applications distinguent les deux comptes par leur `membre_id`.

## Acteurs en jeu

- **Bob** : le membre qui démissionne.
- **Application reteKuneAgi** : dépose la demande signée, enregistre la confirmation, révocationne la clé et peut proposer la destruction du compte après la quarantaine.
- **Dépôt de communauté** et **dépôts des groupes** de Bob.
- **Groupes de travail de Bob** : prennent acte de son départ et, le cas échéant, admettent la première personne de leur liste d'attente (scénario 15).
- **Autorité** : fusionne la démission puis, après certification, la destruction du compte dans le dépôt de communauté.
- **Vérificateur** : les scripts de contrôle, hébergés hors des dépôts, qui contrôlent la légalité des transitions, la référence temporelle de la destruction et le retrait préalable certifié de la copie avant les fusions.

## Prérequis

- Bob est membre de la Coopérative des Tilleuls (scénario 2, puis 3a ou 3b) ; en mode robuste, son enregistrement dans la liste des membres porte le hashcode de son triplet identifiant.
- La charte fixe le mode de confirmation de la démission \[au terme d'une durée fixée par la charte, repérée grâce à l'horloge centrale / *lors du deuxième passage de Bob sur l'interface de démission*\], la durée de la quarantaine (180 jours par défaut, valeur du Glossaire métier) et la référence temporelle opposable \[horloge centrale / *pas de solution identifiée sans horloge*\]. La quarantaine inclut son terme ; la destruction ne peut être proposée que lorsque la durée écoulée est strictement supérieure à cette durée et après le retrait certifié de la copie.
- Bob a été prévenu, à son admission, que ses publications ne pourraient pas être effacées et qu'en mode robuste son compte serait détruit après la quarantaine, sans possibilité de réactivation par B.

## Étapes du scénario

1. Bob choisit « Quitter la communauté » dans l'application. Elle lui présente les conséquences de sa décision, ce qui va se passer et ce qui ne peut pas être défait : la révocation de sa clé, son retrait des groupes de travail, le retrait de ses Jetons de Priorité, ses écrits qui resteront attribués à son pseudonyme et à son ancien `membre_id`, ses bulletins des scrutins déjà clos qui resteront comptés et, en mode robuste, la destruction de son compte après la quarantaine sans possibilité de réactivation par B.
2. L'application dépose dans le dépôt de communauté une demande de démission signée. Bob dispose du délai de réflexion pour changer d'avis ; sans confirmation \[au terme de la durée fixée par la charte / *lors de son deuxième passage sur l'interface de démission*\], la demande est annulée et rien d'autre n'est écrit.
3. Bob confirme sa démission. Le vérificateur contrôle la légalité de la transition, puis une autorité la fusionne dans le dépôt : la fiche de Bob passe à l'état `resigned`, sa clé publique est révoquée, avec la date, et, en mode d'admission robuste, son enregistrement dans la liste des membres reçoit la date à laquelle il a démissionné de la communauté et l’information qu’il est démissionnaire. En quittant la communauté, Bob perd son statut d'autorité du dépôt de la communauté. La validation de ce départ déclenche automatiquement la transition qui retire son unique copie ; le retrait devient effectif et `C` diminue de un après certification du registre cible.
4. Il est retiré de ses groupes de travail; la première personne de chaque liste d'attente, si elle existe, prend sa place selon les règles de contrôle de la composition choisies par le groupe (scénario 15).
5. Ses Jetons de Priorité, dont le nombre est fixé par la charte de la communauté, sont retirés. Ses bulletins des scrutins déjà clos restent comptés ; ceux des scrutins ouverts sont écartés.
6. Ses contributions, messages et amendements restent dans l'historique, attribués à son pseudonyme et à son ancien `membre_id`, que les applications affichent désormais comme « ancien membre » : un historique signé et copié ne s'efface pas. La destruction ultérieure de la fiche courante ne réattribue pas ces contenus à un éventuel nouveau compte réutilisant le même pseudonyme.
7. En mode d'admission robuste, la quarantaine (définie par la Charte, 180 jours par défaut d’après le Glossaire métier) s'ouvre : pendant ce délai, terme inclus, A est refusée parce que le pseudonyme et le hashcode de Bob sont encore portés par son compte non détruit, et B est refusée parce que ce compte est démissionnaire. Après le terme, tant que la destruction certifiée n'a pas été fusionnée, A reste refusée pour ces mêmes données et B reste refusée. Un compte démissionnaire ou détruit ne peut jamais être réactivé par B, même si sa destruction n'est pas encore propagée. En mode léger, la communauté ne conserve aucune donnée permettant de faire respecter une quarantaine : Bob peut se réinscrire immédiatement sous un autre pseudonyme (scénario 3a).
8. Lorsque la durée écoulée depuis la démission est strictement supérieure à la durée de la quarantaine, toute application qui synchronise peut proposer la destruction du compte. Elle utilise la référence temporelle opposable \[horloge centrale / *pas de solution identifiée sans horloge*\]. Le Vérificateur contrôle la date de démission, cette référence, l'état `resigned` et le retrait préalablement certifié de la copie. Si le retrait n'est pas certifié ou si le quorum de destruction n'est pas atteint, la destruction reste en attente, sans rouvrir A pour le pseudonyme ou le hashcode ni B pour le compte. Après ce contrôle, la transition est certifiée selon [[rKA Coordination des vues et certificats de quorum]], puis une autorité la fusionne.
9. La fusion remplace la fiche courante par une notice technique minimale contenant le `membre_id`, l'état `destroyed`, la date de destruction et l'empreinte de la transition. Le pseudonyme, le hashcode et les clefs sont retirés de la liste courante. Cette transition n'efface ni les versions antérieures ni l'historique Git. Après la destruction, une nouvelle candidature peut être examinée par A avec les données désormais disponibles, sous réserve de la vérification d'identité et du contrôle de fusion finale. Le nouveau compte reçoit un nouveau `membre_id` et ne récupère ni les groupes, ni les Jetons de Priorité, ni les mandats, ni les relations d'Annuaire, ni aucun autre droit de l'ancien compte. Si le pseudonyme est réutilisé, les applications distinguent les deux comptes par leur `membre_id` et les anciens contenus restent ceux de l'ancien membre. La fusion finale du scénario 03b refuse deux comptes actifs portant le même hashcode.
10. Si l'Annuaire Distribué est actif, les substitutions de ses membres « amont » et « aval » suivent le scénario 38b ; Bob n'est pas notifié, sa clé étant révoquée.
11. L'application de Bob lui indique que sa démission est enregistrée. Bob supprime l'application ; ses clés privées disparaissent avec elle.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant B as Bob
    participant A as Application reteKuneAgi
    participant C as Dépôt de communauté
    participant G as Dépôts des groupes
    participant U as Autorité
    participant V as Vérificateur
    B->>A: Demande à quitter la communauté
    A->>C: Dépose la demande de démission signée
    B->>A: Confirme après le délai de réflexion
    U->>C: Fusionne la transition contrôlée par le vérificateur
    C->>C: Fiche à resigned, B jamais autorisé, clé révoquée, date de sortie enregistrée
    C->>C: Déclenche le retrait de la copie unique, C - 1 après certificat du registre cible
    C->>C: Retire les Jetons de Priorité
    C-->>G: Bob sort de ses groupes
    G->>G: Promeut les listes d'attente (scénario 15)
    C-->>B: Démission enregistrée (quarantaine si mode robuste)
    A->>V: Après la quarantaine, propose la destruction du compte
    V->>V: Contrôle la référence temporelle et le retrait certifié de la copie
    V->>U: Transition contrôlée, à certifier selon la coordination
    U->>C: Fusionne après certificat : état destroyed, pseudonyme et hashcode retirés
    C->>C: Conserve le membre_id technique, sans réécrire l'historique Git
```

Ce diagramme illustre la démission en deux temps de KuneAgi, transposée dans reteKuneAgi : la demande signée, le délai de réflexion, puis la confirmation, qui seule déclenche la révocation. KuneAgi réattribuait les contenus à « Anonyme » et effaçait l'identité au terme de la quarantaine. reteKuneAgi retient désormais une destruction de la fiche courante, sans prétendre effacer l'historique Git, les versions antérieures ou les copies déjà distribuées. Pendant la quarantaine, terme inclus, A est refusée pour le pseudonyme et le hashcode encore portés par le compte non détruit. B ne réactive jamais un compte démissionnaire ou détruit, avant comme après la quarantaine et même sur une réplique qui n'a pas encore reçu la destruction. Juste après le terme, toute application qui synchronise peut proposer la destruction ; le Vérificateur contrôle la référence temporelle et le retrait préalable certifié de la copie, puis la transition est certifiée avant sa fusion. Tant que cette destruction est en attente, A reste refusée pour les mêmes données, ce qui empêche une réplique en retard de contourner la quarantaine. Après la destruction, une nouvelle admission passe par A avec un nouveau `membre_id` et ne récupère aucun droit de l'ancien compte. Le pseudonyme peut être réutilisé, mais les applications distinguent les deux comptes et conservent les anciens contenus attachés à l'ancien `membre_id`. La fusion finale du scénario 03b refuse deux comptes actifs portant le même hashcode, y compris lors de candidatures A simultanées. En mode léger, la quarantaine disparaît avec le moyen de la faire respecter : c'est le prix de l'absence de toute donnée d'identité, symétrique de la vulnérabilité aux comptes multiples (scénario 3a). La récupération des clefs d'un compte actif par B dans le scénario 04b reste distincte de cette destruction, et le scénario 38b enchaîne les substitutions de l'Annuaire Distribué quand il est actif. Deux points restent à trancher : la référence temporelle opposable pour la confirmation de la démission et pour la destruction, une durée fixée par la charte supposant une horloge centrale (un serveur de temps libre comme freeTSA, fournissant des certificats compatibles RFC 3161, peut la fournir) tandis que le deuxième passage sur l'interface de démission n'exige aucune horloge ; et le sort des messages privés adressés à Bob, dont la liste reste dans le dépôt : peut-on en déposer à un membre démissionnaire, et ses anciens messages restent-ils lisibles à quelqu'un qui aurait conservé ses clés.

Cas d'utilisation : « Faire vivre la communauté ». Retour à l'analyse : [[rKA Analyse]].