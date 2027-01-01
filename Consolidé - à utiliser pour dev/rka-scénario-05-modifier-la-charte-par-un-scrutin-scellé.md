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
titre: 'rKA Scénario 05 : Modifier la charte par un scrutin scellé'
type: document
themes:
- genie-logiciel
- scenarios
- gouvernance
- democratie
- kuneagi
resume: 'Scénario de modification de la charte par un scrutin scellé, avec règles définies et figées à l''ouverture, corps électoral figé, quorum démocratique par défaut inclusif 3/5 calculé sur les engagements valides et résultat déterminé par une majorité par défaut inclusive 2/3 des bulletins valides, les bulletins nuls étant exclus ; toutes les modifications suivent les mêmes règles, y compris celles qui modifient ces seuils, qui ne s''appliquent qu''aux scrutins suivants ; la seule modification de fond interdite est le passage du mode d''inscription léger au robuste, le passage inverse étant autorisé ; un membre ne dépose qu''une proposition par période glissante de 90 jours par défaut ; les modifications certifiées sont enregistrées dans l''ordre chronologique des clôtures, avec identifiant de clôture comme départage à horodatage égal et attente des clôtures antérieures indécises ; la modification affectant une ressource unique, son application exige un certificat de coordination selon le quorum technique strict 3X > 2C, sans cosignature du dépouillement et, après un résultat démocratique favorable, avec nouvelle tentative à époque supérieure si le certificat manque ; les paramètres de sécurité de la charte sont distingués des invariants techniques du protocole selon le Glossaire métier ; en cas de réduction du nombre de jetons, les allocations existantes sont maintenues jusqu''à leur retrait délibéré ou leur restitution et seules les nouvelles allocations sont plafonnées au nouveau nombre ; les engagements et révélations acceptés ont des reçus signés et un journal scellé, avec recours et correction des omissions prouvées sans changement des règles figées.'
schema_version: 1
uid: 01MAZHHG001EYQAHFE07T5CVDE
date_creation: 2026-12-29
langue: fr
date_modification: 2027-01-01
metadata_verifiees: false
---

# **Modifier la charte par un scrutin scellé**

## Résumé

Alice propose de porter de sept à neuf le nombre de jetons par membre. La charte se modifie par un scrutin de la communauté. Pour que les premiers résultats n'influencent pas les derniers votants, les bulletins sont scellés pendant le vote, puis révélés après la clôture.

L'ouverture fige par empreinte la version de la charte, la modification candidate, le corps électoral et toutes les règles du scrutin : dates limites d'engagement et de révélation, définitions d'un engagement valide, d'une révélation valide et d'un bulletin nul, formules entières du quorum et de la majorité, traitement des modifications concurrentes, date d'effet et ordre d'enregistrement. Ces règles sont définies au démarrage et ne changent pas pendant le scrutin. Le dossier de calcul permet de rejouer séparément le quorum et la majorité.

Toutes les modifications de la charte utilisent les mêmes règles de quorum et de majorité. Par défaut, le quorum est la fraction inclusive `3/5` du corps électoral figé, calculée sur les **engagements valides** : `5 × X_engagements >= 3 × M`. Le résultat est déterminé à partir des **bulletins valides**, à l'exclusion des bulletins nuls : avec `V` bulletins valides et `F` bulletins favorables, la majorité par défaut est la fraction inclusive `2/3`, soit `3 × F >= 2 × V`. Si `V = 0`, la modification est rejetée. Dans l'exemple de 20 engagements valides et 19 révélations valides, le quorum compte 20 et la majorité porte sur 19, le bulletin nul étant exclu du résultat sans retirer son engagement valide du quorum.

Une modification qui change ces seuils ou ces règles est elle-même soumise aux règles figées au démarrage de son propre scrutin ; les nouvelles valeurs ne s'appliquent qu'aux scrutins ouverts après son entrée en effet. La seule modification de fond non autorisée est le passage du mode d'inscription **léger au robuste**, qui exige la recréation d'une communauté selon les scénarios 01b et 03b. Le passage **robuste vers léger** est autorisé et suit la même procédure que toute autre modification. Un membre ne peut déposer qu'une proposition de modification par période glissante de **90 jours par défaut** dans la communauté ; tout dépôt antérieur dans cette période compte et le Vérificateur refuse le dépôt supplémentaire.

