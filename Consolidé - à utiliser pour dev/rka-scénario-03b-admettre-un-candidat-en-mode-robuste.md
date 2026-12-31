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
titre: 'rKA Scénario 03b : Admettre un candidat en mode robuste'  
type: document  
themes:
- genie-logiciel
- scenarios
- gouvernance
- cryptographie
- kuneagi  
resume: 'Scénario d''admission d''un candidat en mode robuste, hérité de la procédure de citoyenneté de KuneAgi : vérifications automatiques lors du dépôt de candidature (humanité, unicité du pseudonyme, contrôle du hashcode du triplet identifiant), tirage au sort vérifiable des vérificateurs, vérification d''identité hors dépôt, attestations signées et passage à l''état de membre, la nouvelle membre devenant également autorité du dépôt de la communauté. La proposition B est réservée aux comptes actifs et ne réactive jamais un compte démissionnaire ou détruit. Après la quarantaine, la destruction certifiée de l''ancien compte précède toute nouvelle admission par A portant le même pseudonyme ou hashcode. Le Vérificateur refuse à la fusion finale deux comptes actifs avec le même hashcode. Chaque admission versionne et hache la liste des membres et déclenche l''ajout de la copie unique si absente du domaine, avec effet après certification.'  
schema_version: 1  
uid: 01M7AK88VGMPQ8GTD0868QZWGK  
date_creation: 2026-11-29  
langue: fr  
date_modification: 2026-12-31  
metadata_verifiees: false

---

# **Admettre un candidat en mode robuste**

## Résumé

La candidature de Chloé déclenche le processus d'admission robuste hérité de KuneAgi. Lors du dépôt de candidature, le système examine d'abord si Chloé est une personne réelle, en suivant la même procédure que celle utilisée dans le scénario 3a. Si c'est le cas, il examine si l'une ou l'autre des deux propositions suivantes est vraie. (Proposition A, cas d'une nouvelle candidate : le pseudonyme choisi et le hashcode du triplet identifiant sont absents de la liste courante de tous les comptes non détruits, actifs ou démissionnaires en attente de destruction. Tant que la destruction certifiée d'un ancien compte portant ces données n'a pas été fusionnée, A est refusée ; après cette destruction, A peut être examinée.) (Proposition B, cas d'une réinscription après perte des clés, scénario 04b, ou de la réplication d'une communauté existante, scénario 01b : l'enregistrement qui porte le pseudonyme de Chloé est actif, sans date de démission, et le pseudonyme ainsi que le hashcode de son triplet identifiant sont présents dans ce même enregistrement. Un compte démissionnaire ou détruit ne peut jamais être réactivé par B, y compris après la quarantaine et même si sa destruction n'est pas encore propagée.) Si la proposition A ou la proposition B est vraie, des vérificateurs sont tirés au sort parmi les membres, Émile, Fatou et Gerhard ; ils s'assurent, hors des dépôts, que le triplet identifiant qu'elle a fourni correspond à celui de ses documents officiels d'identité et qu'elle satisfait les conditions pour être membre de la communauté, puis signent une attestation. Quand assez d'attestations sont réunies \[ou au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], le Vérificateur réexamine A ou B sur la liste courante et refuse toute fusion qui créerait deux comptes actifs avec le même hashcode. Après ce contrôle, Chloé devient membre. Les attestations signées sont alors enregistrées sur le dépôt de la communauté dans le compte de Chloé. Chloé devient également autorité du dépôt de la communauté.

Chaque admission produit une nouvelle version canonique de la liste des membres et une nouvelle empreinte pour les calculs suivants, selon [[rKA Dossiers de calcul et seuils entiers]]. Les dossiers antérieurs conservent la référence de la version qu'ils ont utilisée.

