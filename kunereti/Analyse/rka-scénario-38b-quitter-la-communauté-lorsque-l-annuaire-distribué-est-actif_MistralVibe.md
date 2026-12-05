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
titre: rKA Scénario 38a : Quitter la communauté
type: document
themes:
  - genie-logiciel
  - scenarios
  - democratie
  - gouvernance
  - reteKuneAgi
resume: Bob démissionne de la Coopérative des Tilleuls. Après une période de réflexion et confirmation, sa clé est révoquée, il quitte ses groupes de travail et ses Jetons de Priorité sont retirés. Ses contributions passées restent attribuées à son pseudonyme. En mode d’admission robuste, une quarantaine empêche sa réinscription immédiate sous une nouvelle identité.
schema_version: 1
langue: fr
metadata_verifiees: false
---

# rKA Scénario 38a : Quitter la communauté

## Résumé

Bob décide de quitter la Coopérative des Tilleuls. Il dépose une demande de démission signée, puis la confirme après un délai de réflexion [au terme de la durée fixée par la Charte / lors de son deuxième passage dans l’interface de démission].

Une fois sa démission enregistrée, sa clé publique est révoquée dans le dépôt de la communauté. Bob est retiré de ses groupes de travail et les Jetons de Priorité qu’il avait affectés à des Problèmes sont retirés.

Ses contributions passées restent présentes dans les dépôts et continuent d’être attribuées à son pseudonyme : les fichiers signés et leurs copies ne peuvent pas être effacés par sa démission.

Si la communauté utilise le mode d’admission robuste, le hashcode de son triplet identifiant et la date de son départ sont conservés dans sa fiche de membre. La quarantaine définie par la Charte empêche alors Bob de se réinscrire immédiatement sous un nouveau pseudonyme.

Lorsque l’Annuaire Distribué est actif, les opérations complémentaires de mise à jour des relations entre membres sont décrites dans le scénario 38b.

## Acteurs en jeu

- **Bob** : membre qui souhaite quitter la communauté.
- **Application de Bob** : permet de demander et de confirmer la démission.
- **Dépôt de la communauté** : enregistre la demande, puis la démission et ses conséquences.
- **Autorité de la communauté** : fusionne la demande de démission confirmée.
- **Groupes de travail auxquels Bob participe** : prennent acte de son départ et, le cas échéant, remplacent Bob par une personne inscrite sur leur liste d’attente.

## Prérequis

- Bob est membre de la Coopérative des Tilleuls.
- La Charte définit le délai de réflexion avant confirmation d’une démission et, en mode d’admission robuste, la durée de quarantaine après un départ.
- Bob a été informé, lors de son admission, que ses contributions enregistrées dans les dépôts ne pourraient pas être effacées par son départ.
- Le présent scénario décrit le départ indépendamment de la mise à jour de l’Annuaire Distribué. Si celui-ci est actif, le scénario 38b s’applique également.

## Étapes du scénario

1. **Demande de démission.** Bob choisit dans son application la fonction « Quitter la communauté ». L’application lui présente les conséquences de cette décision, notamment la révocation de sa clé, son retrait des groupes de travail, le retrait de ses Jetons de Priorité et l’impossibilité d’effacer ses contributions passées.

2. **Dépôt de la demande.** Si Bob maintient sa décision, son application crée une demande de démission signée avec sa clé privée et la propose à l’intégration dans le dépôt de la communauté.

3. **Période de réflexion.** La demande de démission ne prend pas immédiatement effet. Bob dispose du délai de réflexion défini par la Charte pour changer d’avis. Si la démission n’est pas confirmée dans les conditions prévues, la demande est annulée et Bob reste membre.
   
   La modalité exacte de confirmation reste à préciser : confirmation explicite à l’issue d’un délai fixé par la Charte, ou confirmation lors d’un second passage de Bob dans l’interface de démission.

4. **Confirmation et enregistrement du départ.** Bob confirme sa démission. L’autorité de la communauté intègre alors la demande confirmée dans le dépôt. La fiche de membre de Bob est mise à jour pour indiquer son départ (`resigned`). Sa clé publique est révoquée et la date de son départ est enregistrée.

5. **Retrait des groupes de travail.** Bob est retiré de chacun des groupes de travail auxquels il participe. Pour chaque groupe, les conséquences de son départ suivent le scénario 15 : appréciation du comportement coopératif entre Bob et les autres participants, puis, le cas échéant, proposition d'admission de la première personne inscrite sur la liste d'attente, selon les règles de contrôle de la composition choisies par le groupe. Les modalités d'appréciation sont décrites dans le scénario 45.