Les modifications certifiées sont enregistrées dans l'**ordre chronologique des clôtures** des scrutins correspondants, et non dans l'ordre des certificats ou des synchronisations. Une modification certifiée plus récente attend la résolution de tout scrutin de clôture antérieure encore indécis avant son enregistrement. À horodatage identique, l'identifiant stable de clôture sert de départage lexicographique. Une modification dont l'empreinte de charte source ne correspond plus à la version courante n'est ni réécrite ni fusionnée automatiquement : son application est refusée et une nouvelle proposition doit être soumise sur la version courante, sans modifier l'historique des clôtures.

Les paramètres de sécurité modifiables par la charte sont précisés dans [[rKA Glossaire métier]] : mode d'admission dans le sens robuste vers léger, Annuaire Distribué et sa profondeur, délais de réinscription et de quarantaine, vérificateurs d'identité, ainsi que les dispositifs de modération, de contrôle et de signalement. Les invariants techniques du protocole, notamment les signatures, la non-équivocation, l'unicité des copies, `3X > 2C`, `3B < C` et l'unicité des comptes actifs par hashcode, sont hors charte et ne sont pas modifiés par ce scrutin.

La modification de `_Community.md` affecte une ressource unique : même lorsque le quorum démocratique et la majorité sont atteints, le résultat demeure **provisoire** jusqu'à l'obtention d'un certificat de coordination selon [[rKA Coordination des vues et certificats de quorum]]. Ce quorum technique porte sur des attestations de copies et ne se confond ni avec le quorum sur les engagements ni avec la majorité. La validation repose sur le rejeu indépendant, la vérification formelle et ce certificat, sans cosignature du dépouillement par des membres.

Lorsque la modification réduit le nombre de jetons, par exemple de sept à cinq, les allocations existantes restent valides et conservent leur poids selon la population figée du calcul jusqu'à leur retrait délibéré par leur titulaire (scénario 30a) ou leur restitution lors de la sélection d'une Proposition d'Action (scénario 31a). Aucun retrait automatique n'est effectué. Seules les nouvelles allocations sont plafonnées au nouveau nombre : une allocation est refusée si le total résultant des allocations courantes effectives dépasse ce plafond. Les anciens dépouillements restent rejouables avec l'empreinte de l'ancienne charte et l'ancienne liste de membres.

Règles communes de listes, d'empreintes et de seuils entiers : [[rKA Dossiers de calcul et seuils entiers]].

Chaque engagement et chaque révélation acceptés sont inscrits dans le journal scellé puis donnent lieu à un reçu signé `rKA-recu-acte-v1`, selon le §9 de [[rKA Dossiers de calcul et seuils entiers]]. Pendant la collecte des engagements, seuls les engagements et leurs empreintes sont visibles ; après la clôture des engagements, les révélations suivent les règles de visibilité figées et leurs reçus ont la même visibilité. Le Vérificateur rapproche reçus, journal et liste de clôture sans changer le corps électoral, les formules ou les délais figés. Une omission prouvée donne lieu à un nouvel enregistrement qui supplée l'ancien ; une allégation sans preuve ou un acte réellement tardif ne modifie pas automatiquement le résultat.

## Acteurs en jeu

