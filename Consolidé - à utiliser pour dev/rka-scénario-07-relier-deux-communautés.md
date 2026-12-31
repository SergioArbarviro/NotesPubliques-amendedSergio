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
titre: 'rKA Scénario 07 : Relier deux communautés'
type: document
themes:
- genie-logiciel
- scenarios
- gouvernance
- git
- kuneagi
resume: 'Scénario de fédération : à l''initiative de Driss, la Coopérative des Tilleuls vote par un scrutin de toute la communauté l''ouverture de l''accès en lecture et le droit de duplication (scénario 22) à ses contenus (Problèmes, Propositions d''Action) à l''association des Jardins du Canal, puis inscrit dans son dépôt un lien de catalogue signé vers le dépôt de l''association. Pas d''annuaire : la fédération est la somme de ces liens ; pas d''obligation de réciprocité ; la communauté reliée est informée de l''ouverture par un moyen externe à reteKuneAgi (un courriel, par exemple) ; les membres de la communauté reliée lisent les contenus publiés sans voter ni poser de Jetons de Priorité ; le lien se retire par un nouveau vote ; ni l''ouverture ni le retrait ne modifient le dépôt de l''autre communauté. Les scrutins et les transitions référencent un dossier de calcul par empreinte.'
schema_version: 1
uid: 01MCW3J8R5N7T9X2B4D6F8H0KQ
date_creation: 2026-12-18
langue: fr
date_modification: 2026-12-30
metadata_verifiees: false
---

# **Relier deux communautés**

## Résumé

À l'initiative de Driss, la Coopérative des Tilleuls vote, par un scrutin de toute la communauté, sur l'ouverture de l'accès en lecture et le droit de duplication (scénario 22) à ses contenus (Problèmes, Propositions d'Action) à l'association voisine des Jardins du Canal. Le vote étant positif \[au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], la communauté inscrit dans son dépôt un lien de catalogue signé vers le dépôt des Jardins du Canal. Il n'y a pas d'annuaire : la fédération est la somme de ces liens. Il n'y a pas d'obligation de réciprocité : l'association des Jardins du Canal n'est pas obligée d'ouvrir ses contenus en lecture à la Coopérative des Tilleuls. L'association des Jardins du Canal est informée de l'ouverture par un moyen externe à reteKuneAgi, un courriel par exemple ; ses membres peuvent lire les Problèmes et Propositions d'Action publiés par les Tilleuls, et les dupliquer (scénario 22), sans voter dans leurs scrutins ni y poser de Jetons de Priorité : pour cela, ils devraient être admis dans la communauté (scénario 2). Le lien peut être retiré par un nouveau vote, sans demander l'accord de l'autre communauté ; ni l'ouverture ni le retrait ne modifient le dépôt de l'autre communauté.

Les scrutins d'ouverture et de retrait figent la charte et le corps électoral par empreinte et produisent un dossier selon [[rKA Dossiers de calcul et seuils entiers]]. La charte fixe leurs assiettes et leurs seuils, que ce scénario ne complète pas. Le lien de catalogue ou son retrait référence l'empreinte du dossier qui autorise la transition.

Les deux communautés conservent des domaines de coordination distincts. Une attestation ou un certificat produit dans l'une ne peut pas autoriser une décision dans l'autre selon [[rKA Coordination des vues et certificats de quorum]]. Ce lien de fédération n'étend pas automatiquement le périmètre des certificats aux scrutins d'ouverture ou de retrait : leur éventuelle coordination doit être déclarée séparément.

## Acteurs en jeu

- **Driss** : membre de la Coopérative des Tilleuls, dont il est une autorité ; à l'initiative du scrutin, il obtient le QR code des Jardins du Canal et signe le lien de catalogue sur la foi du scrutin qui l'a décidé.
- **Membres de la Coopérative des Tilleuls** : votent sur l'ouverture de l'accès en lecture et le droit de duplication (scénario 22).
- **Association des Jardins du Canal** : la communauté voisine, bénéficiaire de l'ouverture ; elle peut ouvrir ses contenus en retour, mais rien ne l'y oblige.
- **Vérificateur** : contrôle, avant fusion, que l'écriture, inscription ou retrait du lien, est correctement signée et que la transition est autorisée par le résultat du scrutin.
- **Dépôt de communauté des Tilleuls** : porte la liste des liens vers les dépôts des communautés auxquelles la Coopérative ouvre ses contenus en lecture et le droit de duplication (scénario 22).
- **Dépôt de communauté des Jardins du Canal** : celui de la communauté bénéficiaire, visé par le lien.
- **Application reteKuneAgi** : clone le dépôt voisin, vérifie l'empreinte de sa clé racine, suit les liens et donne accès aux contenus autorisés.

## Prérequis

- La Coopérative des Tilleuls et l'association des Jardins du Canal existent, chacune avec son dépôt de communauté et sa clé racine.
- Driss dispose du QR code des Jardins du Canal, qui contient l'adresse de leur dépôt de communauté et l'empreinte de leur clé racine.
- La charte des Tilleuls fixe les règles du scrutin de la communauté, dont sa durée.

## Étapes du scénario