Dès que l'inscription de Chloé est validée, si ce compte n'a pas encore de copie inscrite dans ce domaine, l'ajout de son unique copie est déclenché automatiquement, avec le même `membre_id` et une clef de copie distincte de ses clefs personnelles. Il n'existe pas d'enrôlement discrétionnaire ultérieur. Après certification de la transition de registre selon [[rKA Coordination des vues et certificats de quorum]], la copie devient active et `C` augmente de un. Une réadmission par B sur le même compte actif dans le même domaine, où sa copie est déjà inscrite, ne crée pas de seconde copie et ne change pas `C` ; dans un nouveau domaine, elle ajoute la première copie de ce compte dans ce domaine. L'unicité par `membre_id` ne remplace pas l'invariant « au plus un compte actif par hashcode », que le Vérificateur refait à la fusion finale, de même que l'hypothèse séparée d'indépendance opérationnelle des copies.

## Acteurs en jeu

- **Chloé** : la candidate, qui fournit son pseudonyme, ses langues de communication et son triplet identifiant.
- **Émile, Fatou et Gerhard** : membres tirés au sort comme vérificateurs (trois par défaut).
- **Application reteKuneAgi** : examine l'humanité et les propositions A et B, effectue le tirage et contrôle les signatures.
- **Dépôt de communauté** : porte la liste courante des comptes non détruits avec leurs pseudonymes, hashcodes et attestations signées, les notices techniques des comptes détruits sans pseudonyme ni hashcode, la fiche de Chloé et les attestations.
- **Vérificateur** : les scripts de contrôle, hébergés hors des dépôts, qui contrôlent la légalité de la transition d'état, réexaminent A ou B sur la version courante et refusent à la fusion finale tout doublon de pseudonyme ou de hashcode incompatible avec l'invariant d'unicité.
- **Autorité de la communauté** : une entité qui détient le bouton de fusion dans son dépôt. Compte tenu des règles introduites dans ce scénario 03b et dans tous ceux relatifs à l'admission et au départ des membres, tout membre de la communauté est une autorité. Elle fusionne dans le dépôt de communauté les écritures que le Vérificateur a contrôlées, sans détenir la décision.

## Prérequis

- La fiche de Chloé est à l'état `applied` (scénario 2, « Rejoindre une communauté ») : elle a scanné le QR code de la communauté, cloné le dépôt de communauté, vérifié l'empreinte de sa clé racine et créé sa paire de clefs (signature et chiffrement).
- La charte fixe le mode d'admission à « robuste », le nombre de vérificateurs d'identité (trois par défaut), le délai de la vérification (dix jours par défaut) et la durée de la quarantaine (180 jours par défaut, valeur du Glossaire métier).
- Le dépôt de communauté contient la liste courante des comptes non détruits, chacun avec son pseudonyme, le hashcode de son triplet identifiant, les attestations signées de ses vérificateurs d'identité et, le cas échéant, la date à laquelle il a quitté la communauté. Pendant la quarantaine, terme inclus, A est refusée pour le pseudonyme et le hashcode du démissionnaire ; B lui est toujours refusée. Après la quarantaine, A reste refusée tant que la destruction certifiée du compte n'a pas retiré ces données de la liste courante, selon le scénario 38a.
- Une graine publique imprévisible est disponible pour le tirage (balise aléatoire publique ou engagements croisés de plusieurs membres).
- La communauté compte assez de membres pour le tirage ; en deçà, c'est le fondateur qui vérifie.

## Étapes du scénario