- **Alice** : la membre qui propose la modification.
- **Les membres** : les personnes appartenant au corps électoral figé à l'ouverture.
- **Autorité** : ouvre et clôt le scrutin avec les règles figées, construit la vue candidate lorsque les seuils démocratiques sont atteints, puis enregistre seulement les résultats certifiés dans l'ordre chronologique des clôtures, sans provoquer de retrait automatique des allocations maintenues après une réduction du nombre de jetons.
- **Vérificateur** : contrôle la période glissante de dépôt, refuse le passage léger vers robuste, rejoue le quorum sur les engagements valides et la majorité sur les bulletins valides, exclut les bulletins nuls du résultat, contrôle la charte source et refuse toute application non justifiée ou hors ordre de clôture, sans cosigner le résultat.
- **Copies éligibles** : examinent et attestent la même vue de coordination selon le registre des copies ; leurs attestations techniques ne sont ni des votes ni des cosignatures du dépouillement par des membres.
- **Dépôt de communauté** : porte les versions courante et antérieures de la charte, l'historique des propositions et des dépôts par membre, le scrutin et ses règles figées, les engagements, les révélations, les bulletins nuls, le dossier de calcul, les horodatages et identifiants de clôture, les vues de coordination, les attestations et les certificats référencés.

## Prérequis

- Alice appartient au corps électoral défini par la charte en vigueur et n'a déposé aucune autre proposition de modification dans les 90 jours glissants précédant ce dépôt, valeur par défaut modifiable selon les mêmes règles.
- La charte prévoit sa procédure de modification : durées d'engagement et de révélation, quorum inclusif `3/5` des engagements valides et majorité inclusive `2/3` des bulletins valides par défaut, avec mode « scellé puis révélé ». Ces règles sont communes à toutes les modifications.
- La seule modification de fond interdite est le passage du mode d'inscription léger au robuste ; le passage robuste vers léger est autorisé. Une modification des seuils ou des règles ne s'applique qu'aux scrutins ouverts après son entrée en effet.
- Les règles et les listes utilisées sont figées à l'ouverture : corps électoral et son empreinte, chartes source et candidate, dates limites, définitions des actes valides et nuls, formules entières, traitement des modifications concurrentes, date d'effet et ordre d'enregistrement. Elles ne changent pas pendant le scrutin.
- L'historique des dépôts de propositions et des clôtures est disponible pour contrôler la période glissante et enregistrer les modifications dans l'ordre chronologique.
- La communauté possède un registre de copies dans son domaine de coordination et applique l'unicité forte définie dans [[rKA Coordination des vues et certificats de quorum]]. Le registre des copies éligibles est distinct du corps électoral démocratique.
- Aucune cosignature du dépouillement n'est requise : la clôture signée, le rejeu indépendant, la vérification formelle et le certificat de coordination assurent la validation sans rouvrir le vote en cas de tentative technique infructueuse.
- Les versions antérieures de la charte, les listes de membres et les vues certifiées sont conservées pour permettre le rejeu des anciens calculs.

## Étapes du scénario

