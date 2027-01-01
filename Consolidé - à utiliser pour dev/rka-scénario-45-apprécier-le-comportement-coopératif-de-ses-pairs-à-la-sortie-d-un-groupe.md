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
titre: rKA Scénario 45 Apprécier le comportement coopératif de ses pairs à la sortie d'un groupe  
type: document  
themes:
- genie-logiciel
- scenarios
- git
- workflow
- kuneagi  
resume: 'À la sortie d''un participant d''un groupe de travail, pour quelque raison que ce soit, chaque participant apprécie le comportement coopératif de ses pairs. Les appréciations, fichiers signés déposés dans le dépôt de communauté, nourrissent la Note de Comportement Coopératif, visible dans le profil, qui s''efface avec le temps selon une durée de demi-vie fixée par la charte. Les appréciations acceptées ont des reçus signés et un journal, avec contrôle de complétude et correction des omissions prouvées sans réinitialiser l''oubli temporel.'  
schema_version: 1  
uid: 01M9ZY9A2N3V8ZF7C4D6W8E0GS  
date_creation: 2026-12-09  
langue: fr  
date_modification: 2027-01-01  
metadata_verifiees: false

---

# **Apprécier le comportement coopératif de ses pairs à la sortie d'un groupe**

## Résumé

Alice quitte le groupe de travail constitué autour du Problème « Les vélos se rendant à la Coopérative des Tilleuls ne peuvent pas être stockés au sec et en sécurité », dont le travail est achevé. Chaque participant apprécie alors le comportement coopératif des autres : meilleur qu'attendu (+1), conforme (0), ou inférieur (−1). Les appréciations, fichiers signés déposés dans le dépôt de communauté, nourrissent la Note de Comportement Coopératif, visible dans le profil de chacun, qui s'efface avec le temps selon une durée de demi-vie fixée par la charte. Le calcul est rejouable par chaque application, et ne porte que sur le comportement dans le travail commun, jamais sur les opinions.

Chaque appréciation acceptée est journalisée puis donne lieu à un reçu signé `rKA-recu-acte-v1`, selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. Le Vérificateur rapproche reçus, journal `rKA-journal-scrutin-v1` et appréciations courantes avant de recalculer la note. Une omission prouvée donne lieu à un nouveau calcul qui supplée l'ancien sans effacer l'historique, en conservant les dates initiales et la demi-vie : la correction ne réinitialise pas l'oubli temporel. Les profils et notifications dépendants sont mis à jour avec des effets idempotents ou compensés ; une allégation sans preuve ne change pas automatiquement la note.

## Acteurs en jeu

- **Alice** : participante qui sort du groupe.
- **Les autres participants du groupe** : apprécient leurs pairs sortants, et sont appréciés à l'occasion de chaque sortie.
- **Application reteKuneAgi** : propose l'appréciation réciproque à chaque sortie, refait le calcul de la note à chaque synchronisation.
- **Dépôt de communauté** : reçoit les appréciations signées, porte les profils.
- **Vérificateur** : contrôle que l'auteur et la personne appréciée ont bien été participants du même groupe, l'unicité de l'appréciation par paire et par groupe, et que la valeur attribuée est l'une des trois.

## Prérequis

- Un participant cesse de l'être, pour quelque raison que ce soit : le travail du groupe est achevé et le contenu publié (scénario 21), le groupe est clos pour inactivité (scénario 46b), le participant quitte le groupe (scénario 15), est déclaré inactif (scénario 46a) ou en est exclu (scénario 44). Chacune de ces sorties déclenche l'appréciation réciproque.
- La charte fixe la durée de demi-vie de la Note de Comportement Coopératif (180 jours par défaut, valeur héritée de KuneAgi).

## Étapes du scénario

