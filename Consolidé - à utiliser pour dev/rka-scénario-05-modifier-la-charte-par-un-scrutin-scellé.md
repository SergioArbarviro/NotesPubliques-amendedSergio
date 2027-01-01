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
resume: 'Scénario de modification de la charte par un scrutin scellé, avec corps électoral figé, quorum démocratique calculé sur les engagements valides et dossier de calcul vérifiable ; la modification affectant une ressource unique, son application exige un certificat de coordination selon le quorum technique strict 3X > 2C, sans cosignature du dépouillement et, après un résultat démocratique favorable, avec nouvelle tentative à époque supérieure si le certificat manque ; en cas de réduction du nombre de jetons, les allocations existantes sont maintenues jusqu''à leur retrait délibéré ou leur restitution et seules les nouvelles allocations sont plafonnées au nouveau nombre.'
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

L'ouverture fige par empreinte la version de la charte, la modification candidate, le corps électoral et les règles du scrutin. Le quorum démocratique est calculé sur les **engagements valides** reçus avant la clôture. Le dossier de calcul permet de rejouer séparément le quorum et la majorité.

La modification de `_Community.md` affecte une ressource unique : même lorsque le quorum démocratique et la majorité sont atteints, le résultat demeure **provisoire** jusqu'à l'obtention d'un certificat de coordination selon [[rKA Coordination des vues et certificats de quorum]]. Ce quorum technique porte sur des attestations de copies et ne se confond ni avec le quorum sur les engagements ni avec la majorité. La validation repose sur le rejeu indépendant, la vérification formelle et ce certificat, sans cosignature du dépouillement par des membres.

Lorsque la modification réduit le nombre de jetons, par exemple de sept à cinq, les allocations existantes restent valides et conservent leur poids selon la population figée du calcul jusqu'à leur retrait délibéré par leur titulaire (scénario 30a) ou leur restitution lors de la sélection d'une Proposition d'Action (scénario 31a). Aucun retrait automatique n'est effectué. Seules les nouvelles allocations sont plafonnées au nouveau nombre : une allocation est refusée si le total résultant des allocations courantes effectives dépasse ce plafond. Les anciens dépouillements restent rejouables avec l'empreinte de l'ancienne charte et l'ancienne liste de membres.

Règles communes de listes, d'empreintes et de seuils entiers : [[rKA Dossiers de calcul et seuils entiers]].

## Acteurs en jeu

- **Alice** : la membre qui propose la modification.
- **Les membres** : les personnes appartenant au corps électoral figé à l'ouverture.
- **Autorité** : ouvre et clôt le scrutin, construit la vue candidate lorsque les seuils démocratiques sont atteints, puis applique seulement le résultat certifié sans provoquer de retrait automatique des allocations maintenues après une réduction du nombre de jetons.
- **Vérificateur** : rejoue le dépouillement et les calculs, en contrôle la conformité formelle et refuse toute application non justifiée, sans cosigner le résultat.
- **Copies éligibles** : examinent et attestent la même vue de coordination selon le registre des copies ; leurs attestations techniques ne sont ni des votes ni des cosignatures du dépouillement par des membres.
- **Dépôt de communauté** : porte les versions courante et antérieures de la charte, le scrutin, les engagements, les révélations, le dossier de calcul, les vues de coordination, les attestations et les certificats référencés.

## Prérequis

- Alice appartient au corps électoral défini par la charte en vigueur.
- La charte prévoit sa procédure de modification : durée, quorum sous forme de fraction entière, règle de majorité et mode « scellé puis révélé ».
- Les règles et les listes utilisées sont figées à l'ouverture. Elles ne changent pas pendant le scrutin.
- La communauté possède un registre de copies dans son domaine de coordination et applique l'unicité forte définie dans [[rKA Coordination des vues et certificats de quorum]]. Le registre des copies éligibles est distinct du corps électoral démocratique.
- Aucune cosignature du dépouillement n'est requise : la clôture signée, le rejeu indépendant, la vérification formelle et le certificat de coordination assurent la validation sans rouvrir le vote en cas de tentative technique infructueuse.
- Les versions antérieures de la charte, les listes de membres et les vues certifiées sont conservées pour permettre le rejeu des anciens calculs.

## Étapes du scénario

