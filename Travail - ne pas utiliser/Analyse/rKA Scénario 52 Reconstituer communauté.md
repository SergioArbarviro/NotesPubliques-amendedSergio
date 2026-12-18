---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 52 — Reconstituer la communauté en cas de disparition de toutes les forges'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - decentralisation
  - cryptographie
  - reteKuneAgi
resume: 'Lorsque toutes les forges hébergeant les dépôts de la communauté ont disparu, un membre disposant de l’Annuaire Distribué recrée un dépôt de communauté et relance les membres de proche en proche. Chaque destinataire vérifie que le pseudonyme et la clé publique de l’expéditeur correspondent à l’un de ses membres amont avant de relayer le message et de rejoindre le nouveau dépôt.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# rKA Scénario 52 — Reconstituer la communauté en cas de disparition de toutes les forges

## Résumé

Toutes les forges utilisées par la Coopérative des Tilleuls ont disparu, y compris celles qui hébergeaient son dépôt de communauté.

L’Annuaire Distribué avait été activé. Chaque membre en détient une partie, qui lui permet de contacter par courriel ses cinq membres aval et de reconnaître les messages de réactivation provenant de ses cinq membres amont.

Fatou, membre de la communauté, prend l’initiative de recréer un dépôt de communauté, selon le scénario 01a. Elle transmet par courriel le lien vers ce nouveau dépôt à ses cinq membres aval, en indiquant son pseudonyme et sa clé publique.

Chaque destinataire vérifie que le pseudonyme et la clé publique reçus correspondent à l’une des cinq combinaisons pseudonyme–clé publique de ses membres amont. Si la vérification réussit, il relaie à son tour le lien vers le nouveau dépôt à ses cinq membres aval, en ajoutant son propre pseudonyme et sa clé publique, puis s’inscrit dans le nouveau dépôt.

La propagation se poursuit de proche en proche, jusqu'à ce que les membres aient été informés et aient rejoint le dépôt reconstitué.

## Acteurs en jeu

- **Fatou** : membre qui prend l'initiative de reconstituer la communauté.
- **Les membres aval de Fatou** : membres dont Fatou possède les adresses de courriel dans sa part de l'Annuaire Distribué.
- **Les membres amont de chaque destinataire** : membres dont le pseudonyme et la clé publique permettent de vérifier l'origine du message de réactivation.
- **Les autres membres de la communauté** : destinataires successifs du message de réactivation.
- **Application rKA** : permet de créer le nouveau dépôt, de vérifier les informations reçues et de rejoindre la communauté reconstituée.
- **Nouvelle forge** : héberge le nouveau dépôt de communauté.

## Prérequis

- Toutes les forges qui hébergeaient les dépôts de la communauté ont disparu.
- L'Annuaire Distribué était activé dans la communauté.
- Fatou dispose de sa part de l'Annuaire Distribué, comprenant notamment :
  - les pseudonymes de ses cinq membres aval ;
  - leurs adresses de courriel ;
  - les pseudonymes et clés publiques de ses cinq membres amont.
- Les autres membres disposent également de leur propre part de l'Annuaire Distribué.
- Les membres ont conservé leurs informations et fichiers personnels nécessaires à leur participation.

## Étapes du scénario

1. **Constat de la disparition des forges**

   Fatou constate que toutes les forges utilisées par la Coopérative des Tilleuls ont disparu, et que le dépôt de communauté n'est plus accessible.

   Elle décide de prendre l'initiative de reconstituer la communauté.

2. **Création d'un nouveau dépôt de communauté**

   Fatou crée un nouveau dépôt de communauté selon le scénario 01a.

   Elle crée une nouvelle communauté, avec une nouvelle notice et une nouvelle clé racine. Elle en devient le premier membre et la première autorité.

   Le nouveau dépôt est publié sur une forge disponible. Le nouveau QR code permet d'identifier le dépôt et de vérifier son authenticité.

3. **Premier envoi du message de réactivation**

   Fatou adresse un courriel individuel à chacun de ses cinq membres aval dont elle possède l'adresse dans sa part de l'Annuaire Distribué.

   Ce courriel contient :
   - le lien vers le nouveau dépôt de communauté ;
   - le pseudonyme de Fatou ;
   - sa clé publique ;
   - la demande de vérifier son identité dans l'Annuaire Distribué du destinataire ;
   - l'instruction de relayer le message à ses propres membres aval si cette vérification est concluante, puis de s'inscrire dans le nouveau dépôt.

4. **Vérification par les destinataires**

   Chaque destinataire examine le courriel reçu et compare le pseudonyme et la clé publique de l'expéditeur aux cinq combinaisons pseudonyme–clé publique de ses membres amont, conservées dans sa part de l'Annuaire Distribué.

   - Si le pseudonyme et la clé publique correspondent à l'une de ces combinaisons, le destinataire considère le message comme provenant d'un membre amont connu.
   - Si aucune correspondance n'est trouvée, il ne relaie pas le message sur la foi de cet envoi.