1. Alice sort du groupe, dont le travail est achevé : les applications des participants restants leur proposent d'apprécier Alice, et celle d'Alice de les apprécier tous. Quand c'est le groupe entier qui est clos, chacun apprécie tous les autres (scénarios 21 et 46b).
2. Chacun attribue son appréciation du comportement coopératif : meilleur qu'attendu (+1), conforme (0), ou inférieur (−1). Il n'apprécie que le comportement dans le travail commun, pas les opinions : la note n'est pas une cote de popularité.
3. Chaque appréciation est un fichier signé, déposé dans le dépôt de communauté. Après acceptation, l'autorité ou la copie réceptrice l'ajoute au journal `rKA-journal-scrutin-v1` et délivre un reçu signé `rKA-recu-acte-v1` liant le groupe, la paire concernée, l'`acte_id`, la `revision_acte`, l'empreinte de l'appréciation et l'événement de journal.
4. Le Vérificateur contrôle que l'auteur et la personne appréciée ont bien été participants du même groupe, qu'il n'existe qu'une appréciation par paire et par groupe, et que la valeur attribuée est bien l'une des trois ; une appréciation qui ne satisfait pas ces contrôles n'est pas prise en compte dans le calcul de la note. Il rapproche aussi les appréciations acceptées, les reçus signés, le journal et la liste retenue, puis journalise toute omission alléguée.
5. La Note de Comportement Coopératif d'un membre est un calcul que chaque application refait : la somme de ses appréciations, chacune comptant de moins en moins à mesure qu'elle vieillit, selon la durée de demi-vie fixée par la charte. Soient, pour décrire cette décroissance :
   - $T$ : la durée de demi-vie ;
   - $t$ : l'instant actuel ;
   - $t_0$ : l'instant où la Note de Comportement Coopératif valait $N_0$ ;
   - $N(t)$ : la Note de Comportement Coopératif à l'instant $t$ ;
   - $n(t)$ : les modifications apportées par les appréciations des pairs à l'instant $t$ ;
   - hypothèse : aucune appréciation des pairs entre l'instant $t_0$ et l'instant $t$.

   La note évolue alors ainsi :

   $$N(t) = n(t) + N_0 \times 2^{-\frac{t - t_0}{T}}$$

   D'où le nom de « durée de demi-vie » : lorsque $t - t_0 = T$, la Note de Comportement Coopératif héritée de la note à l'instant $t_0$ est deux fois plus petite que $N_0$.
6. La note et sa date s'affichent dans son profil (scénario 39). Un groupe qui contrôle sa composition la consulte avant d'admettre un nouveau participant (scénario 44) : la réputation coopérative circule d'un groupe de travail à l'autre.

7. Après le calcul ou l'affichage de la note, une réclamation `rKA-reclamation-omission-v1` est jointe au reçu ou à la preuve signée du journal. Si une appréciation valide reçue dans les temps a été omise, chaque application recalcule la note avec ses dates initiales et la demi-vie de la charte, puis publie un dossier `rKA-correction-scrutin-v1` qui supplée l'ancien sans réinitialiser l'oubli temporel. Les profils, notifications et votes du scénario 44 qui en dépendent sont réexaminés avec des effets idempotents ou compensés. Sans preuve, la note demeure inchangée automatiquement.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Al as Alice
    participant M as Autres participants
    participant C as Dépôt de communauté
    participant V as Vérificateur
    participant A as Application reteKuneAgi
    Al-->>M: Quitte le groupe, dont le travail est achevé
    M->>C: Déposent leur appréciation d'Alice, signée
    Al->>C: Dépose son appréciation de chacun, signée
    C-->>M: Reçus signés des appréciations acceptées
    C-->>Al: Reçu signé de ses appréciations acceptées
    C->>V: Demande le contrôle
    V-->>C: Même groupe, une appréciation par paire et par groupe, valeur autorisée
    V->>V: Rapproche appréciations, reçus, journal et liste retenue
    A->>C: Synchronise
    A->>A: Recalcule la note, avec l'oubli (demi-vie de la charte)
    A-->>Al: Note affichée dans son profil (scénario 39)
    opt Omission prouvée après calcul
        M->>V: Réclamation avec reçu ou preuve signée du journal
        V->>V: Recalcule avec les dates initiales et la demi-vie
        A->>A: Publie la note corrigée sans réinitialiser l'oubli temporel
    end
```

## Discussion

La Note de Comportement Coopératif figurait dans les besoins de KuneAgi dès 2011, où elle portait à la fois sur la qualité technique et sur le comportement ; KuneAgi n'a gardé en 2016 que la seconde, et reteKuneAgi la reprend. Le point délicat, que l'analyse nomme elle-même, est l'anonymat de ceux qui jugent : dans KuneAgi, le serveur taisait qui avait noté qui ; ici, chaque appréciation est un fichier signé, donc attribuable à un pseudonyme. L'appréciation des pairs est ainsi l'un des trois endroits où le passage au réparti ne va pas de soi, avec la vérification d'identité (scénarios 3a et 3b) et la modération (scénario 41). Enfin, l'oubli n'est qu'un calcul : les fichiers demeurent, et un historique signé et copié ne s'efface pas (scénario 38a) ; c'est la note qui s'efface avec le temps, pas les appréciations qui la fondent.

Cas d'utilisation : « Co-écrire une proposition en groupe de travail ». Retour à l'analyse : [[rKA Analyse]].