1. Alice rédige la modification de la notice `_Community.md` dans sa copie personnelle et la soumet avec sa justification. Le Vérificateur contrôle qu'elle n'a déposé aucune autre proposition dans les 90 jours glissants précédant ce dépôt, valeur par défaut modifiable selon les mêmes règles, et conserve la date de dépôt pour les contrôles suivants. Il refuse la seule modification de fond interdite, le passage du mode d'inscription léger au robuste, qui exige la recréation d'une communauté selon les scénarios 01b et 03b. Le passage robuste vers léger et toutes les autres modifications sont examinés selon les mêmes règles.
2. Une autorité ouvre le scrutin. Sa définition fige la question, les dates limites d'engagement et de révélation, la version et l'empreinte de la charte source, l'empreinte de la modification candidate, l'empreinte du corps électoral, les définitions d'un engagement valide, d'une révélation valide et d'un bulletin nul, les formules entières du quorum et de la majorité, le traitement des modifications concurrentes, la date d'effet, l'ordre d'enregistrement et l'identifiant stable repris par la clôture. Par défaut, le quorum est `5 × X_engagements >= 3 × M` et la majorité `3 × F >= 2 × V`. Toutes les modifications, y compris celles qui changent ces valeurs, utilisent les règles figées à l'ouverture de leur propre scrutin ; les nouvelles valeurs ne s'appliquent qu'aux scrutins ouverts après l'entrée en effet de la modification.
3. Chaque membre choisit sa mention. Son application publie un engagement signé contenant l'empreinte du bulletin mêlée à un aléa, sans publier le bulletin. L'autorité ou la copie réceptrice inscrit son acceptation dans le journal scellé, puis délivre un reçu signé `rKA-recu-acte-v1` liant `scrutin_id`, `acte_id`, `revision_acte`, `empreinte_acte`, `evenement_id` et `empreinte_evenement_journal`. Ce reçu ne révèle ni le bulletin ni l'aléa.
4. À l'échéance, l'autorité signe la clôture et fige la vue des engagements. Cette signature authentifie la clôture et la liste figée, non le résultat du dépouillement, et ne constitue pas une cosignature. Sont valides les engagements bien formés, signés par un membre du corps électoral et reçus avant la clôture, avec au plus un engagement courant par membre selon les règles communes.
5. Le quorum démocratique utilise `M`, le nombre de membres du corps électoral figé, et `X_engagements`, le nombre d'engagements valides reçus avant la clôture. Par défaut, la fraction inclusive `3/5` impose `5 × X_engagements >= 3 × M`. Ce quorum est identique pour toutes les modifications, sauf valeur différente légalement adoptée pour les scrutins suivants. Le calcul entier et le dossier sont définis dans [[rKA Dossiers de calcul et seuils entiers]]. Ce `X_engagements` démocratique est propre à ce calcul et ne se confond pas avec le `X` technique qui compte les attestations dans [[rKA Coordination des vues et certificats de quorum]].
6. Chaque application révèle alors le bulletin et l'aléa selon les dates figées à l'ouverture. L'autorité ou la copie réceptrice journalise chaque révélation acceptée et délivre son reçu signé, avec la même visibilité que la révélation selon les dates figées. Sont des **bulletins valides** ceux qui sont bien formés, signés par un membre du corps électoral, révélés dans le délai et dont la révélation correspond à un engagement valide, avec un choix exploitable selon les règles figées. Un bulletin non révélé, tardif, mal formé, mal signé, sans choix exploitable ou dont la révélation ne correspond pas est **nul**. Les bulletins nuls sont exclus du résultat ; l'engagement valide correspondant demeure néanmoins compté dans `X_engagements` pour le quorum.
7. Le résultat est déterminé à partir des seuls bulletins valides. Avec `V` bulletins valides et `F` bulletins favorables selon le choix figé à l'ouverture, la majorité par défaut est la fraction inclusive `2/3` : `3 × F >= 2 × V`. Les bulletins nuls ne comptent ni dans `V` ni dans `F`. Si `V = 0`, la modification est rejetée. Cette majorité est distincte du quorum et possède sa propre assiette ; les mêmes règles s'appliquent à toutes les modifications.
8. Le dépouillement et les deux calculs sont rejoués et vérifiés selon [[rKA Scénario 20 : Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version]] et [[rKA Scénario 51 : Faire vérifier un scrutin par un tiers]]. Le Vérificateur rapproche aussi les reçus, le journal scellé et les listes figées des engagements et des révélations. Si un acte valide reçu dans les temps a été omis à tort, une réclamation `rKA-reclamation-omission-v1` et les preuves sont journalisées, puis un dossier `rKA-correction-scrutin-v1` recalcule le quorum et la majorité sans changer les règles figées. Ce nouveau dossier supplée l'ancien sans l'effacer et la vue candidate porte sur le résultat corrigé ; sans preuve, ou pour un acte réellement tardif, le résultat clos demeure inchangé automatiquement. Ce rejeu indépendant, la vérification formelle et le certificat de l'étape 9 remplacent toute cosignature du dépouillement. Si le quorum démocratique et la majorité sont atteints, l'autorité construit alors une vue de coordination candidate selon [[rKA Coordination des vues et certificats de quorum]] : domaine de la communauté, registre source et époque, empreintes de la charte source et de la modification candidate, corps électoral figé, engagements valides, bulletins valides et nuls, règles figées, identifiant et horodatage de clôture, position dans l'ordre chronologique et dossier de résultat. Le certificat ne modifie pas cet ordre. Tant que le certificat est absent, ce résultat est seulement provisoire.
9. Lorsque l'étape 8 a produit une vue candidate, les copies éligibles l'examinent et produisent des attestations selon [[rKA Coordination des vues et certificats de quorum]], indépendamment de leur appartenance au corps électoral. Le `X` technique du certificat compte les attestations valides de copies distinctes ; il ne se confond pas avec le `X` des engagements de l'étape 5, ces assiettes n'étant jamais interchangeables selon [[rKA Dossiers de calcul et seuils entiers]]. Si `3X > 2C`, le certificat technique est assemblé ; lorsque les seuils démocratiques sont aussi atteints, cette certification rend la transition démocratique éligible à enregistrement, sans changer l'ordre de clôture ; l'autorité ne peut publier la nouvelle charte qu'avec les références du dossier et du certificat et après contrôle de la charte source courante à l'étape 10. Si les seuils démocratiques ne sont pas atteints, la charte courante reste effective et le résultat défavorable est clos. S'ils sont atteints mais qu'un certificat valide manque, la charte courante reste effective et le dossier candidat est conservé comme provisoire. Dans ce dernier cas, une nouvelle tentative de certification du même dossier clos utilise une époque strictement supérieure, sans rouvrir le scrutin ni exiger de cosignature.
10. À leur prochaine synchronisation, les applications vérifient le certificat et enregistrent les modifications dans l'ordre chronologique des clôtures signées, avec l'identifiant stable de clôture comme départage lexicographique à horodatage égal. Ni la date du certificat ni celle de synchronisation ne change cet ordre. Une modification certifiée plus récente attend la résolution de tout scrutin de clôture antérieure encore indécis avant son enregistrement. Avant chaque application, le Vérificateur contrôle que l'empreinte de la charte source correspond à la version courante résultant des clôtures antérieures ; sinon, il refuse l'application sans réécrire ni fusionner automatiquement la modification, et une nouvelle proposition doit être soumise sur la version courante. Chaque modification certifiée applicable n'est appliquée qu'une fois ; sans certificat valide ayant précédence, la charte courante est conservée. Les nouvelles règles de quorum, de majorité ou de dépôt ne s'appliquent qu'aux scrutins ouverts après cette entrée en effet. Si la modification réduit le nombre de jetons, les allocations existantes restent valides et conservent leur poids selon la population figée du calcul jusqu'à leur retrait délibéré (scénario 30a) ou leur restitution lors d'une sélection (scénario 31a) ; aucun retrait automatique n'est effectué. Seule une nouvelle allocation est refusée si le total résultant des allocations courantes retenues dans la vue certifiée dépasse le nouveau plafond. Les anciens scrutins et dépouillements restent rejouables avec l'empreinte de l'ancienne charte et l'ancienne liste de membres. Les attestations tardives alimentent une nouvelle tentative à époque supérieure sans modifier le dossier clos ; le rejeu d'un certificat ne produit aucune double application. Un engagement, une révélation ou un autre acte électoral réellement tardif ne modifie pas le résultat clos et reste soumis aux règles de validité figées à l'ouverture. En revanche, une omission prouvée d'un acte valide reçu dans les temps est corrigée selon l'étape 8 ; après certification, la correction utilise une nouvelle vue, une époque supérieure et un nouveau certificat, tout en conservant l'identifiant et la position de la clôture d'origine dans l'ordre chronologique. L'application de la charte corrigée et ses effets sont idempotents ou compensés sans double application.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant Al as Alice
    participant U as Autorité
    participant C as Dépôt de communauté
    participant M as Membres
    participant V as Vérificateur
    participant E as Copies éligibles
    Al->>C: Soumet la modification de la charte
    V->>V: Contrôle les 90 jours et refuse le passage léger vers robuste
    U->>C: Ouvre le scrutin avec toutes les règles figées
    M->>C: Déposent leurs engagements signés
    C-->>M: Reçus signés des engagements, sans révéler les bulletins
    U->>C: Signe la clôture et fige les engagements
    U->>C: Calcule le quorum 3/5 sur les engagements valides
    M->>C: Révèlent bulletin et aléa
    C-->>M: Reçus signés des révélations, selon la visibilité figée
    V->>V: Exclut les bulletins nuls et calcule la majorité 2/3 sur les bulletins valides
    V->>V: Rapproche reçus, journal scellé et listes figées
    V->>V: Rejoue le dépouillement et les calculs sans cosignature
    opt Omission prouvée
        V->>V: Recalcule sur un dossier corrigé qui supplée l'ancien
        C->>C: Conserve le journal, la réclamation et l'ancien dossier
    end
    alt Seuils démocratiques atteints
        U->>C: Publie le dossier et la vue candidate
        E->>E: Examinent la même vue et produisent des attestations
        alt Certificat valide 3X > 2C
            U->>C: Dépose les attestations et le certificat
            V->>V: Attend la résolution des clôtures antérieures indécises
            V->>V: Contrôle la charte source et l'ordre chronologique des clôtures
            U->>C: Enregistre la charte modifiée avec les références du dossier et du certificat
            C-->>M: Nouvelle charte effective à la synchronisation selon l'ordre des clôtures
            opt Réduction du nombre de jetons
                C->>C: Conserve les allocations existantes sans retrait automatique
                C->>C: Plafonne seulement les nouvelles allocations
                C->>C: Conserve l'ancienne charte et l'ancienne liste pour le rejeu
            end
        else Certificat absent
            C->>C: Conserve la charte courante et garde le résultat favorable provisoire
            U->>U: Prépare une nouvelle tentative à époque supérieure sans rouvrir le vote
        end
    else Seuils démocratiques non atteints
        C->>C: Conserve la charte courante et clôt le résultat défavorable
    end