5. **Relais du message de réactivation**

   Après vérification positive, le destinataire transmet à son tour un courriel individuel à chacun de ses cinq membres aval dont il possède l'adresse.

   Ce courriel contient :
   - le lien vers le nouveau dépôt de communauté ;
   - le pseudonyme de l'expéditeur ;
   - sa propre clé publique ;
   - la demande de vérification du pseudonyme et de la clé publique au regard de l'Annuaire Distribué du destinataire ;
   - les instructions de relais et d'inscription.

6. **Inscription dans le nouveau dépôt**

   Après avoir vérifié l'origine du message, chaque membre rejoint le nouveau dépôt de communauté.

   Il suit la procédure d'inscription correspondante et y est enregistré avec son pseudonyme et ses clés publiques.

   Le membre peut ensuite participer à la communauté reconstituée.

7. **Propagation de proche en proche**

   Les étapes de vérification, de relais et d'inscription se répètent de proche en proche.

   Chaque membre qui reçoit un message vérifie l'identité pseudonyme–clé publique de son expéditeur à partir de sa propre liste de membres amont avant de transmettre le lien à ses membres aval.

   La propagation permet ainsi de retrouver progressivement les membres de la communauté sans dépendre d'une liste centrale de leurs coordonnées.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant F as Fatou
    participant N as Nouveau dépôt
    participant A as Application rKA
    participant M as Membres aval
    participant R as Membres suivants

    Note over F: Toutes les forges ont disparu
    F->>A: Décide de reconstituer la communauté
    A->>N: Crée un nouveau dépôt selon le scénario 01a
    N-->>F: Nouveau lien et QR code

    loop Pour chacun des cinq membres aval
        F->>M: Courriel avec lien, pseudonyme et clé publique
        M->>M: Vérifie l'expéditeur dans ses cinq membres amont
        alt Correspondance trouvée
            M->>A: Rejoint le nouveau dépôt
            M->>R: Relaye le lien avec son pseudonyme et sa clé publique
            R->>R: Vérifie l'expéditeur dans ses cinq membres amont
            Note over M,R: Le relais se poursuit de proche en proche
        else Aucune correspondance
            Note over M: Ne relaie pas le message
        end
    end

    Note over F,R: Reconstitution progressive de la communauté
```

## Conclusion

L'Annuaire Distribué permet à la communauté de retrouver ses membres même lorsque toutes les forges qui hébergeaient ses dépôts ont disparu.

La reconstitution ne repose pas sur un serveur central ni sur une liste centrale de coordonnées. Chaque membre utilise sa propre part de l'Annuaire Distribué pour reconnaître les messages de ses membres amont et transmettre le lien vers le nouveau dépôt à ses membres aval.

La vérification du pseudonyme et de la clé publique à chaque étape limite la possibilité qu'un tiers extérieur au réseau déclenche une propagation en se faisant passer pour un membre connu.

## Points restant à préciser

1. **Reconstitutions concurrentes :** l'analyse indique que chaque membre peut prendre l'initiative de recréer un dépôt. Elle ne précise pas comment traiter le cas où plusieurs membres créent indépendamment plusieurs nouveaux dépôts de communauté. Faut-il prévoir un mécanisme permettant de choisir un dépôt de référence ou de réunir les membres dans une seule communauté reconstituée ?

2. **Restauration des contenus et de l'historique :** les sources décrivent la recréation du dépôt de communauté et la réactivation du réseau de membres, mais ne précisent pas comment restaurer les dépôts des groupes de travail, les Problèmes, les Propositions d'Action, les scrutins et leurs historiques à partir des copies personnelles conservées par les membres.

3. **Continuité des clés et de l'identité de la communauté :** le nouveau dépôt est créé selon le scénario 01a, qui prévoit une nouvelle clé racine. Les modalités de continuité entre l'ancienne communauté et la communauté reconstituée, notamment pour l'identification du nouveau dépôt comme successeur de l'ancien, ne sont pas définies dans les sources.

## Références

- **Présentation générale de reteKuneAgi** : fonctionnement sans forge, échanges de dépôts de la main à la main, architecture des dépôts et signatures.
- **rKA Analyse** :
  - Scénario 01a — Fonder une communauté à partir de rien.
  - Scénario 03c — Admettre un candidat lorsque l'Annuaire Distribué est actif.
  - Scénario 38b — Quitter la communauté lorsque l'Annuaire Distribué est actif.
  - Scénario 52 — Reconstituer la communauté en cas de disparition de toutes les forges.
- **rKA Glossaire métier** : Communauté, Dépôt, Forge, Annuaire Distribué, Membre, Fiche de membre, Clé, Signature, Synchronisation.