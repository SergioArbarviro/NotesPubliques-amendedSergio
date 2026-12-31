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
titre: 'rKA Scénario 52 : Reconstituer la communauté en cas de disparition de toutes les forges'
type: document
themes:
- genie-logiciel
- scenarios
- gouvernance
- cryptographie
- kuneagi
resume: 'Scénario de reconstitution de la communauté après la disparition de toutes les forges, y compris celles qui portaient le dépôt de communauté : l''Annuaire Distribué (scénario 3c), activé avant la disparition, est le seul lien restant entre les membres ; Fatou recrée le dépôt d''une nouvelle communauté (scénario 01a) et envoie par courriel le lien, avec son pseudonyme et sa clef publique, à ses cinq membres aval, avec mission pour chaque destinataire de vérifier la combinaison reçue contre ses cinq membres amont, si oui de rediffuser le lien à ses propres membres aval avec son pseudonyme et sa clef publique, et de s''inscrire sur le nouveau dépôt, la propagation rejoignant les membres de proche en proche. Scénario propre à reteKuneAgi, sans équivalent dans KuneReti. Chaque inscription validée ajoute automatiquement la copie unique du compte dans le nouveau domaine.'
schema_version: 1
uid: 01M9ZW7H4KYS3TD9QFV2BX6RMN
date_creation: 2026-12-18
langue: fr
date_modification: 2026-12-31
metadata_verifiees: false
---

# **Reconstituer la communauté en cas de disparition de toutes les forges**

## Résumé

Toutes les forges de la communauté ont disparu, y compris celles qui portaient le dépôt de la communauté : plus aucun dépôt n'est accessible. L'Annuaire Distribué (scénario 3c) avait été activé : chaque membre détient, sur son appareil, une part où figurent les combinaisons pseudonyme + clef publique de ses cinq membres « amont » et l'adresse de courriel de ses cinq membres « aval ». Fatou prend l'initiative de la reconstitution : elle recrée le dépôt d'une nouvelle communauté (scénario 01a), puis transmet par courriel le lien vers ce nouveau dépôt à ses cinq membres aval, en incluant son pseudonyme et sa clef publique, avec mission pour eux de vérifier que cette combinaison correspond bien à l'une de leurs cinq combinaisons « amont » ; si oui, de rediffuser le lien auprès de leurs propres cinq membres aval, en y ajoutant leur pseudonyme et leur clef publique, et de s'inscrire sur le nouveau dépôt. De proche en proche, chaque membre atteint vérifie, rediffuse et s'inscrit : la communauté se reconstitue.

Comme ce scénario crée une nouvelle communauté, il crée aussi un nouveau domaine de coordination, un registre initial de version zéro et une époque initiale zéro. La fiche initiale de Fatou est validée selon le scénario 01a et porte son unique copie, ce qui amorce le registre avec `C = 1`. Chaque inscription ensuite validée déclenche automatiquement l'ajout de l'unique copie du nouveau compte, sans héritage des anciennes copies ni enrôlement discrétionnaire et au plus une copie inscrite par `membre_id`. Les anciens certificats ne sont pas réutilisables dans ce nouveau domaine selon [[rKA Coordination des vues et certificats de quorum]]. Une reconstitution qui voudrait au contraire préserver le même domaine devrait d'abord récupérer d'anciennes copies complètes, le registre et l'historique signés, puis démontrer la continuité des versions et des époques ; la seule disparition des forges ne suffit pas à établir cette continuité.

## Acteurs en jeu

- **Fatou** : membre de la communauté disparue, détient une part de l'Annuaire Distribué ; recrée le dépôt d'une nouvelle communauté (scénario 01a) et lance la propagation.
- **Les cinq membres « aval » de Fatou** : reçoivent son courriel, vérifient la combinaison contre leurs membres « amont », rediffusent et s'inscrivent.
- **Les autres membres** : rejoints de proche en proche par la propagation, vérifient, rediffusent et s'inscrivent à leur tour.
- **Application reteKuneAgi** : recrée le dépôt de la nouvelle communauté (scénario 01a).
- **Annuaire Distribué** : les parts détenues par chaque membre sur son appareil, seul lien subsistant entre les membres une fois les forges disparues.

## Prérequis

- L'Annuaire Distribué avait été activé dans la communauté (scénario 3c) : chaque membre détient une part où figurent les combinaisons pseudonyme + clef publique de ses N membres « amont » et l'adresse de courriel de ses N membres « aval » (N = 5 par défaut, Glossaire métier).
- Toutes les forges de la communauté ont disparu, y compris celles qui portaient le dépôt de la communauté.
- Fatou est membre de la communauté disparue et détient une part de l'Annuaire Distribué.

## Étapes du scénario