```

La signature de clôture authentifie la liste figée, pas le résultat. Le rejeu indépendant, la vérification formelle et le certificat de coordination remplacent les cosignatures du dépouillement. Les attestations des copies servent uniquement à établir l'unicité forte de la vue retenue : elles ne sont ni des votes supplémentaires ni un veto de membres sur le résultat. Si le quorum technique n'est pas atteint après un résultat démocratique favorable, la charte courante demeure effective et le résultat reste provisoire ; une nouvelle tentative du même dossier clos à époque supérieure est possible sans rouvrir le vote.

Le quorum de participation et la majorité n'ont pas la même assiette. Avec 20 engagements valides, 19 bulletins valides et un bulletin nul, la participation compte 20 tandis que le résultat porte sur 19. Le bulletin nul ne devient ni une approbation ni un rejet et ne retire pas son engagement valide du quorum. Sans bulletin valide, la modification est rejetée.

Les règles sont figées à l'ouverture et communes à toutes les modifications, y compris à celle qui modifie les seuils, dont les nouvelles valeurs ne valent que pour les scrutins suivants. L'ordre chronologique des clôtures prévaut sur les dates de certification et de synchronisation ; une modification postérieure attend la résolution des scrutins antérieurs indécis et une charte source obsolète interdit l'application sans réécriture automatique. Un membre ne dépose qu'une proposition par période glissante de 90 jours par défaut. Seul le passage léger vers robuste est interdit sur le fond, le passage inverse étant autorisé. Les paramètres de sécurité modifiables par la charte et les invariants techniques hors charte sont distingués dans [[rKA Glossaire métier]].

Le scellement protège du vote suiveur, pas du regard d'autrui après révélation. Le secret complet du vote reste une question ouverte du projet.

Le maintien transitoire évite qu'une réduction du nombre de jetons réécrive des priorités déjà exprimées. Le nouveau plafond gouverne seulement les allocations postérieures ; les allocations antérieures restent valides jusqu'à leur retrait délibéré ou leur restitution, et les anciens calculs conservent leurs références de charte et de population.

Cas d'utilisation : « Faire vivre la communauté ». Retour à l'analyse : [[rKA Analyse]].