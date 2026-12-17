---
statut: brouillon
para: projet
domaines:
  - recherche
confidentialite: publique
publication:
  - notes-publiques
rag: true
titre: 'rKA Scénario 28 — Signaler un contenu et le faire juger'
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - cryptographie
  - reteKuneAgi
resume: 'Un membre signale un message qu’il estime contraire aux règles de la communauté. Un jury tiré au sort examine le signalement et décide de maintenir ou de masquer le message. Le nombre de signalements qu’un membre peut effectuer est plafonné sur une fenêtre glissante de sept jours afin d’éviter la saturation des jurys.'
schema_version: 1
langue: fr
metadata_verifiees: false
---

# Signaler un contenu et le faire juger

## Résumé

Chloé lit dans un fil de discussion un message qu’elle estime insultant et contraire aux règles de la communauté. Elle souhaite le signaler afin qu’il soit examiné par un jury.

Il n’existe pas de modérateur attitré : un jury est tiré au sort de manière vérifiable parmi les membres de la communauté. Il examine le message, son contexte, le motif du signalement et les dispositions pertinentes de la Charte. Chaque juré dépose un avis signé indiquant s’il estime que le message doit être maintenu ou masqué.

Le jury décide à la majorité des avis exprimés. Si aucun juré ne se prononce dans le délai prévu, le message est maintenu.

Masquer un message ne signifie pas l’effacer : le message cesse d’être affiché, mais il reste dans l’historique du dépôt.

Afin d’éviter la saturation des jurys, la Charte fixe un nombre maximal de signalements qu’un membre peut effectuer au cours d’une fenêtre glissante de sept jours.

## Acteurs en jeu

- **Chloé :** membre qui signale un message.
- **Agent veilleur :** agent qui peut également produire des signalements, mais ne peut jamais décider de masquer un message.
- **Jury :** membres tirés au sort pour examiner le signalement et décider du maintien ou du masquage du message.
- **Application reteKuneAgi :** permet de signaler le message, organise le tirage au sort, suit les avis et applique la décision du jury.
- **Dépôt de communauté :** conserve le message, le signalement et les avis signés des jurés.

## Prérequis

- Chloé est membre de la communauté et dispose d’un accès au fil de discussion contenant le message.
- La Charte définit :
  - les motifs de signalement recevables ;
  - le nombre maximal de signalements qu’un membre peut effectuer au cours d’une fenêtre glissante de sept jours ;
  - le nombre de membres composant le jury ;
  - la durée dont dispose le jury pour examiner le signalement ;
  - la durée de validité d’une décision, pendant laquelle un nouveau signalement du même contenu n’est pas recevable.
- Une valeur publique imprévisible est disponible pour permettre le tirage au sort vérifiable des jurés.
- Le message visé n’a pas déjà fait l’objet d’une décision dont la durée de validité interdit un nouveau signalement.

## Étapes du scénario

1. **Signalement du message**

   Chloé sélectionne la fonction « Signaler » associée au message et indique le motif de son signalement, parmi ceux définis par la Charte.

   Avant d'accepter le signalement, l’application vérifie que le nombre de signalements effectués par Chloé au cours des sept derniers jours est inférieur au nombre maximal autorisé par la Charte.

   Si ce plafond est atteint, le signalement est refusé et la fonction correspondante est désactivée jusqu’à ce qu’un des signalements précédents sorte de la fenêtre glissante de sept jours.

2. **Enregistrement du signalement**

   L’application crée un message de signalement signé, qui désigne précisément le message visé et indique le motif invoqué.

   Le signalement est enregistré dans le dépôt de la communauté. Le message visé passe à l’état `reported` : il reste affiché, mais porte une indication signalant qu’il fait l’objet d’un examen.

   L’agent veilleur peut également produire un signalement dans les limites de la mission qui lui a été attribuée. Il ne peut toutefois ni participer à la décision du jury ni masquer lui-même le message.

3. **Désignation du jury**

   L’application tire au sort les membres du jury parmi les membres de la communauté, selon une procédure vérifiable à partir de la valeur publique disponible.

   L’auteur du message signalé et le membre qui a effectué le signalement ne peuvent pas faire partie du jury.

   Le tirage au sort et sa composition peuvent être vérifiés par les membres de la communauté.

