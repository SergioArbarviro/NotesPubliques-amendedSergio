---
statut: brouillon
para: projet
domaines:
- recherche
auteurs:
- Sergio Arbarviro
confidentialite: publique
publication:
- notes-publiques
rag: true
titre: 'rKA Coordination des vues et certificats de quorum'
type: document
themes:
- genie-logiciel
- specification
- cryptographie
- democratie
- decentralisation
- kuneagi
resume: 'Spécification commune de la coordination des copies rKA : registres, époques, vues empreintées, attestations signées, certificats de quorum strict 3X > 2C, hypothèse de sécurité 3B < C, vérification indépendante et effets idempotents, avec au plus une copie inscrite par membre, ajout après admission, retrait après départ, conservation pendant la suspension, modification de la charte communautaire du scénario 05 certifiée avant effet sans cosignature du dépouillement, corrections d''omissions prouvées certifiées à époque supérieure avec effets idempotents ou compensés, et maintien transitoire des allocations de jetons après réduction de charte.'
schema_version: 1
uid: 01MB4JT9EESHA9TEGWYM3BHYDS
date_creation: 2026-12-30
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Coordination des vues et certificats de quorum**

## Objet

Ce document définit le socle technique de l’**unicité forte avec coordination** pour reteKuneAgi. Une décision qui affecte une ressource unique ou produit un effet externe ne devient effective que si les copies éligibles ont certifié une même vue de calcul par un quorum vérifiable.

Les actes signés, les lectures et les calculs locaux peuvent continuer pendant une partition. Leur résultat demeure **provisoire** tant qu’il n’est pas accompagné d’un certificat valide. En particulier, une copie isolée ne peut ni enregistrer une sélection effective, ni restituer des jetons, ni appliquer une modification de charte, ni informer une équipe comme si la décision était confirmée.

Ce document ne définit ni les conditions démocratiques de sélection, ni la médiane, ni le classement majoritaire, ni la règle R. Il ne crée pas non plus un quorum de participation des membres. Les scénarios concernés déclarent leurs règles démocratiques et renvoient à [[rKA Dossiers de calcul et seuils entiers]] pour les calculs, les reçus signés, le journal en ajout seul et la correction des omissions prouvées, et à [[rKA Jugement majoritaire : algorithme et vecteurs de test]] pour le Jugement Majoritaire.

Le simple constat local que plusieurs copies semblent partager une vue ne suffit pas. L’accord est **établi par un certificat de quorum vérifiable**, et non présumé à partir d’une synchronisation ou d’un nombre de fichiers reçus.

## 1. Définitions et périmètres

### Copie éligible

Une **copie éligible** est une instance qui conserve une copie complète et vérifiable du dépôt du domaine, possède une clef de signature distincte et figure comme active dans le registre des copies de ce domaine.

Dans chaque domaine, un membre dispose **au plus d’une copie inscrite**, active ou techniquement suspendue, associée à son identifiant de membre `membre_id`. Cette unicité vaut par couple `(domaine, membre)` : une même personne peut avoir une copie dans des domaines distincts. Le registre refuse tout doublon de `membre_id`, de `copie_id` ou de clef publique parmi ses copies inscrites.

L’admission validée d’un membre déclenche automatiquement l’ajout de son unique copie ; il n’existe pas d’enrôlement discrétionnaire séparé. Le départ validé déclenche automatiquement son retrait. La suspension des droits du membre conserve sa copie active dans le registre. Ces ajouts et retraits restent des transitions de registre certifiées selon l’option 1 : l’automatisme supprime une décision d’enrôlement distincte, pas le certificat.

Une forge, un miroir Git, une copie technique de candidate ou un simple téléchargement ne sont pas des copies éligibles. Deux miroirs contrôlés par la même entité ne comptent pas comme deux copies indépendantes dans le décompte du quorum. La règle d’unicité par membre ne démontre pas, à elle seule, l’indépendance opérationnelle des copies.

La clef de signature d’une copie est distincte des clefs personnelles du membre associé. La perte ou le remplacement des clefs personnelles ne crée pas une seconde copie et ne révoque pas, à lui seul, la copie inscrite.

### Domaine de quorum

Un **domaine** est le périmètre dans lequel les copies coordonnent leurs vues. Il possède un identifiant stable. Pour les transitions de jetons du scénario 30a, les scénarios 31a et 31b et la modification de la charte communautaire du scénario 05, le domaine par défaut est la communauté. Dans ce dernier cas, le registre des copies éligibles et le corps électoral démocratique sont deux listes distinctes, avec leurs propres empreintes et leurs propres rôles. Un scénario de groupe ne peut utiliser un domaine de groupe que s’il le déclare explicitement et si ce groupe possède son propre registre de copies.

