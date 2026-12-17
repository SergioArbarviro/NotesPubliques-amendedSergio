---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 45 : Apprécier le comportement coopératif de ses pairs à la sortie d’un groupe'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - cryptographie
  - reteKuneAgi
resume: 'Scénario d’appréciation réciproque du comportement coopératif des participants lorsqu’un membre quitte un groupe de travail ou lorsque celui-ci est clos. Les appréciations alimentent une note calculée et actualisée dans le temps, dont l’influence décroît avec leur ancienneté.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Apprécier le comportement coopératif de ses pairs à la sortie d'un groupe

## Résumé

Alice quitte le groupe de travail « Des vélos partagés », dont le travail est achevé. Chaque participant apprécie alors le comportement coopératif des autres : meilleur qu'attendu, conforme aux attentes, ou inférieur aux attentes.

Les appréciations reçues par chaque membre alimentent sa Note de Comportement Coopératif, qui est calculée à partir de l'ensemble des appréciations antérieures et dont l'influence décroît avec le temps. Cette note figure dans le profil du membre et peut notamment être consultée par les participants d'un groupe qui contrôle sa composition a priori (scénario 44).

La Note de Comportement Coopératif est systématiquement présente dans le profil de chaque membre.

## Acteurs

- **Alice** : participante qui quitte le groupe.
- **Autres participants** : membres du groupe qui apprécient le comportement coopératif d'Alice et reçoivent son appréciation.
- **Application rKA** : permet de saisir les appréciations, les enregistre dans le dépôt de communauté et calcule les Notes de Comportement Coopératif.
- **Dépôt de communauté** : conserve les appréciations et les données nécessaires au calcul des notes.
- **Vérificateur logiciel** : contrôle la validité technique des appréciations et leur conformité aux règles du scénario.

## Prérequis

- Un participant cesse d'appartenir à un groupe de travail, quelle qu'en soit la raison :
  - départ volontaire, conformément au scénario 15 ;
  - exclusion par un vote du groupe, conformément au scénario 44 ;
  - éviction pour inactivité, conformément au scénario 46a ;
  - clôture du groupe de travail, conformément aux scénarios 21 ou 46b.
- Les participants concernés disposent des informations nécessaires pour apprécier le comportement coopératif de leurs pairs dans le cadre du travail commun.
- La Charte définit la durée de demi-vie de la Note de Comportement Coopératif : au terme de cette durée, l'influence des appréciations antérieures est divisée par deux. La valeur par défaut est de 180 jours.

## Déroulement

1. **Déclenchement des appréciations**

   Lorsqu'un participant quitte un groupe de travail, les applications des autres participants leur proposent d'apprécier son comportement coopératif. L'application du participant sortant lui propose, réciproquement, d'apprécier chacun des participants qui restent dans le groupe.

   Lorsque le groupe entier est clos, tous les participants s'apprécient mutuellement : chacun apprécie tous les autres membres du groupe.

2. **Attribution des appréciations**

   Chaque participant attribue à chacun des membres qu'il doit apprécier l'une des trois valeurs suivantes :

   - **+1** : comportement coopératif meilleur que ce à quoi le participant s'attendait ;
   - **0** : comportement coopératif conforme à ses attentes ;
   - **−1** : comportement coopératif inférieur à ses attentes.

   L'appréciation porte exclusivement sur le comportement coopératif observé dans le travail commun. Elle ne porte pas sur les opinions exprimées par la personne, ni sur son accord ou son désaccord avec les positions défendues par les autres participants.

3. **Enregistrement des appréciations**

   Chaque appréciation est enregistrée sous la forme d'un fichier dans le dépôt de communauté.

   Le vérificateur logiciel contrôle notamment :
   - que l'auteur de l'appréciation et la personne appréciée ont bien participé au même groupe de travail ;
   - qu'il n'existe pas déjà une appréciation du même auteur envers la même personne pour ce groupe ;
   - que la valeur attribuée est l'une des trois valeurs autorisées.

   Une appréciation qui ne satisfait pas ces contrôles n'est pas prise en compte dans le calcul de la note.

