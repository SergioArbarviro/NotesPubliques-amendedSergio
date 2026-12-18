# Audit de l’amendement de Kunereti · reteKuneAgi

**Audit réalisé le 17 décembre 2026** · [Kunereti au 27 novembre, 4ffad57](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/tree/4ffad5763c8ba39ad75cf7db0e4e0ea05abf739d/kunereti) → [branche reteKuneAgi au 16 décembre, 083c670](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/tree/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi)

> **Suivi du 18 décembre 2026.** La [révision 3ec388f](https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/commit/3ec388f69376a20abf3a65f9e199d71c33f08f17) distingue désormais les spécifications consolidées des documents de travail. Elle précise notamment le quorum et la mention minimale du scénario 31. Le [point de suivi](07-sources-et-controles.md#suivi) indique ce qui a changé et les trois décisions encore à prendre. Les constats ci-dessous et les essais proposés décrivent la version du **16 décembre**.

## Avis sur la version du 16 décembre

**Conserver reteKuneAgi comme variante métier de Kunereti. Reporter la fusion globale des spécifications et tout vote engageant des ressources réelles.** Un essai avec des données fictives peut commencer dès que ses règles de décision sont écrites. Dans l’état étudié, deux équipes qui suivent fidèlement des fiches différentes peuvent désigner des gagnants différents.

L’apport central est de séparer **l’importance du problème** de **la qualité de chaque solution**. Dans l’exemple des Tilleuls, un membre peut juger le stationnement des vélos prioritaire et trouver médiocre la location du garage municipal. Cette distinction permet de comparer plusieurs solutions à un même problème sans disperser les jetons de priorité entre elles. Elle modifie aussi la gouvernance, puisque la sélection selon la charte remplace l’avis final du comité.

Je recommande de reprendre dans Kunereti la rédaction initiale guidée en option, la recherche locale par étiquettes, la relecture multilingue et les paramètres de reprise après refus de publication. Je conserverais dans la variante les deux catégories de documents obligatoires, les jetons exclusivement positifs et la sélection permanente. Les deux projets ont intérêt à partager les contrôles de signature, de droits, de dépouillement, de recours et de synchronisation.

## Trois cas prioritaires relevés le 16 décembre

| Situation | Constat vérifié | Correction prioritaire |
| --- | --- | --- |
| 100 membres, 21 jetons sur un problème, 21 jugements sur l’action seule en tête, médiane « Bien » | [La fiche courte][src-M31-51] sélectionne l’action. [La fiche longue][src-L31-53-56] exige mieux que « Bien ». À 20 jugements, le glossaire et les deux fiches divergent aussi. | [V1](04-votes-et-selection.md#v1) · Une seule règle versionnée, avec frontières numériques et classement explicites. |
| Bob a perdu son appareil et sa phrase de secours | [04b][src-R04b-60-63] demande des échanges privés avant la création des nouvelles clés. [27b][src-L27b-36-52] exige déjà les clés pour les réaliser. | [I4](02-identites-et-annuaire.md#i4) · Créer des clés de dossier sans droit de membre, puis activer les nouvelles clés après contrôle. |
| Un membre quitte un annuaire à cinq personnes, avec deux contacts par personne | Le raccordement par numéro donne deux fois le même voisin à un membre. Le calcul est reproductible. | [I6](02-identites-et-annuaire.md#i6) · Vérifier les contacts distincts et la circulation des avis après chaque mouvement. |

## Quelle est la couverture réelle ?

| Contrôle | Résultat |
| --- | --- |
| Comparaison Git | 79 fichiers concernés dans deux dossiers. Le second dossier, `reteKuneAgi/`, est absent de la révision de référence `4ffad57` sur `master`. |
| Kunereti | 51 scénarios de référence. 35 numéros repris et 16 absents du catalogue rKA, examinés un par un. |
| reteKuneAgi | **45 scénarios examinés**. 32 avec plusieurs fiches, 10 renvois explicites à KR, 3 résumés à développer, les numéros 07, 41 et 52. |
| Qualité documentaire | 72 fichiers pour les 32 scénarios détaillés. Sur les 77 ajouts, 11 en-têtes YAML illisibles et 3 ouvertures non reconnues selon le contrôle explicité. |
| Vérifications | Inventaire Git, contrôles de structure et calculs de seuils, de départage et de graphe exécutés. **55 tests fonctionnels proposés**, dont 10 transversaux. |

Il s’agit d’un audit de conception. [L’analyse amendée][src-RA-34-39] indique que le logiciel décrit reste à réaliser. Les calculs mettent à l’épreuve les règles écrites. Ils ne constituent pas une validation d’un logiciel, de sa sécurité ou de sa conformité juridique.

Le dossier porte la date de la version auditée, le 16 décembre 2026. Il conserve les constats et les pistes de correction sans modifier les spécifications. Les règles proposées restent à arbitrer par le collectif.

## Ordre de travail recommandé

**P0** indique une ambiguïté qui peut changer une décision, un droit ou une divulgation. La résoudre avant usage réel de la fonction concernée. **P1** indique un risque de parcours bloqué, d’incohérence ou de maintenance à traiter avant généralisation. Les identifiants I, G, V, A et D renvoient respectivement aux identités, groupes, votes, choix techniques et documents.

| Ordre | Décision attendue | Preuve de sortie |
| --- | --- | --- |
| 1 · Référentiel | Séparer la documentation KR du profil rKA. Choisir une fiche active par scénario, une charte de référence et une règle de priorité des textes. | Index navigable, aucun paramètre contradictoire présenté comme applicable, exemples YAML relus. [D1 et D2](07-sources-et-controles.md#d1) |
| 2 · Décision collective | Fixer médiane, quorum, égalités, population de calcul, visibilité, concurrence, rattachements et restitution. Rétablir les recours de 34 et les mandats de 06. | Deux dépouillements indépendants concluent de même, y compris à la frontière des seuils. [V1 à V5](04-votes-et-selection.md) |
| 3 · Accès et identité | Distinguer dossier de candidature, compte et clés. Isoler les données civiles et l’export public. Préciser reprise, départ et annuaire. | Une perte de clés n’ajoute aucune voix. Un tiers vérifie la décision sans recevoir de dossier d’identité. [I1 à I7](02-identites-et-annuaire.md) |
| 4 · Publication et convergence | Séparer recrutement et publication collective. Définir les effets de la panne d’une forge ou de l’horloge, l’ordre des actes concurrents et les reçus. | Un même acte rejoué ne crée ni place, ni jeton, ni engagement supplémentaire. [G1](03-groupes-et-publication.md#g1) et [A1 à A4](05-architecture-et-confiance.md) |
| 5 · Essai aux Tilleuls | Réunir six personnes pour un groupe de trois et trois contrôleurs indépendants. Présenter deux solutions, en refuser une première version puis simuler une coupure réseau. | Les participants peuvent expliquer le résultat, le contester et le recalculer. À cinq, limiter l’exercice au vote interne ou adopter une charte de test adaptée. [Recette](06-recette.md) |

## Dossier de lecture

1. [Comparaison et table exhaustive des scénarios](01-comparaison-et-couverture.md) · Ce qui change, ce qui subsiste et ce qu’il faut réintroduire.
2. [Identités, messagerie et annuaire](02-identites-et-annuaire.md) · Entrée, réinscription, suspension, départ et proposition de scénario 52.
3. [Groupes et publication](03-groupes-et-publication.md) · États du texte, capacité, modération, fusion, réputation et traduction.
4. [Votes et sélection](04-votes-et-selection.md) · Contre-exemples chiffrés et rédaction proposée pour le scénario 31.
5. [Architecture et confiance](05-architecture-et-confiance.md) · Synchronisation, temps, pouvoirs, données accessibles et agents.
6. [Recette et calculs reproductibles](06-recette.md) · Une situation par scénario et dix parcours transversaux.
7. [Sources, inventaire et contrôles](07-sources-et-controles.md) · Révisions, liens vers les 72 variantes, résultats de lecture Markdown et procédure de reproduction.

[src-M31-51]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rka-sc%C3%A9nario-31-s%C3%A9lectionner-une-proposition-d-action_MistralVibe.md?plain=1#L51
[src-L31-53-56]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2031%20S%C3%A9lectionner%20Proposition%20d%27Action.md?plain=1#L53-L56
[src-R04b-60-63]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rka-sc%C3%A9nario-04b-retrouver-sa-qualit%C3%A9-de-membre-apr%C3%A8s-la-perte-de-ses-cl%C3%A9s-lorsque-l-admission-est-en-mode-robuste.md?plain=1#L60-L63
[src-L27b-36-52]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/kunereti/Analyse/rKA%20Sc%C3%A9nario%2027b%20Message%20priv%C3%A9%20Candidat%20-%20V%C3%A9rificateurs.md?plain=1#L36-L52
[src-RA-34-39]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L34-L39