1. Driss, membre de la Coopérative des Tilleuls, souhaite que les membres de l'association voisine des Jardins du Canal puissent lire et dupliquer les contenus publiés par sa communauté. Il scanne le QR code des Jardins du Canal : son application clone leur dépôt de communauté et vérifie l'empreinte de leur clé racine. Si l'empreinte ne correspond pas, la vérification échoue et l'application ne propose pas de créer le lien.
2. À son initiative, un scrutin de toute la communauté est ouvert sur l'ouverture de l'accès en lecture et en duplication (scénario 22) aux contenus de la Coopérative des Tilleuls (Problèmes, Propositions d'Action) à l'association des Jardins du Canal.
3. Le vote est positif \[au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\]. Si le résultat est négatif, la procédure s'arrête : aucun lien n'est inscrit dans le dépôt.
4. La communauté inscrit dans son dépôt un lien de catalogue signé vers le dépôt des Jardins du Canal : l'adresse de leur dépôt, l'empreinte de leur clé racine et la portée du lien, la lecture et la duplication des Problèmes et Propositions d'Action publiés. Le lien est signé par une autorité de la communauté, sur la foi du scrutin qui l'a décidé. Le Vérificateur contrôle que le lien est correctement signé et que la transition est autorisée par le résultat du scrutin ; l'autorité fusionne alors le lien dans le dépôt, où il figure dans la liste des liens de catalogue.
5. Il n'y a pas d'annuaire : la fédération est la somme de ces liens. Il n'y a pas d'obligation de réciprocité : l'association des Jardins du Canal n'est pas obligée d'ouvrir ses contenus en lecture et en duplication à la Coopérative des Tilleuls.
6. La communauté des Jardins du Canal, bénéficiaire de l'ouverture, est informée de celle-ci par un moyen externe à reteKuneAgi, un courriel par exemple. Les membres de l'association des Jardins du Canal peuvent lire et dupliquer les Problèmes et Propositions d'Action publiés par la Coopérative des Tilleuls ; leur application distingue clairement ces contenus de ceux de leur propre communauté. Ils ne peuvent ni voter dans ses scrutins, ni y poser de Jetons de Priorité : pour cela, ils devraient être admis dans la communauté (scénario 2).
7. La Coopérative des Tilleuls peut retirer le lien et fermer l'accès par un nouveau vote, sans demander l'accord de l'association des Jardins du Canal : si le vote est favorable au retrait, une autorité inscrit dans le dépôt un fichier signé qui retire le lien de catalogue. Le Vérificateur contrôle que le fichier est correctement signé et que la transition est autorisée par le résultat du scrutin, puis l'autorité fusionne le retrait. Ce retrait ne modifie pas le dépôt des Jardins du Canal.

## Diagramme de séquence Mermaid

```mermaid
sequenceDiagram
    participant D as Driss
    participant M as Membres des Tilleuls
    participant T as Dépôt des Tilleuls
    participant JD as Dépôt des Jardins du Canal
    participant V as Vérificateur
    participant MJ as Membre des Jardins du Canal
    D->>JD: Scanne le QR code, clone le dépôt, vérifie l'empreinte de la clé racine
    D->>M: Ouvre le scrutin sur l'ouverture de l'accès en lecture et le droit de duplication (scénario 22)
    M-->>D: Expriment leur vote
    alt Vote positif au terme de la durée fixée par la charte
        D->>T: Dépose le lien de catalogue signé vers le dépôt des Jardins du Canal
        V->>V: Contrôle la signature et la transition autorisée par le scrutin
        V-->>T: Autorise la fusion
        D->>T: Fusionne le lien, inscrit dans la liste des liens de catalogue
        D-->>MJ: Informe la communauté du Canal par un moyen externe (un courriel, par exemple)
        MJ->>T: Lit et duplique les Problèmes et Propositions d'Action publiés
    else Vote négatif
        T-->>D: Aucun lien inscrit, aucun accès ouvert
    end
    opt Retrait ultérieur par un nouveau vote
        M-->>D: Vote favorable au retrait
        D->>T: Dépose le fichier signé qui retire le lien de catalogue
        V->>V: Contrôle la signature et la transition autorisée par le scrutin
        V-->>T: Autorise la fusion
        D->>T: Fusionne le retrait du lien
    end
```

Ce diagramme montre une fédération sans centre : chaque communauté reste souveraine sur sa liste de membres et sur ses scrutins, et ne partage que ce qu'elle a décidé de montrer. Le lien de catalogue est une référence signée d'une communauté vers une autre : il porte l'adresse du dépôt de la communauté à laquelle l'accès est ouvert, l'empreinte de sa clé racine et la portée de l'ouverture, la lecture et la duplication des Problèmes et Propositions d'Action publiés. Il n'y a pas d'annuaire : la fédération est la somme de ces liens, et chaque communauté peut en retirer un par un nouveau vote, sans demander l'accord de l'autre, en y inscrivant un fichier signé qui le retire. La communauté bénéficiaire est informée de l'ouverture par un moyen externe à reteKuneAgi, un courriel par exemple. Quatre limites accompagnent l'ouverture : elle ne crée aucun droit de vote ni aucun Jeton de Priorité (les membres de la communauté reliée qui veulent contribuer doivent être admis, scénario 2) ; elle ne rend pas obligatoire la réciprocité (l'association des Jardins du Canal peut ouvrir ses contenus en retour, mais rien ne l'y oblige) ; la duplication des contenus implique celle de la paternité de ces contenus ; et elle ne porte que sur les Problèmes et Propositions d'Action, pas sur le reste du dépôt : les notes de comportement coopératif, par exemple, ne se lisent pas entre communautés reliées (scénario 45). Le scrutin qui décide l'ouverture se clôt \[au terme de la durée fixée par la charte / *pas de solution identifiée pour fixer la fin du processus sans horloge*\], comme tous les scrutins.

Cas d'utilisation : « Faire vivre la communauté ». Retour à l'analyse : [[rKA Analyse]].