4. **Calcul de la Note de Comportement Coopératif**

   La Note de Comportement Coopératif d'un membre est calculée à partir de l'ensemble des appréciations valides qu'il a reçues.

   Chaque appréciation contribue à la note en fonction de sa valeur (+1, 0 ou −1) et de son ancienneté. Son influence décroît progressivement avec le temps, selon la durée de demi-vie définie dans la Charte.

   Chaque application peut recalculer la note à partir des appréciations enregistrées et des règles définies par la Charte. Le résultat ne dépend donc pas d'un calcul central effectué par un serveur unique.

5. **Affichage de la note dans le profil**

   La Note de Comportement Coopératif et la date de sa dernière mise à jour sont affichées dans le profil du membre.

   Lorsqu'un groupe de travail contrôle sa composition a priori, ses participants peuvent consulter cette note lorsqu'ils examinent une candidature, conformément au scénario 44.

6. **Actualisation au fil du temps**

   À mesure que les appréciations vieillissent, leur influence sur la note décroît selon la durée de demi-vie définie dans la Charte.

   La note est recalculée par les applications à partir des appréciations conservées dans le dépôt de communauté. Les fichiers d'appréciation restent dans l'historique : c'est leur influence dans le calcul qui diminue, et non les fichiers eux-mêmes qui sont effacés.

## Diagramme de séquence

```mermaid id="lq8m58"
sequenceDiagram
    participant A as Alice
    participant P as Autres participants
    participant App as Applications rKA
    participant C as Dépôt de communauté
    participant V as Vérificateur logiciel

    Note over A,P: Alice quitte le groupe de travail

    P->>App: Demandent à apprécier Alice
    A->>App: Demande à apprécier chaque participant restant

    P->>App: Attribuent une appréciation (+1, 0 ou -1)
    A->>App: Attribue une appréciation à chacun des autres participants

    App->>C: Déposent les fichiers d'appréciation
    C->>V: Soumet les appréciations au contrôle
    V->>V: Vérifie la participation commune et l'unicité des appréciations
    V-->>C: Confirme les appréciations valides

    App->>C: Synchronisent les appréciations
    App->>App: Recalculent les Notes de Comportement Coopératif
    App-->>A: Affiche la note actualisée dans le profil
```

## Conclusion

La Note de Comportement Coopératif est systématiquement présente dans le profil de chaque membre. Elle permet de tenir compte de l'expérience de travail collectif des membres dans les groupes auxquels ils ont participé.

À la sortie d'un participant, les appréciations sont réciproques : les membres restants apprécient le participant sortant, qui apprécie à son tour chacun d'eux. À la clôture d'un groupe, tous les participants s'apprécient mutuellement.

Les appréciations sont conservées dans le dépôt de communauté. Leur influence sur la note décroît progressivement selon la durée de demi-vie définie par la Charte. Chaque application peut reproduire le calcul à partir des données conservées.

## Points restant à préciser

- **Confidentialité et attribution des appréciations** : dans un système distribué, les fichiers d'appréciation doivent être vérifiables. S'ils sont signés individuellement et conservés dans le dépôt de communauté, leur auteur peut être identifiable. Il reste à déterminer si les appréciations sont publiées avec l'identité de leur auteur, agrégées ou protégées d'une autre manière. Le fonctionnement de KuneAgi, dans lequel le serveur central masquait l'identité de l'auteur de chaque appréciation, ne peut pas être transposé directement sans mécanisme supplémentaire.
- **Formule exacte de calcul de la note** : le principe de décroissance de l'influence des appréciations selon une durée de demi-vie est défini, mais la formule mathématique précise du calcul doit être spécifiée afin que toutes les applications produisent exactement le même résultat.

## Références

- **Présentation générale de reteKuneAgi** : section 3.2, « La gestion des indésirables ».
- **Analyse succincte de reteKuneAgi** : scénarios 15, 21, 44, 45, 46a et 46b.
- **Glossaire métier de reteKuneAgi** : Note de Comportement Coopératif ; paramètres quantitatifs de la Charte.
- **KuneReti** : Scénario 45 — Apprécier ses pairs à la sortie d'un groupe.