1. Alice rédige la modification de la notice `_Community.md` dans sa copie personnelle et la soumet avec sa justification.
2. Une autorité ouvre le scrutin. La définition contient la question, les dates, la version et l'empreinte de la charte source, l'empreinte de la modification candidate, l'empreinte du corps électoral, le quorum démocratique et la règle de majorité. Ces règles restent inchangées jusqu'à la clôture.
3. Chaque membre choisit sa mention. Son application publie un engagement signé contenant l'empreinte du bulletin mêlée à un aléa, sans publier le bulletin.
4. À l'échéance, l'autorité signe la clôture et fige la vue des engagements. Cette signature authentifie la clôture et la liste figée, non le résultat du dépouillement, et ne constitue pas une cosignature. Sont valides les engagements bien formés, signés par un membre du corps électoral et reçus avant la clôture, avec au plus un engagement courant par membre selon les règles communes.
5. Le quorum démocratique utilise `M`, le nombre de membres du corps électoral figé, et `X`, le nombre d'engagements valides. La fraction et la comparaison sont celles de la charte. Le calcul entier et le dossier sont définis dans [[rKA Dossiers de calcul et seuils entiers]]. Ce `X` démocratique est propre à ce calcul et ne se confond pas avec le `X` technique qui compte les attestations dans [[rKA Coordination des vues et certificats de quorum]].
6. Chaque application révèle alors le bulletin et l'aléa. Le dépouillement vérifie la correspondance avec l'engagement. Un bulletin non révélé, ou dont la révélation ne correspond pas, est nul pour la majorité. Son engagement valide demeure néanmoins compté dans `X` pour le quorum.
7. La majorité est calculée sur les bulletins révélés et valides selon la règle figée à l'ouverture. Elle est distincte du quorum et possède sa propre assiette.
8. Le dépouillement et les deux calculs sont rejoués et vérifiés selon [[rKA Scénario 20 : Dépouiller le scrutin de Jugement Majoritaire et produire la nouvelle version]] et [[rKA Scénario 51 : Faire vérifier un scrutin par un tiers]]. Ce rejeu indépendant, la vérification formelle et le certificat de l'étape 9 remplacent toute cosignature du dépouillement. Si le quorum démocratique et la majorité sont atteints, l'autorité construit alors une vue de coordination candidate selon [[rKA Coordination des vues et certificats de quorum]] : domaine de la communauté, registre source et époque, empreintes de la charte source et de la modification candidate, corps électoral figé, engagements, révélations, règles du scrutin et dossier de résultat. Tant que le certificat est absent, ce résultat est seulement provisoire.
9. Lorsque l'étape 8 a produit une vue candidate, les copies éligibles l'examinent et produisent des attestations selon [[rKA Coordination des vues et certificats de quorum]], indépendamment de leur appartenance au corps électoral. Le `X` technique du certificat compte les attestations valides de copies distinctes ; il ne se confond pas avec le `X` des engagements de l'étape 5, ces assiettes n'étant jamais interchangeables selon [[rKA Dossiers de calcul et seuils entiers]]. Si `3X > 2C`, le certificat technique est assemblé ; lorsque les seuils démocratiques sont aussi atteints, cette certification rend la transition légale et autorise l'autorité à publier la nouvelle charte avec les références du dossier et du certificat. Si les seuils démocratiques ne sont pas atteints, la charte courante reste effective et le résultat défavorable est clos. S'ils sont atteints mais qu'un certificat valide manque, la charte courante reste effective et le dossier candidat est conservé comme provisoire. Dans ce dernier cas, une nouvelle tentative de certification du même dossier clos utilise une époque strictement supérieure, sans rouvrir le scrutin ni exiger de cosignature.
10. À leur prochaine synchronisation, les applications vérifient le certificat et appliquent la nouvelle charte une seule fois ; sans certificat valide ayant précédence pour cette modification, elles conservent la charte courante. Si elle réduit le nombre de jetons, les allocations existantes restent valides et conservent leur poids selon la population figée du calcul jusqu'à leur retrait délibéré (scénario 30a) ou leur restitution lors d'une sélection (scénario 31a) ; aucun retrait automatique n'est effectué. Seule une nouvelle allocation est refusée si le total résultant des allocations courantes retenues dans la vue certifiée dépasse le nouveau plafond. Les anciens scrutins et dépouillements restent rejouables avec l'empreinte de l'ancienne charte et l'ancienne liste de membres. Les attestations tardives alimentent une nouvelle tentative à époque supérieure sans modifier le dossier clos ; le rejeu d'un certificat ne produit aucune double application. Un engagement, une révélation ou un autre acte électoral tardif ne modifie pas le résultat clos et reste soumis aux règles de validité du scrutin.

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
    U->>C: Ouvre le scrutin avec charte source, modification candidate et corps électoral figés
    M->>C: Déposent leurs engagements signés
    U->>C: Signe la clôture et fige les engagements
    U->>C: Calcule le quorum démocratique sur les engagements valides
    M->>C: Révèlent bulletin et aléa
    V->>V: Rejoue le dépouillement et les calculs sans cosignature
    alt Seuils démocratiques atteints
        U->>C: Publie le dossier et la vue candidate
        E->>E: Examinent la même vue et produisent des attestations
        alt Certificat valide 3X > 2C
            U->>C: Dépose les attestations et le certificat
            U->>C: Applique la charte modifiée avec les références du dossier et du certificat
            C-->>M: Nouvelle charte effective à la synchronisation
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

Le scellement protège du vote suiveur, pas du regard d'autrui après révélation. Le secret complet du vote reste une question ouverte du projet.

Le maintien transitoire évite qu'une réduction du nombre de jetons réécrive des priorités déjà exprimées. Le nouveau plafond gouverne seulement les allocations postérieures ; les allocations antérieures restent valides jusqu'à leur retrait délibéré ou leur restitution, et les anciens calculs conservent leurs références de charte et de population.

Cas d'utilisation : « Faire vivre la communauté ». Retour à l'analyse : [[rKA Analyse]].