Une attestation ou un certificat produit pour un domaine ne peut pas être réutilisé dans un autre domaine.

### Registre des copies

Le **registre des copies** d’un domaine et d’une **version de registre** contient au minimum :

- l’identifiant du domaine ;
- le numéro `version_registre`, strictement croissant ;
- la liste des copies inscrites, avec pour chacune `copie_id`, `membre_id`, sa clef publique et son statut ; seules les copies au statut `active` sont éligibles pour attester ;
- le nombre `C` de ces copies ;
- la transition d’ajout liée à une admission, de retrait lié à un départ, de remplacement de clef ou de révocation pour faute qui a produit cette version, ou une valeur nulle pour le registre initial.

`C` est recalculé depuis la liste active du registre. Il n’est jamais accepté comme simple valeur déclarée. Une nouvelle admission augmente `C` de un après certification de son ajout ; un départ le diminue de un après certification de son retrait ; une suspension de droits le laisse inchangé. L’empreinte du registre canonique identifie exactement la version, les membres, les copies et les clefs utilisés pour vérifier les attestations.

La **version de registre** change uniquement lorsque les copies, leurs associations à un membre, leurs clefs ou leurs statuts changent. Elle ne change pas lors d’une suspension ou d’un rétablissement des seuls droits démocratiques du membre, puisque sa copie reste active. Elle ne se confond pas avec l’époque de coordination définie ci-dessous.

### Époque

Une **époque** est un entier strictement croissant propre à un domaine. Elle identifie le contexte dans lequel une copie accepte de signer une vue.

Une nouvelle époque est ouverte pour chaque nouvelle tentative de certification et pour chaque changement certifié du registre, sans modifier pour autant la version du registre lors d’une simple nouvelle tentative. Une copie honnête signe au plus une vue par domaine et par époque. Elle conserve de façon persistante la plus grande époque acceptée pour chaque domaine et, pour toute nouvelle signature ou tout nouvel effet, refuse une vue ou une attestation d’époque inférieure. Le proposant choisit une époque strictement supérieure à celles qu’il a observées ; si des propositions concurrentes utilisent la même époque, une nouvelle tentative doit encore l’incrémenter. Un acte reçu après la construction d’une vue alimente une vue et une époque ultérieures.

Une attestation référence donc à la fois `version_registre`, qui détermine les signataires éligibles et `C`, et `epoque`, qui empêche la réutilisation d’une signature dans une autre tentative.

### Vue, attestation et certificat