6. **Retrait des Jetons de Priorité.** Les Jetons de Priorité que Bob avait affectés à des Problèmes sont retirés de ces Problèmes. Les contributions de Bob à la priorisation ne sont donc plus comptabilisées comme des affectations de Jetons de Priorité d'un membre de la communauté.

7. **Conservation des contributions et de l’historique.** Les Problèmes, Propositions d’Action, amendements, messages et autres contributions de Bob déjà enregistrés restent présents dans les dépôts. Ils demeurent attribués à son pseudonyme, désormais signalé comme celui d’un ancien membre. La démission ne supprime ni les fichiers signés ni leurs copies détenues par les autres membres.

8. **Quarantaine en mode d’admission robuste.** Si la communauté utilise le mode d’admission robuste, la fiche de Bob conserve le hashcode de son triplet identifiant ainsi que la date de son départ. Pendant la durée de quarantaine définie par la Charte, une nouvelle candidature présentant ce même triplet identifiant ne peut pas être admise comme celle d’un nouveau membre, même si Bob choisit un autre pseudonyme. Le contrôle est effectué selon la procédure du scénario 03b.

   En mode d’admission léger, le logiciel ne dispose pas de ce moyen de reconnaître une personne qui se présenterait à nouveau sous un autre pseudonyme. Aucune garantie équivalente de quarantaine ne peut donc être assurée.

9. **Fin de la procédure.** L’application de Bob lui indique que sa démission est enregistrée. Il ne peut plus utiliser ses anciennes clés pour intervenir comme membre de la communauté. La gestion ou la suppression des éventuelles copies locales de ses clés privées n'est pas détaillée dans le présent scénario.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    actor B as Bob
    participant A as Application de Bob
    participant D as Dépôt de la communauté
    participant U as Autorité
    participant G as Groupes de travail

    B->>A: Demande à quitter la communauté
    A->>B: Présente les conséquences de la démission
    B->>A: Confirme le dépôt de la demande
    A->>D: Dépose la demande de démission signée

    Note over B,D: Période de réflexion prévue par la Charte

    alt Bob confirme sa démission
        B->>A: Confirme sa démission
        A->>U: Transmet la confirmation
        U->>D: Intègre la démission
        D->>D: Fiche à resigned, révocation de la clé et date de départ
        D->>D: Retrait des Jetons de Priorité de Bob
        D->>G: Informe les groupes de travail concernés
        G->>G: Retrait de Bob et traitement selon les scénarios 15 et 45
        opt Admission robuste
            D->>D: Conservation du hashcode et de la date de départ
            Note over D: Quarantaine selon la Charte
        end
        D-->>A: Démission enregistrée
        A-->>B: Confirme son départ
    else Bob ne confirme pas
        D->>D: Annulation de la demande
        D-->>A: Demande annulée
        A-->>B: Bob reste membre
    end
```

## Conclusion

La démission met fin à la qualité de membre de Bob et révoque sa clé publique. Elle entraîne son retrait des groupes de travail et le retrait de ses Jetons de Priorité. Elle n’efface pas ses contributions passées, qui restent attribuées à son pseudonyme.

La quarantaine après départ n’est vérifiable que dans le mode d’admission robuste, grâce à la conservation du hashcode du triplet identifiant et de la date de départ. Le scénario 38b complète cette procédure lorsque l’Annuaire Distribué est actif.

## Références

- Présentation générale de reteKuneAgi.
- rKA Analyse, scénarios 38a et 38b.
- rKA Glossaire métier.
- KR Scénario 38 : Quitter la communauté.
- rKA Scénario 03b : Admettre un candidat en mode robuste.
- rKA Scénario 15 : Rejoindre ou quitter un groupe de travail.
- rKA Scénario 38b : Quitter la communauté lorsque l’Annuaire Distribué est actif.
- rKA Scénario 45 : Apprécier ses pairs à la sortie d'un groupe.
```

J’ai volontairement distingué la quarantaine robuste de la démission en mode léger : dans ce dernier cas, le logiciel ne dispose pas d’un identifiant permettant de reconnaître avec certitude une personne qui reviendrait sous un autre pseudonyme. Le point à examiner ensuite serait la gestion des clés privées conservées sur l’appareil de Bob après son départ.