4. **Examen du signalement**

   Les jurés sont informés du signalement lors de la synchronisation de leurs applications respectives.

   Chaque juré examine :
   - le message signalé ;
   - le contexte du fil de discussion ;
   - le motif du signalement ;
   - les dispositions pertinentes de la Charte.

   Chaque juré dépose dans le dépôt un avis signé indiquant sa décision : maintenir le message ou le masquer.

5. **Décision du jury**

   À l’échéance du délai fixé par la Charte, l’application prend en compte les avis déposés.

   Le message est masqué si la majorité des avis exprimés demande son masquage. Dans les autres cas, il est maintenu, notamment si aucun juré ne s’est prononcé.

   Une décision de masquage doit citer le passage du message qui pose problème et la disposition de la Charte qui n’est pas respectée.

6. **Application et notification de la décision**

   Si le jury décide de maintenir le message, celui-ci reste affiché. Il ne peut pas faire l’objet d’un nouveau signalement pendant la durée de validité de la décision, sauf si son contenu a été modifié.

   Si le jury décide de masquer le message, les applications cessent d’en afficher le texte. Elles affichent à sa place une indication telle que « Message masqué par décision d’un jury », accompagnée d’un lien vers la décision.

   Le message original n’est pas effacé du dépôt et demeure consultable dans l’historique.

   L’auteur du message, Chloé et les jurés sont informés du résultat lors de leurs prochaines synchronisations.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Ch as Chloé
    participant A as Application rKA
    participant D as Dépôt de communauté
    participant J as Jury tiré au sort

    Ch->>A: Signale le message et indique le motif
    A->>A: Vérifie le quota de signalements sur 7 jours
    alt Quota atteint
        A-->>Ch: Refuse le signalement
    else Quota disponible
        A->>D: Dépose le signalement signé
        A->>D: Place le message à l'état reported
        A->>A: Tire au sort le jury de manière vérifiable
        A-->>J: Notification du signalement à la synchronisation
        J->>D: Consulte le message, son contexte et la Charte
        J->>D: Dépose ses avis signés

        A->>A: Attend l'échéance et examine les avis
        alt Majorité des avis exprimés pour masquer
            A->>D: Enregistre la décision signée de masquage
            A->>D: Conserve le message dans l'historique
            A-->>Ch: Notifie la décision de masquage
        else Maintien du message
            A->>D: Enregistre la décision de maintien
            A-->>Ch: Notifie la décision de maintien
        end
    end
```

## Conclusion

Le signalement permet à un membre de demander l'examen d'un contenu sans qu'un modérateur attitré ait à intervenir. La décision appartient à un jury tiré au sort de manière vérifiable.

Le plafond de signalements par membre sur une fenêtre glissante de sept jours, fixé par la Charte, vise à éviter une saturation des jurys. La durée de validité d'une décision empêche également qu'un même contenu fasse l'objet de signalements répétés sans changement de son contenu.

Le jury décide à la majorité des avis exprimés. En l'absence d'avis, le contenu est maintenu. Lorsqu'un message est masqué, il reste dans l'historique du dépôt : seule son affichage dans les applications est modifié.

## Points restant à préciser

- **Paramètres du jury :** nombre de jurés et durée de l'examen à fixer dans la Charte.
- **Plafond de signalements :** valeur maximale à fixer dans la Charte pour une fenêtre glissante de sept jours.
- **Durée de validité d'une décision :** durée à fixer dans la Charte avant qu'un nouveau signalement du même contenu puisse être déposé.
- **Clôture sans horloge centrale :** déterminer comment établir de manière univoque la fin du délai d'examen du jury lorsque la communauté ne dispose pas d'une horloge centrale.
- **Égalité des avis :** préciser le traitement d'une égalité entre les avis demandant le maintien et ceux demandant le masquage.
- **Signalements de l'agent veilleur :** préciser comment les signalements produits par cet agent sont pris en compte dans le plafond individuel applicable aux membres, le cas échéant.

## Références

- Présentation générale de reteKuneAgi, notamment §8.6 « Discuter sans messagerie » et §8.7 « Les agents d'IA et leurs limites ».
- Analyse succincte de reteKuneAgi, scénario 28 « Signaler un contenu et le faire juger ».
- Glossaire métier de reteKuneAgi : Jury, Signalement, Masquer, Agent, Avis, Tirage au sort vérifiable, Durée de validité d'une décision.
- KuneReti, scénario 28 — Signaler un contenu et le faire juger.