Une **vue de coordination** est l’ensemble exact et immuable des entrées d’une décision : version du registre, époque, charte, listes, actes, jugements, jetons, références temporelles éventuelles et identifiant de l’objet de décision. Pour une modification du registre, elle contient aussi le registre cible candidat. Pour le scénario 05, elle contient notamment les empreintes de la charte source et de la modification candidate, le corps électoral figé, les engagements, les révélations, les règles démocratiques et le dossier de résultat. Elle est sérialisée canoniquement et identifiée par `empreinte_vue` selon [[rKA Dossiers de calcul et seuils entiers]]. Lorsque la décision concerne une sélection ou une Équipe, l’identifiant de l’objet de décision contient ceux du Problème et de la Proposition d'Action : les vues, attestations et certificats de couples `(Problème, Proposition d'Action)` différents ne sont pas interchangeables.

Une **attestation de vue** est signée par une copie éligible. Elle lie au minimum l’identifiant du domaine, l’époque, la version et l’empreinte du registre source, l’empreinte de la vue et l’identifiant de la copie. Elle atteste les entrées communes, pas un vote pour une proposition A ou B.

Un **certificat de quorum** réunit des attestations valides et distinctes pour une même vue. Il référence le registre source qui détermine les signataires et `C`, le registre cible le cas échéant, le dossier de calcul, le résultat déterministe et l’objet de décision. Pour une décision ordinaire, les registres source et cible sont identiques. Le résultat n’est accepté que s’il est recalculé à l’identique depuis la vue certifiée.

### Résultat provisoire et effet effectif

Un **résultat provisoire** est un calcul local ou un dossier candidat qui ne possède pas encore de certificat valide. Il peut être échangé, rejoué et affiché avec cette qualification.

Un **effet effectif** est une transition qui modifie l’état retenu par le domaine ou engage ses acteurs : application d’une modification de la charte communautaire, sélection courante ou désélection du couple `(Problème, Proposition d'Action)`, restitution des jetons de ce Problème, constitution de l’Équipe de ce couple ou notification présentée comme confirmée. Il exige un certificat valide et reste idempotent, sans modifier le statut d’un autre objet de décision.

## 2. Hypothèse de sécurité byzantine

### Formulation fractionnaire

Oui, la règle de protection peut être formulée comme une fraction du nombre total `C` de copies, sans fixer au préalable un nombre absolu `f`. Pour un registre figé non vide contenant `C ≥ 1` copies éligibles, on note `B` le nombre de copies effectivement byzantines parmi elles. L’hypothèse de sécurité est :

$$3B < C$$

autrement dit :

$$B < \frac{C}{3}$$

Le protocole revendique ses garanties tant que **strictement moins d’un tiers des copies éligibles sont byzantines**. Pour des entiers, le nombre maximal toléré est :

$$B_{max} = \left\lfloor \frac{C-1}{3} \right\rfloor$$

Il n’est donc pas nécessaire de choisir un nombre absolu `f` indépendamment de `C`. Si l’on utilise néanmoins le symbole `f`, il désigne le maximum déduit du registre, `f = B_max`, et la condition équivalente est `C ≥ 3f + 1`.

Cette fraction est une **hypothèse sur le comportement réel des copies**, pas un paramètre que la communauté peut déclarer pour obtenir une garantie. Si `3B ≥ C`, le protocole ne garantit plus l’unicité des vues certifiées.

### Comportements couverts

Une copie byzantine peut notamment signer plusieurs vues concurrentes, retenir ou retarder des messages, transmettre des attestations invalides, rejouer d’anciens certificats ou collaborer avec d’autres copies. Une copie hors ligne ou défaillante n’est pas automatiquement byzantine, mais elle reste comptée dans `C` et peut empêcher l’atteinte du quorum.

L’hypothèse exige que le nombre effectif de copies byzantines reste inférieur au tiers malgré les possibilités de multiplication des identités, et qu’une copie honnête respecte la règle de non-équivocation : une seule vue signée par domaine et époque. L’unicité d’une copie par `membre_id` borne les doublons dans un même compte, mais ne garantit pas celle des personnes physiques ni celle des comptes.

**Limite acceptée en mode léger.** Une même personne physique peut ouvrir plusieurs comptes sous des pseudonymes différents. Chaque compte validé reçoit automatiquement sa propre copie : l’attaquant augmente alors à la fois `C` et potentiellement `B`. Le protocole ne garantit donc pas `3B < C` dans ce mode. Cette vulnérabilité Sybil est acceptée et doit être prise en compte dans l’évaluation des décisions, sans être présentée comme résolue par le registre.

**Mode robuste.** La vérification d’identité vise à limiter les comptes multiples, mais la règle des copies ne suffit pas à le démontrer. L’invariant « au plus un compte actif par hashcode », y compris lors des successions et concours des propositions A et B, doit être implémenté et testé. L’indépendance opérationnelle des copies demeure une hypothèse séparée dans les deux modes.

### Quorum strict de certification

Pour `X` attestations valides de copies distinctes portant sur exactement la même vue, le certificat est recevable si :

$$3X > 2C$$

Le quorum minimal est donc :

$$Q = \left\lfloor \frac{2C}{3} \right\rfloor + 1$$

La comparaison inclusive `3X ≥ 2C` n’est pas acceptée pour ce quorum technique. Elle ne doit pas être confondue avec la majorité qualifiée démocratique inclusive `2/3` des voix exprimées utilisée par ailleurs, notamment dans le scénario 44.

Exemples :

| Copies `C` | Byzantin maximal `B_max` | Quorum strict minimal `Q` |
|---:|---:|---:|
| 1 | 0 | 1 |
| 2 | 0 | 2 |
| 3 | 0 | 3 |
| 4 | 1 | 3 |
| 6 | 1 | 5 |
| 7 | 2 | 5 |
| 10 | 3 | 7 |

Avec `C = 3`, le seuil strict exige trois attestations, alors que `3X ≥ 2C` en accepterait deux. Avec `C = 6`, il en exige cinq, contre quatre pour la comparaison inclusive.

### Garantie de sécurité et limite de disponibilité

Sous l’hypothèse `3B < C`, deux quorums stricts portant sur des vues différentes pour le même domaine et la même époque devraient avoir en commun plus de `C/3` copies, donc au moins une copie honnête. Or une copie honnête ne signe qu’une vue par époque. Deux certificats concurrents pour cette époque sont donc impossibles sous ces hypothèses.

Cette garantie ne promet pas qu’un certificat pourra toujours être obtenu. Pour garantir l’obtention du quorum sans compter sur les copies byzantines, il faut qu’au moins `Q` copies honnêtes disponibles parviennent à examiner et signer la même vue. Des signatures byzantines peuvent contribuer numériquement à `X`, mais ne sont pas nécessaires à cette garantie de disponibilité. Une partition peut ainsi bloquer toute décision effective. C’est le compromis assumé de l’unicité forte : les actes locaux continuent, mais les effets effectifs attendent la coordination.

## 3. Cycle de vie du registre et des époques

### Initialisation

Les scénarios 01a et 01b initialisent le domaine, le registre de version zéro, les clefs des copies et l’époque initiale zéro. Le registre initial ne contient que les copies des membres dont l’inscription dans ce domaine est validée à l’initialisation, au plus une par `membre_id`. La fiche initiale validée du fondateur porte sa copie unique, ce qui permet l’amorçage avec `C = 1`. Les forges restent des miroirs de publication, pas des copies éligibles supplémentaires. L’identifiant du domaine et l’empreinte du registre initial sont signés avec la clef racine et référencés par la notice de la communauté.

Une communauté créée par duplication reçoit un nouvel identifiant de domaine et un nouveau registre. Elle n’hérite ni des copies ni des certificats de la communauté source. Les autres membres ne sont ajoutés qu’après validation de leur propre admission dans le nouveau domaine.

### Modification du registre

L’ajout, le retrait, la suspension technique, le rétablissement technique, le remplacement de la clef ou la révocation pour faute d’une copie produit un registre cible candidat de version `version_registre + 1`. La vue de transition référence ce registre cible. Elle est certifiée à une époque supérieure selon le registre source, ses signataires et l’ancien `C`, puis publiée avec son certificat qui lie explicitement les empreintes des registres source et cible.

Pour une décision déjà engagée, le registre source et `C` restent ceux référencés par ses attestations. Une modification ultérieure ne réécrit pas ce contexte et ne rend pas faux un certificat déjà vérifié. En revanche, une proposition encore non certifiée ne peut pas produire de nouveaux effets après la certification d’un registre plus récent pour le même domaine : elle doit être reprise avec le nouveau registre et une époque supérieure.

Les décisions déjà effectives demeurent des faits historiques. Leur remplacement ou leur compensation éventuelle suit une nouvelle décision certifiée, sans réécrire les anciens dossiers.

### Admission, départ et suspension des membres

- **Candidature, scénario 02.** Le clone technique ne crée aucune clef de copie et ne modifie ni le registre ni `C` avant l’admission validée.
- **Admission validée, scénarios 03a et 03b.** Dès que l’inscription du membre est validée dans le domaine, la transition qui ajoute son unique copie est déclenchée automatiquement si aucune copie n’est déjà inscrite pour ce `membre_id` dans ce registre. Il n’y a pas d’enrôlement discrétionnaire ultérieur. Lors d’un ajout, la copie devient active et `C` augmente de un lorsque le registre cible est certifié sous le registre source. Une réadmission sur le même compte dans le même domaine ne crée pas de doublon ; dans un nouveau domaine, elle ajoute la première copie de ce compte dans ce domaine.
- **Réadmission sur le même compte, scénario 04b.** La récupération des clefs personnelles ne crée pas de seconde copie et ne change pas `C`. Le remplacement éventuel de la clef de copie est une transition certifiée distincte.
- **Départ validé, scénario 38a.** La transition qui retire l’unique copie du membre est déclenchée automatiquement. Le retrait devient effectif et `C` diminue de un lorsque le registre cible est certifié. Le quorum est calculé sur le registre source, copie sortante comprise tant qu’elle y est active ; pour ce retrait seulement, sa signature reste recevable si la démission validée figure dans la vue. Si cette copie est hors ligne et que son attestation est nécessaire pour atteindre `3X > 2C`, le retrait reste provisoire : la démission est validée, mais ni le registre ni `C` ne changent, et la disponibilité peut être bloquée. Jusque-là, le registre source continue de gouverner les décisions déjà engagées.
- **Suspension des droits, scénario 40.** La copie reste inscrite et active, le registre et `C` ne changent pas, et elle peut continuer à attester techniquement une vue. Le membre suspendu reste exclu du corps électoral démocratique. Une suspension technique pour faute est un cas distinct, certifié séparément, et ne doit pas être déduite de la seule suspension des droits.

Les conséquences des comptes multiples en mode léger et l’invariant de compte unique encore requis en mode robuste sont ceux du §2. La règle automatique ne transforme pas une hypothèse de sécurité en garantie démontrée.

## 4. Protocole de certification

Une décision soumise à coordination suit les étapes suivantes :

1. **Construction de la vue.** Le proposant réunit les entrées canoniques, référence la version du registre et l’époque, calcule `empreinte_vue`, puis produit un dossier candidat et son résultat selon les règles du scénario.
2. **Diffusion.** La vue, le dossier et les références nécessaires sont diffusés aux copies éligibles par synchronisation, forge ou échange hors ligne.
3. **Examen local.** Chaque copie recalcule les empreintes et le résultat. Elle vérifie aussi les reçus signés, la chaîne du journal et la correspondance entre les actes acceptés et la liste de clôture selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. Elle refuse les références manquantes, les actes illégaux, les omissions prouvées non corrigées, les calculs divergents et un registre source qui n’est plus courant pour une nouvelle attestation.
4. **Attestation.** Si l’examen réussit et si la copie n’a pas déjà signé une autre vue pour ce domaine et cette époque, elle signe une attestation de vue et la conserve pour prouver sa non-équivocation.
5. **Collecte.** Le proposant réunit les attestations portant sur la même époque, la même version et le même registre source, ainsi que la même empreinte de vue. Les doublons de copie ne comptent qu’une fois et sont signalés.
6. **Certification.** Si `3X > 2C`, le certificat est assemblé. Tout vérificateur peut contrôler à nouveau le registre, les signatures, le quorum et le résultat avant de l’accepter.
7. **Effets effectifs.** Seule une transition accompagnée de ce certificat peut être enregistrée comme effective. Les effets référencent le certificat et conservent leurs `effet_id` stables et les identifiants déjà traités afin qu’un rejeu ne produise aucun doublon. Une correction certifiée applique les mêmes effets idempotents ou journalise leurs compensations, sans double restitution.
8. **Échec ou nouvelle vue.** Si le quorum n’est pas atteint, aucun effet effectif n’est produit. Le scénario décide si le vote reste ouvert, et une nouvelle tentative utilise une époque supérieure.

Une attestation ne dispense pas de recalculer le résultat. Elle prouve que la copie a accepté une vue, pas que le proposant peut lui faire adopter un résultat arbitraire.

Pour le scénario 05, les attestations certifient une vue dont le quorum sur les engagements et la majorité sont atteints et ont été recalculés. Elles ne sont ni des votes supplémentaires ni des cosignatures du dépouillement par des membres. Le certificat technique ne remplace aucun de ces deux seuils démocratiques et ne dispense pas du rejeu indépendant prévu par le scénario.

## 5. Équivocation, remplacement et rejeu

### Équivocation

Deux attestations valides de la même copie, pour le même domaine et la même époque mais pour des empreintes de vue différentes, constituent une **preuve d’équivocation**. Elles sont conservées et signalées. La copie concernée ne peut plus être tenue pour honnête dans ce contexte.

Le retrait ou la suspension de cette copie du registre nécessite une transition de registre certifiée. La preuve d’équivocation ne modifie pas rétroactivement `C` ni les anciens dossiers.

Si deux certificats concurrents pour une même époque sont néanmoins présentés, les applications refusent les effets concurrents, conservent les deux dossiers et alertent sur une violation de l’hypothèse de sécurité ou sur un défaut d’implémentation.

### Remplacement d’une décision

Une sélection reste révisable si le scénario applicable le permet. Tout remplacement utilise une vue nouvelle, une époque strictement supérieure et un nouveau certificat. Pour un même objet de décision, l’état courant retenu est celui du certificat valide d’époque la plus élevée. Cette précédence générale ne rouvre pas un conflit de jeton déjà clos par une résolution certifiée, selon la règle spécifique de [[rKA Dossiers de calcul et seuils entiers]].

Un ancien certificat reste vérifiable comme preuve historique, mais ne peut pas écraser un état plus récent ni déclencher à nouveau des effets déjà produits.

Une correction d'omission prouvée suit cette règle de remplacement. Elle référence le dossier et le certificat antérieurs, la preuve de réception dans les temps, la vue corrigée et le résultat recalculé selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. Elle est enregistrée dans le journal en ajout seul et supplée l'ancien résultat sans l'effacer. Les actes dépendants sont réexaminés et un nouveau vote est requis si leurs entrées ont changé.

### Rejeu et actes tardifs

Le rejeu du même certificat est une opération sans effet. Les restitutions, notifications et inscriptions référencent les identifiants des effets déjà appliqués.

Un acte reçu après la construction d’une vue ne modifie ni son empreinte ni son dossier. Il reste en attente pour une vue ultérieure. Seule une correction d'un acte valide prouvé reçu dans les temps mais omis à tort peut suppléer le dossier clos par une nouvelle vue certifiée ; un acte réellement tardif ne le peut pas. Un certificat ne peut pas être réutilisé pour un autre domaine, une autre époque, une autre décision ou un autre résultat. Pour un conflit de jeton déjà clos par une résolution certifiée, le §2.4 de [[rKA Dossiers de calcul et seuils entiers]] fait exception : un acte concurrent tardif du parent résolu est conservé pour audit mais reste sans effet.

## 6. Périmètre initial et limites

Le périmètre initial couvre les scénarios 05, 31a et 31b, ainsi que les transitions exclusives de jetons du scénario 30a :

- certification de la modification de la charte communautaire du scénario 05 après établissement du quorum démocratique et de la majorité, avant son application effective ;
- constitution du dossier candidat de sélection ;
- certification avant enregistrement de la sélection effective ;
- restitution des jetons et information confirmée des membres ;
- certification de la constitution effective de l’Équipe de mise en œuvre du couple `(Problème, Proposition d'Action)` après acceptations signées pour ce couple ;
- certification de la désélection et de ses notifications ;
- remplacement d’une sélection par une époque supérieure ;
- certification des allocations et retraits de jetons sur leur historique, avant qu’ils ne deviennent effectifs.

Pour les scénarios 31a et 31b, la coordination certifie des décisions propres à chaque couple `(Problème, Proposition d'Action)`. Elle ne contrôle ni la mise en œuvre, qui est hors du périmètre de reteKuneAgi, ni les intersections entre les Équipes de couples différents : intersection vide, partielle, inclusion dans un sens ou l'autre et identité sont toutes possibles.

Pour le scénario 05, la modification de `_Community.md` affecte une ressource unique et nécessite donc un certificat avant effet. La vue lie la charte source, la modification candidate, le corps électoral, les actes du scrutin et le résultat recalculé. L'éligibilité d'une copie à attester est technique et indépendante de son appartenance au corps électoral. Le `X` des engagements valides dans le calcul démocratique et le `X` des attestations dans le quorum technique ne sont jamais interchangeables, selon [[rKA Dossiers de calcul et seuils entiers]]. La signature de clôture et le rejeu par le Vérificateur ne constituent pas des cosignatures du résultat. Après un résultat démocratique favorable, l'absence de certificat valide laisse la charte courante effective et le résultat provisoire ; une nouvelle tentative du même dossier clos utilise une époque strictement supérieure, sans rouvrir le vote ni exiger de cosignature. Un résultat démocratique défavorable est clos sans certification. Après certification d'un résultat favorable, l'application de la nouvelle charte est idempotente et les attestations tardives alimentent une vue ultérieure.

Les jugements du scénario 30b et les actes signés du scénario 30a peuvent continuer à être produits hors ligne. Leur intégration à une décision effective utilise une vue certifiée. Les jugements n’exigent pas de certificat individuel : ils sont inclus dans la vue de sélection du couple `(Problème, Proposition d'Action)` auquel ils se rapportent, sans être réutilisés pour un autre Problème. Les allocations et retraits de jetons exigent en revanche la certification de leur historique avant de modifier les compteurs effectifs.

Pour une nouvelle allocation, la vue certifiée conserve l'empreinte de la charte dont le plafond s'applique. Une réduction ultérieure n'invalide pas les allocations antérieures et ne crée aucun retrait automatique : elles restent effectives et conservent leur poids selon la population du calcul jusqu'à leur retrait délibéré selon le scénario 30a ou leur restitution selon le scénario 31a. Toute allocation postérieure utilise le plafond de sa propre vue certifiée. Les anciens dossiers restent rejouables avec l'ancienne charte et l'ancienne liste de membres selon le §2.5 de [[rKA Dossiers de calcul et seuils entiers]].

**Règle des allocations concurrentes :** certifier la sélection du scénario 31a ne résout pas, à lui seul, deux allocations concurrentes du même jeton décrites au §4.9 de l’audit 01. Les actes incompatibles présents dans une même vue sont marqués **en conflit et indisponibles pour le comptage**, sans que le certificat choisisse un gagnant. Une résolution signée par le propriétaire, référencant les actes concurrents, doit être incluse dans une nouvelle vue certifiée avant toute nouvelle allocation effective du jeton. Les formats canoniques, l’invalidation des résolutions concurrentes avant certification et le maintien d’une résolution certifiée face aux actes tardifs sont définis dans [[rKA Dossiers de calcul et seuils entiers]].

L’extension aux votes de groupe, aux admissions, exclusions, publications, clôtures et aux autres scrutins de charte n’est pas implicite. Le scénario 05 déclare expressément le certificat pour la modification de la charte communautaire. Chaque autre scénario concerné doit déclarer si son résultat est seulement provisoire ou s’il exige un certificat avant effet.

## 7. Vérification indépendante

Le Vérificateur, une application ou un tiers doit pouvoir rejouer les contrôles suivants hors ligne :

1. obtenir les registres source et cible référencés, la vue, le dossier, les attestations et le certificat ;
2. vérifier l’identifiant du domaine, l’époque, les versions de registre, l’objet de décision et toutes les empreintes canoniques ;
3. recalculer la liste active et `C` depuis le registre source référencé, puis refuser tout doublon de `membre_id`, de `copie_id` ou de clef publique parmi les copies inscrites ;
4. vérifier que chaque signataire est une copie éligible de ce registre source et que sa signature est valide ; lorsque le scénario l'exige, vérifier aussi que son `membre_id` correspond à un membre valide pour la transition, sans exiger pour le scénario 05 l'appartenance au corps électoral ;
5. refuser les doublons, les attestations pour une autre époque, une autre version ou un autre registre source, une autre vue, et examiner les preuves d’équivocation ;
6. compter `X` copies distinctes et rejouer la comparaison entière stricte `3X > 2C` ;
7. recalculer les populations, mesures, seuils démocratiques et le résultat depuis la vue selon [[rKA Dossiers de calcul et seuils entiers]] et le scénario applicable ;
8. vérifier que le dossier et le résultat référencés par le certificat correspondent exactement à ce recalcul ;
9. pour une modification de registre, vérifier que la version cible suit immédiatement la version source et que le certificat lie les deux empreintes ; pour le scénario 05, vérifier que les registres source et cible sont identiques et que les empreintes de la charte source et de la modification candidate correspondent exactement à la vue et au dossier ; pour une autre décision ordinaire, vérifier que les registres source et cible sont identiques ;
10. vérifier la précédence des époques et des versions de registre avant de retenir un état courant ;
11. appliquer les effets une seule fois, même si le certificat est reçu plusieurs fois ;
12. pour une correction, vérifier la réclamation, le reçu ou la preuve signée du journal, la réception dans les temps, la validité et la révision courante de l'acte omis, le recalcul déterministe, la précédence de la nouvelle époque et les `effet_id` ou compensations, sans effacer l'ancien dossier.

L’export public nécessaire à ce contrôle ne contient ni clefs privées, ni données d’identité en clair, ni messages privés.

## 8. Vecteurs de test normatifs

Le document [[rKA Dossiers de calcul et seuils entiers]] porte les valeurs sérialisées et les empreintes. Les cas fonctionnels minimaux sont les suivants :

- **Bornes du seuil** : `C = 3` exige `X = 3` ; `C = 6` exige `X = 5`. Les valeurs `X = 2` et `X = 4` respectivement sont refusées.
- **Hypothèse byzantine** : `C = 4` tolère au plus `B = 1` ; `C = 7` tolère au plus `B = 2`. Le cas `C = 7, B = 3` est hors garantie et doit être signalé comme tel.
- **Intersection de quorums** : avec `C = 7` et `B ≤ 2`, deux groupes de cinq signataires ont au moins trois copies en commun, donc au moins une copie honnête. Deux vues différentes ne peuvent pas obtenir toutes deux un certificat pour la même époque.
- **Partitions** : avec `C = 4`, une partition `2 + 2` ne certifie rien ; avec `C = 5`, `3 + 2` ne certifie rien ; avec `C = 7`, `4 + 3` ne certifie rien. Les actes signés restent provisoires.
- **Copies hors ligne** : elles demeurent dans `C`. Les retirer du dénominateur pour faciliter le quorum est interdit sans nouvelle version certifiée du registre.
- **Identités** : identifiants de copie ou de membre dupliqués, signataires absents du registre, plusieurs copies utilisant la même clef et miroirs non indépendants sont refusés ou signalés.
- **Cycle de vie** : une admission validée ajoute automatiquement une seule copie et, après certification, `C` passe de `n` à `n + 1` ; une seconde copie pour le même `membre_id` est refusée ; un départ retire cette copie et, après certification, `C` revient à `n` ; une suspension des droits conserve la copie active et laisse `C` inchangé. Avec `C = 3`, une copie sortante hors ligne laisse seulement deux attestations possibles : `X = 2` ne satisfait pas `3X > 2C`, donc le retrait n’est pas effectif et `C` reste égal à 3.
- **Comptes multiples** : en mode léger, deux comptes validés d’une même personne produisent deux `membre_id` et deux copies, avec recalcul de `C` et de `B`, puis évaluation de `3B < C` ; en mode robuste, une succession A puis B créant deux comptes actifs pour un même hashcode doit être refusée par l’invariant de compte unique, pas seulement par le registre des copies.
- **Époques** : certificat périmé, deux certificats pour une époque, changement de registre pendant une décision et tentative d’écraser une époque supérieure par une ancienne sont refusés pour les nouveaux effets.
- **Équivocation** : deux signatures de la même copie pour deux vues d’une même époque produisent une preuve conservée et une alerte.
- **Actes tardifs et rejeu** : un acte tardif alimente la vue suivante ; le rejeu d’un certificat ne produit ni double restitution, ni double inscription, ni double notification effective.
- **Bulletin omis avec reçu** : la preuve de réception dans les temps impose un recalcul sur une vue corrigée ; la correction reçoit une époque supérieure et un nouveau certificat lorsque requis, sans effacer l'ancien résultat.
- **Bulletin omis sans reçu** : une allégation sans autre preuve signée est journalisée mais ne change pas le résultat ; une acceptation prouvée par le journal reste corrigible.
- **Correction après publication et effets** : le nouveau dossier supplée l'ancien, les actes dépendants sont réexaminés et les restitutions, inscriptions ou notifications sont idempotentes ou compensées une seule fois ; un conflit de compensation est signalé.
- **Réduction du plafond de jetons** : après un passage de sept à cinq, les sept allocations antérieures restent valides sans retrait automatique et, pour les titulaires compris dans la population du calcul, comptées ; une nouvelle allocation est refusée tant que le total du titulaire est supérieur ou égal à cinq, puis acceptée si le total résultant ne dépasse pas cinq après retraits ou restitutions. L'ancien dossier reste rejoué avec son ancienne charte et son ancienne liste de membres.
- **Modification de charte, scénario 05** : un résultat démocratique favorable sans certificat laisse la charte courante effective ; un certificat portant sur une autre modification, un autre corps électoral, une autre époque ou un autre registre est refusé. Après un certificat valide, le rejeu ne produit qu'une application. Une nouvelle tentative du même dossier clos utilise une époque supérieure, sans rouvrir le vote ni ajouter de cosignature.
- **Absence de certificat** : un dossier local bien formé et correctement calculé ne suffit à aucun effet effectif.

## 9. Documents et scénarios liés

- [[rKA Dossiers de calcul et seuils entiers]] : sérialisation canonique, formats JSON, empreintes, comparaisons entières, vecteurs sérialisés, reçus signés, journal en ajout seul, recours et corrections d'omissions prouvées.
- [[rKA Glossaire métier]] : définitions partagées et distinction entre quorum technique et majorités démocratiques.
- [[rKA Jugement majoritaire : algorithme et vecteurs de test]] : calculs majoritaires inchangés, avec certificat externe lorsque le scénario l’exige.
- [[rKA Scénario 05 : Modifier la charte par un scrutin scellé]] : modification de la charte communautaire soumise à l'unicité forte, sans cosignature du dépouillement et avec nouvelle tentative de certification à époque supérieure.
- Scénarios 31a et 31b : application initiale à la sélection, à la mise en œuvre et à la désélection.
- Scénario 30a : certification des historiques de jetons, actes tardifs, limite des allocations concurrentes et maintien transitoire après réduction de charte ; scénario 30b : jugements provisoires sans certificat individuel, rattachés à leur couple `(Problème, Proposition d'Action)` et intégrés à une vue de sélection certifiée de ce couple.
- Scénarios 01a, 01b, 02, 03a, 03b, 03c, 04a, 04b, 38a, 38b, 40 et 52 : initialisation et cycle de vie des domaines, registres et copies.
- Scénarios 32, 33, 51 et 25 : échange hors ligne, refus des transitions illégales, vérification par un tiers et notifications.

Retour à l’analyse : [[rKA Analyse]].