1. Chloé dépose sa candidature depuis son application : elle fournit son pseudonyme, ses langues de communication et son triplet identifiant (prénoms, noms, date de naissance) ; son application génère et signe sa fiche de candidate. Avant d'être admise, elle ne peut ni lire quoi que ce soit de non public, ni écrire ; seule exception, le droit de recevoir des messages privés une fois sa fiche passée à l'état `under_verification` (étape 4).
2. Lors du dépôt, l'application examine d'abord si Chloé est une personne réelle, en suivant la même procédure que celle utilisée dans le scénario 3a. Si c'est le cas, elle examine si l'une ou l'autre des propositions suivantes est vraie :
   - **Proposition A** (cas d'une nouvelle candidate) : (1) le pseudonyme choisi par Chloé n'est porté par aucun compte non détruit, actif ou démissionnaire en attente de destruction, et (2) le hashcode de son triplet identifiant est absent de la liste courante des hashcodes de tous les comptes non détruits. Tant que la destruction certifiée d'un ancien compte portant ces données n'a pas été fusionnée, A est refusée. Après cette destruction, la notice technique ne contient plus le pseudonyme ni le hashcode et A peut être examinée.
   - **Proposition B** (cas d'une réinscription après perte des clés, scénario 04b, ou de la réplication d'une communauté existante, scénario 01b) : l'enregistrement qui porte le pseudonyme de Chloé est actif, sans date de démission, et toutes les informations suivantes sont présentes dans ce même enregistrement : (a) le pseudonyme de Chloé, et (b) le hashcode de son triplet identifiant. Un compte démissionnaire ou détruit ne peut jamais être réactivé par B, y compris après la quarantaine et même si sa destruction n'est pas encore propagée.

   Si la proposition A ou la proposition B est vraie, la candidature poursuit son cours. Si ni l'une ni l'autre n'est vraie, elle est rejetée et rien n'est écrit dans le dépôt (pour le pseudonyme, Chloé est invitée à en choisir un autre). Ces conditions sont réexaminées à l'étape 10 sur la version canonique courante avant toute fusion.
3. L'application de n'importe quel membre calcule le tirage au sort vérifiable des vérificateurs : le rang de chaque membre est l'empreinte de la graine et de son identifiant ; les premiers sont désignés. Le résultat est le même sur tous les appareils.
4. La fiche de Chloé passe à l'état `under_verification` ; Émile, Fatou et Gerhard sont notifiés à leur prochaine synchronisation, et relancés avant l'échéance \[fixée par la charte et repérée grâce à l'horloge centrale / *pas de solution identifiée pour fixer cette échéance sans horloge*\]. À cette occasion, chaque vérificateur reçoit en plus de sa notification et par message privé (défini au scénario 27b) généré par l'application de Chloé, le triplet identifiant que Chloé a déclaré lors de son inscription et qui a été conservé sur son téléphone / son ordinateur : le triplet identifiant ne transite par les dépôts que de façon chiffrée dans la messagerie privée avec les vérificateurs, et n’est présent de façon pérenne que sous la forme de son hashcode. Ce triplet n'est conservé en clair que localement sur le terminal de Chloé, et uniquement pour les besoins de la procédure d'admission de Chloé.
5. Une fois dans l'état `under_verification`, Chloé a le droit de recevoir des messages privés (définis au scénario 27b) de la part de ses vérificateurs. Ceux-ci lui envoient, par ce canal, leur adresse de courriel. L'application décrit précisément à Chloé la marche à suivre pour faire valider ses données d'identité et vérifier les conditions fixées par la charte pour être membre de la communauté.
6. Chloé envoie, séparément à chaque vérificateur, par courrier électronique (le canal extérieur aux dépôts), la copie d'une pièce d'identité dont elle masque ce qui n'est pas utile.
7. Chaque vérificateur confronte la copie délibérément tronquée de la pièce d’identité reçue de Chloé par courriel avec le triplet identifiant que Chloé a déclaré et que ce même vérificateur a reçu par message privé. Il vérifie également que Chloé satisfait les conditions fixées par la charte pour être membre de la communauté. L'examen automatique des propositions A et B, fait lors du dépôt de candidature (étape 2), vise à établir le lien entre Chloé et les comptes existants : soit elle n'en a aucun (proposition A), soit elle se réinscrit sur le sien, après perte de clés ou par réplication d'une communauté (proposition B). Cet examen initial ne suffit pas : le Vérificateur impose l'invariant « au plus un compte actif par hashcode » à la fusion finale et refuse B sur un compte `resigned` ou `destroyed` ; les vérificateurs humains n'ont pas à le vérifier à leur tour. Au moindre doute sur la concordance entre les informations présentes sur la copie tronquée du document d’identité et le triplet identifiant déclaré, ou sur la satisfaction des conditions fixées pour être membre de la communauté, le vérificateur vote le refus de la candidature de Chloé.
8. Le vérificateur détruit la copie reçue et en informe Chloé. Il signe une attestation, favorable ou défavorable, qui dit « j'ai vérifié » sans rien consigner de ce qu'il a vu, et la dépose dans le dépôt de communauté.
9. La vérification se clôt quand tous les vérificateurs ont répondu, ou à l'échéance \[repérée par l'horloge centrale / *pas de solution identifiée sans horloge*\]. Chloé est admise si la majorité des avis exprimés est favorable ; si personne ne s'est prononcé, elle est refusée.
10. Si la candidature de Chloé a réuni les conditions pour que Chloé soit admise, la transition `under_verification → member` n'est légale qu'après un second contrôle sur la version canonique courante. Le Vérificateur recalcule le tirage, recompte les attestations et réexamine A ou B au moment de la fusion. Il refuse A si le pseudonyme ou le hashcode est désormais porté par un compte non détruit. Il refuse B si son compte cible n'est plus actif, si le pseudonyme ou le hashcode est porté par un autre compte non détruit, ou si la fusion créerait deux comptes actifs avec le même hashcode. Après chaque fusion, les candidatures concurrentes sont réexaminées sur la nouvelle version ; celles qui ne satisfont plus les conditions sont rejetées et doivent être redéposées si elles redeviennent éligibles. Une autorité ne fusionne que la transition déclarée légale. Chloé est alors informée par message privé qu’elle est à présent membre de la communauté. Ce contrôle technique ne se substitue pas à la vérification humaine de l'identité et des conditions d'adhésion. La fiche de membre de Chloé contient désormais le hashcode de son triplet identifiant et les attestations signées de ses vérificateurs d'identité, enregistrées dans son compte, et rien d'autre de son identité.
11. Chloé est membre, ce qui l'amène à devenir également autorité du dépôt de la communauté : elle reçoit le nombre de Jetons de Priorité défini par la charte de la communauté (sept par défaut, la valeur du Glossaire métier, mais le fondateur peut en avoir décidé autrement) et peut contribuer, discuter et voter dans les scrutins de la communauté. Si ce compte n'a pas encore de copie inscrite dans ce domaine, y compris lorsqu'il s'agit d'un nouveau compte créé par A après la destruction d'un ancien compte, cette validation déclenche automatiquement la transition qui ajoute son unique copie ; après certification, la copie est active et `C` augmente de un. Si B porte sur le même compte actif dans le même domaine et que sa copie y est déjà inscrite, aucune seconde copie n'est créée et `C` ne change pas. Dans un nouveau domaine, la première copie de ce compte y est ajoutée et `C` augmente de un après certification. Un nouveau compte créé après une destruction ne reprend aucun droit de l'ancien compte selon le scénario 38a.
12. Si la candidature de Chloé n’a pas réuni les conditions pour que Chloé soit admise, la transition `under_verification → rejected` est alors légale ; le vérificateur (les scripts de contrôle) recalcule le tirage et recompte les attestations avant qu'une autorité la fusionne dans le dépôt de communauté. Chloé est alors informée par message privé que sa candidature à la communauté a été refusée, et qu’elle peut déposer une nouvelle candidature..
13. Dès que la procédure d'admission est achevée, positivement ou négativement, l'application de Chloé efface le triplet identifiant de son téléphone / son ordinateur : il ne subsiste de la procédure, dans le dépôt de communauté, que : (a) les éléments de sa fiche de membre, dont le hashcode de son triplet identifiant, (b) les attestations signées de ses vérificateurs d'identité et (c) dans l’historique du dépôt, les messages chiffrés vers les vérificateurs contenant son triplet identifiant.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Ch as Chloé (candidate)
    participant A as Application reteKuneAgi
    participant C as Dépôt de communauté
    participant E as Émile, Fatou, Gerhard
    participant V as Vérificateur
    Ch->>A: Dépose sa candidature (pseudonyme, langues, triplet identifiant)
    A->>A: Examine l'humanité, A, puis B sur un compte actif seulement
    A->>A: Tire au sort les vérificateurs (graine publique)
    A->>C: Fiche de Chloé à under_verification
    C-->>E: Notification à la synchronisation
    Ch->>E: Envoie son triplet identifiant en clair par message privé
    E->>Ch: Envoient leur adresse de courriel par message privé (scénario 27b)
    Ch->>E: Envoie à chacun, par courriel, une copie masquée de sa pièce d'identité
    E->>E: Confrontent la copie au triplet déclaré, vérifient les conditions de membre
    E->>C: Déposent leurs attestations signées
    C->>V: Demande le contrôle de la transition
    V->>V: Recalcule le tirage, compte les attestations
    V->>V: Réexamine A ou B sur la liste courante
    V->>V: Refuse deux comptes actifs avec le même hashcode
    V-->>C: Transition under_verification vers member légale si invariant respecté
    C->>C: Nouveau compte ou nouveau domaine : déclenche l'ajout de la première copie dans ce registre
    C->>C: Même domaine et copie déjà inscrite : aucun second ajout ni changement de C
    C->>C: Après un ajout, copie active et C + 1 après certificat du registre cible
    C-->>Ch: Chloé est membre et autorité du dépôt de la communauté (Jetons de Priorité fixés par la charte)
```

Ce diagramme montre comment la communauté vise à se protéger des comptes multiples sans conserver aucune donnée d'identité en clair dans ses dépôts : l'examen automatique porte sur des empreintes, le triplet identifiant ne quitte le téléphone de Chloé que par messages privés vers ses seuls vérificateurs et il est effacé dès que la procédure d'admission est achevée, positivement ou négativement, la vérification d'identité a lieu entre personnes, par courrier électronique, hors des dépôts, et le dépôt n'en garde, dans le compte de Chloé, que les attestations signées par des membres que personne n'a choisis. C'est l'examen automatique des propositions A et B, et non le jugement des vérificateurs, qui vise à établir le lien entre la candidate et les comptes existants : A n'ouvre un nouveau compte qu'après la destruction certifiée de tout ancien compte non détruit portant le même pseudonyme ou hashcode, et B admet la réinscription sur le compte actif existant de la candidate (perte de clés, scénario 04b, ou réplication d'une communauté, scénario 01b), jamais sur un compte `resigned` ou `destroyed` ; les vérificateurs n'ont pas à se prononcer sur ce point. L'invariant « au plus un compte actif par hashcode » est réexaminé à la fusion finale. La destruction du scénario 38a empêche la succession A puis B sur l'ancien compte, mais pas deux candidatures A simultanées après cette destruction, d'où le second contrôle avant toute fusion. Ce mode vise ainsi à protéger le principe démocratique « une personne = une voix » que le mode léger (scénario 3a) laisse vulnérable, sans le garantir tant que cet invariant et l'indépendance opérationnelle des copies ne sont pas démontrés ; une communauté ne peut pas basculer du mode léger au mode robuste : la seule solution envisagée à ce stade est de recréer une autre communauté en mode robuste à partir de la première (scénario 1b), et d'en informer les membres de l'ancienne. La règle du silence a changé de sens avec le temps : les spécifications de 2011 de KuneAgi prévoyaient cinq vérificateurs, dix jours pour transmettre ses justificatifs puis dix jours pour se prononcer, et tenaient le silence d'un vérificateur pour un accord ; à partir de 2016, ils sont trois et le silence vaut refus. Ce mode a aussi une conséquence sur la perte de clés : le scénario 04b offre à Chloé, ayant perdu les siennes sans phrase de secours, une réinscription par B sur son propre compte actif, protégée par le hashcode de son triplet identifiant et par ses vérificateurs, sans perdre son pseudonyme ni son historique. En cas de départ de la communauté (scénario 38a), la quarantaine ferme A jusqu'à son terme inclus et B reste toujours refusée pour le compte démissionnaire. Juste après le terme, la destruction certifiée de l'ancien compte est requise avant toute nouvelle admission A portant le même pseudonyme ou hashcode ; tant qu'elle est en attente, A et B restent refusées pour ces données. Après la destruction, une nouvelle admission passe par A avec un nouveau `membre_id` et ne récupère aucun droit de l'ancien compte. Deux points restent à trancher : la mesure du temps, dont dépendent la fin du processus, la quarantaine et la destruction, et qui suppose une horloge centrale (un serveur de temps libre comme freeTSA, fournissant des certificats compatibles RFC 3161, peut la fournir), et l'anonymat des vérificateurs, que des avis signés ne garantissent pas.

Cas d'utilisation : « Faire vivre la communauté ». Retour à l'analyse : [[rKA Analyse]].