1. Toutes les forges de la communauté ont disparu, y compris celles qui portaient le dépôt de la communauté : plus aucun dépôt n'est accessible. Seul subsiste l'Annuaire Distribué (scénario 3c) : les parts détenues par chaque membre sur son appareil, où figurent les combinaisons pseudonyme + clef publique de ses N membres « amont » et l'adresse de courriel de ses N membres « aval » (N = 5 par défaut).
2. Fatou, qui détient une part de l'Annuaire Distribué, prend l'initiative de recréer le dépôt d'une nouvelle communauté (scénario 01a) ; tout membre peut prendre cette initiative.
3. Depuis sa part, elle transmet par courriel le lien vers ce nouveau dépôt aux cinq membres « aval » dont elle a l'adresse de courriel. Son courriel inclut son pseudonyme et sa clef publique, et donne à ses destinataires la mission suivante : (1) vérifier que le pseudonyme et la clef publique du courriel correspondent bien à l'une de leurs cinq combinaisons pseudonyme + clef publique « amont » ; si oui, (2) rediffuser le lien vers le nouveau dépôt auprès de leurs cinq membres « aval » respectifs, dont ils ont l'adresse de courriel, en y ajoutant leur propre pseudonyme et leur clef publique ; et (3) s'inscrire sur ce nouveau dépôt.
4. Chaque destinataire vérifie la combinaison reçue dans sa part. Si elle figure parmi ses membres « amont », il exécute la mission : il rediffuse le courriel à ses cinq membres « aval », en y ajoutant son pseudonyme et sa clef publique, et s'inscrit sur le nouveau dépôt ; ses destinataires vérifient à leur tour, et ainsi de suite. Si la combinaison n'y figure pas, le courriel ne provient pas d'un de ses membres « amont » : il ne le relaie pas.
5. La propagation rejoint ainsi les membres de proche en proche, chacun s'inscrivant sur le nouveau dépôt après avoir vérifié son émetteur : la communauté se reconstitue. Dès que chaque inscription est validée, l'ajout de l'unique copie du compte est déclenché automatiquement ; la copie devient active après certification, sans seconde copie pour le même `membre_id`.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant F as Fatou
    participant D as Nouveau dépôt de communauté
    participant A as Cinq membres aval de Fatou
    participant B as Leurs membres aval, et ainsi de suite
    F->>D: Recrée le dépôt d'une nouvelle communauté (scénario 01a)
    F->>A: Courriel avec le lien du nouveau dépôt, son pseudonyme et sa clef publique
    A->>A: Vérifient la combinaison contre leurs cinq combinaisons amont
    alt Combinaison trouvée parmi leurs membres amont
        A->>B: Rediffusent le lien, avec leurs pseudonymes et clefs publiques
        A->>D: S'inscrivent sur le nouveau dépôt
        A->>D: Après validation, ajout certifié de leur copie unique
        B->>D: Vérifient, rediffusent et s'inscrivent à leur tour
    else Combinaison absente de leurs membres amont
        A->>A: Ne relaient pas le message
    end
```

Ce scénario est propre à reteKuneAgi : il n'a pas d'équivalent dans KuneReti. Il répond au point ouvert « Se retrouver sans les forges » : l'analyse dit qu'aucune forge n'est indispensable, sans dire comment des membres qui ne se connaissent que par pseudonyme se retrouvent si toutes disparaissent ; la réponse de Sergio tient en une phrase : c'est précisément l'objet de l'Annuaire Distribué, dont les spécifications de 2011 portaient déjà l'ancêtre : chaque membre gardait l'adresse de cinq autres, pour que le collectif survive à son infrastructure. La propagation est celle des scénarios 3c et 38b : un membre n'écrit qu'à ses membres « aval », et ne relaie qu'un courriel dont le pseudonyme et la clef publique figurent parmi ses membres « amont », la vérification dans sa part étant le filtre qui protège la cascade des messages d'inconnus ; la santé des chaînes amont et aval, entretenue par les relances et les remplacements de ces deux scénarios, est donc la condition de la reconstitution, et l'initiative peut être prise par n'importe quel membre, pas seulement par Fatou. Trois points que l'analyse ne précise pas sont à trancher : les modalités de l'inscription sur le nouveau dépôt (les admissions des scénarios 2 puis 3a ou 3b s'appliquent-elles, avec leur vérification d'humanité et leurs vérificateurs, ou un enregistrement allégé suffit-il, chaque inscrit étant déjà attesté par ses membres « amont » ?) ; ce que recueille le nouveau dépôt de la communauté disparue (l'analyse ne dit pas si la charte et l'historique y sont recopiés, ni ce que deviennent les contenus et les groupes perdus avec les forges) ; et, si plusieurs membres prennent l'initiative en parallèle, la façon dont les dépôts candidats se départagent.

Cas d'utilisation : « Garantir la confiance sans serveur ». Retour à l'analyse : [[rKA Analyse]].