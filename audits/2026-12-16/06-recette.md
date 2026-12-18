# Recette à préparer et calculs reproduits

[Audit du 16 décembre](README.md) · [Suivi du 18 décembre](07-sources-et-controles.md#suivi) · [Correspondance des scénarios](01-comparaison-et-couverture.md) · [Contrôles du corpus](07-sources-et-controles.md)

**Portée des résultats.** J’ai vérifié le corpus Git et exécuté les calculs Python reproduits ici. Les tests fonctionnels T01 à T55 sont des propositions de recette. Aucun de ces parcours n’a été exécuté sur une application rKA. Les résultats attendus incorporent les arbitrages recommandés par l’audit. Ils doivent évoluer si la communauté retient une autre règle.

## Préparer une séance de lecture contradictoire

Utiliser des données fictives. Driss crée la communauté des Tilleuls. Alice, Bob et Chloé forment un groupe de trois. Driss, Émile et Fatou peuvent être contrôleurs extérieurs. Ajouter Gerhard pour l’essai multilingue et les cas où un contrôleur est indisponible. Préparer deux copies de la même charte, un problème de stationnement et deux actions concurrentes, le garage municipal et un abri collectif. Lancer les votes d’abord avec les mêmes données dans un ordre différent, puis avec une copie incomplète.

Pour chaque essai, relever la révision de charte, les clés habilitées, l’état de départ, les événements reçus par chaque copie et leurs preuves, l’état final et le motif de chaque rejet. Rejouer chaque opération une deuxième fois. Le résultat doit être identique si les entrées sont identiques. Une divergence non arbitrée doit être visible, sans attribution de droits ou de ressources en double.

## 45 essais, un par scénario de l’analyse amendée

### 1 · Faire vivre la communauté

| Test | Scénario | Situation à jouer | Critère de réussite proposé |
| --- | --- | --- | --- |
| <a id="t01"></a>T01 | [01a][src-RA-115] · Fonder | Créer une communauté, puis présenter un miroir divergent et une notice altérée. | Pas de QR validé sur deux états incompatibles. Premier transfert de mandat traçable. |
| <a id="t02"></a>T02 | [01b][src-RA-121] · Dupliquer une communauté | Dupliquer une communauté légère en robuste puis refaire l’opération depuis une communauté robuste. | Racines distinctes, aucune voix ni mandat hérités. L’ancien pseudonyme seul ne prouve rien. Aucun effet sur la source. |
| <a id="t03"></a>T03 | [02][src-RA-127] · Rejoindre | Présenter un QR incohérent, puis un dossier de reprise valide sur la bonne racine. | Arrêt avant collecte dans le premier cas. Dossier restreint orienté vers B dans le second, sans clone des données internes. |
| <a id="t04"></a>T04 | [03a][src-RA-133] · Admission légère | Deux forges reçoivent le même pseudonyme normalisé. Rejouer la seconde demande. | Une seule admission et un seul budget pour ce nom. Seconde demande en conflit. Aucun triplet demandé. |
| <a id="t05"></a>T05 | [03b][src-RA-139] · Admission robuste | Tester 2 oui sur 3, puis 1 oui et 2 silences, puis un triplet incompatible avec le dossier. | Selon la proposition, seul le premier cas réussit. Aucune attestation d’un autre dossier n’est acceptée. |
| <a id="t06"></a>T06 | [03c][src-RA-145] · Insérer dans l’annuaire | Activer N = 5 avec quatre personnes. Une ne répond pas à J+3 puis J+7. | Degré au plus 3, mode dégradé et aucune boucle de tirage. Relance puis réparation ou état incomplet documenté. |
| <a id="t07"></a>T07 | [04a][src-RA-166] · Perte en mode léger | Sans phrase de secours, demander l’ancien nom puis en choisir un autre. | Aucun transfert de droits ni révocation par simple déclaration. Pertes et risque du double compte affichés. |
| <a id="t08"></a>T08 | [04b][src-RA-172] · Perte en mode robuste | Perdre les deux clés, échouer une première fois, puis réussir une demande admissible. | Échange possible par le dossier. Échec sans révocation. Succès avec rotation unique, mêmes groupes et jetons, messages anciens inaccessibles. |
| <a id="t09"></a>T09 | [05][src-RA-178] · Changer la charte | Voter de 7 à 9 jetons, omettre une révélation et laisser un scrutin déjà ouvert. | Bulletin non révélé nul. Vérifier le quorum. Si adopté, deux emplacements supplémentaires une seule fois. Anciennes règles conservées pour le scrutin ouvert. |
| <a id="t10"></a>T10 | [07][src-RA-184] · Relier deux communautés | Ouvrir les publications des Tilleuls aux Jardins, sans réciprocité, puis retirer le lien. | Les Jardins lisent uniquement les publications accordées. Ni écriture, ni vote, ni lecture inverse automatique. Les nouvelles lectures cessent après retrait. |
| <a id="t11"></a>T11 | [38a][src-RA-190] · Démissionner | Abandonner la demande, puis confirmer une autre demande avec deux groupes et trois jetons posés. Rejouer la confirmation. | Abandon sans effet. Ensuite un seul départ, deux places et trois affectations libérées. A et B bloquées pendant la quarantaine robuste. |
| <a id="t12"></a>T12 | [38b][src-RA-196] · Réparer l’annuaire | Exécuter le départ de A dans l’exemple à cinq membres du chapitre 02. | Image naïve refusée. Après réparation, deux voisins distincts de chaque côté, aucun lien vers A et tous les membres joignables. |
| <a id="t13"></a>T13 | [39][src-RA-213] · Gérer le profil | Publier un avatar, mémoriser une recherche, demander la publication du nom, puis exporter la preuve d’un scrutin. | Avertissement avant divulgation durable. Recherche locale. Le dossier du tiers ne contient ni nom, ni avatar, ni empreinte civile. |
| <a id="t14"></a>T14 | [40][src-RA-219] · Suspendre et rétablir | Faire expirer la cotisation pendant un scrutin, ajouter une sanction et renouveler la cotisation. | Liste du scrutin initial stable. Le paiement ne lève pas la sanction. Un mandat échu ne revient pas. |

### 2 · Faire une veille

| Test | Scénario | Situation à jouer | Critère de réussite proposé |
| --- | --- | --- | --- |
| <a id="t15"></a>T15 | [42][src-RA-227] · Suivre un intérêt | Mémoriser (Transports ET Urbanisme) ET NON Avion. Recevoir un doublon de deux miroirs, puis supprimer une étiquette. | Une seule alerte sur un document admissible, rien sur Avion. Filtre à réviser signalé. Aucun abonnement transmis au dépôt. |

### 3 · Coécrire et publier

| Test | Scénario | Situation à jouer | Critère de réussite proposé |
| --- | --- | --- | --- |
| <a id="t16"></a>T16 | [14a][src-RA-235] · Créer le premier texte | Créer dix brouillons, soumettre sept textes dont un refusé puis un huitième. Essayer une action sans problème. | Dix brouillons conservés. Huitième soumission bloquée jusqu’à expiration de la première. Action sans cible publiée refusée. |
| <a id="t17"></a>T17 | [41][src-RA-241] · Modérer l’ébauche | Tirer les modérateurs, recevoir un refus sans passage ni règle, puis simuler l’absence de jury possible. | Avis incomplet écarté. Le silence d’un jury constitué peut admettre l’ébauche. Tirage impossible signalé séparément. |
| <a id="t18"></a>T18 | [14b][src-RA-247] · Créer le groupe | Choisir aucun contrôle, créer le dépôt et interrompre le recensement. Reprendre puis atteindre trois participants. | Un seul groupe, une seule place pour la fondatrice, démarrage du cycle au quorum. Sans conformité finale, pas de jeton. |
| <a id="t19"></a>T19 | [15][src-RA-253] · Entrer ou sortir | Deux demandes pour la douzième place. La première personne en file rejoint entre-temps son cinquième groupe. | Aucun treizième participant ni sixième groupe. Nouveau contrôle à la promotion et passage au rang suivant selon délai. |
| <a id="t20"></a>T20 | [16][src-RA-259] · Modifier en wiki | Deux postes modifient la même section, l’un arrive après le gel. | Conflit présenté pour réconciliation. Aucun écrasement du texte soumis au vote. |
| <a id="t21"></a>T21 | [18][src-RA-265] · Déposer un amendement | Proposer une modification sur deux sections puis changer une base avant ouverture. | Nouvelle comparaison et signature nécessaires. Aucun modèle ne signe pour l’auteur. |
| <a id="t22"></a>T22 | [19][src-RA-271] · Voter les amendements | A touche X, B touche X et Y, C touche Y. Soumettre aussi un bulletin incomplet et deux remplacements parallèles. | Aucune application partielle de B. Origine candidate. Bulletin incomplet rejeté. Une seule révision recevable par votant. |
| <a id="t23"></a>T23 | [20][src-RA-277] · Dépouiller | Rejouer les distributions du chapitre 04 dans deux ordres, sans bulletin, avec un bulletin puis sans le nombre de signatures requis. | Résultat identique à données égales. Origine à zéro. Un bulletin peut suffire selon la fiche longue. Fusion interdite sans preuve collective. |
| <a id="t24"></a>T24 | [21][src-RA-283] · Publier ou continuer | Faire égalité sur publication et mode. Dans un second cycle choisir de publier puis subir un refus de conformité. | Premier cas, poursuite avec amendements. Second cas, reprise des paramètres du même vote. Aucune place libérée. |
| <a id="t25"></a>T25 | [22][src-RA-289] · Dupliquer un travail | Dupliquer un groupe en scrutin depuis un compte autorisé à lire le seul texte public. | Nouvel identifiant et référence à la version source. Aucun message réservé, scrutin actif, jugement ou jeton copié comme actif. |
| <a id="t26"></a>T26 | [23][src-RA-295] · Fusionner des problèmes | Réunir deux problèmes publiés avec un porteur de jetons commun. Refaire sans ancêtre commun. | Aucun double compte ni déplacement automatique. Nouvelle synthèse attribuée si les historiques sont indépendants. |
| <a id="t27"></a>T27 | [44][src-RA-301] · Décider de la composition | Sur exclusion, recueillir deux oui, un non et quatre abstentions, puis tester zéro exprimé. | Personne visée entendue sans voter. Deux tiers atteints dans le premier cas, sous réserve du quorum. Aucune exclusion dans le second. |
| <a id="t28"></a>T28 | [45][src-RA-307] · Apprécier ses pairs | Déposer deux fois la même note, tenter une autoévaluation puis laisser un absent sans réponse. | Au plus une note par paire orientée et groupe, aucune autoévaluation. Après délai, absence distincte de zéro, aucune clôture bloquée. |
| <a id="t29"></a>T29 | [46a][src-RA-313] · Inactivité individuelle | Rédiger tous les jours en wiki sans scrutin pendant 31 jours. Tester ensuite une réelle inactivité. | Aucune éviction du rédacteur. Pour l’inactif, avertissement et contrôle de la durée avant sortie du seul groupe. |
| <a id="t30"></a>T30 | [46b][src-RA-319] · Inactivité collective | Comparer un groupe jamais activé à un groupe en contrôle valide au jour 46. | Premier groupe archivable après avertissement. Second protégé pendant l’instruction. Chaque place est libérée au plus une fois. |
| <a id="t31"></a>T31 | [47][src-RA-325] · Contrôler la conformité | Tenter le tirage à cinq, puis à six. Tester égalité et majorité défavorable motivée. | À cinq, tirage impossible. À six, trois contrôleurs distincts. Égalité favorable. Refus majoritaire renvoyé en 21. |

### 4 · Discuter

| Test | Scénario | Situation à jouer | Critère de réussite proposé |
| --- | --- | --- | --- |
| <a id="t32"></a>T32 | [24][src-RA-333] · Discuter | Deux réponses hors ligne citent une section renommée ensuite. | Deux messages distincts retrouvés sur la bonne révision, sans double affichage. |
| <a id="t33"></a>T33 | [25][src-RA-339] · Recevoir les alertes | Revenir après trois jours hors ligne et synchroniser deux miroirs. | Une notification par événement. Le vote échu est visible comme clos, aucun bouton de vote trompeur. |
| <a id="t34"></a>T34 | [26][src-RA-345] · Résumer un fil | Retirer un message déjà cité, contester le résumé puis couper l’agent. | Synthèse périmée signalée et contenu masqué non réexposé. Lecture directe toujours possible. |
| <a id="t35"></a>T35 | [27a][src-RA-351] · Correspondance privée | Envoyer à Bob et changer sa clé de réception avant dépôt. Inspecter le fichier et les notifications. | Envoi sur clé révoquée bloqué. Sur clé à jour, accès des seuls correspondants et métadonnées visibles annoncées. |
| <a id="t36"></a>T36 | [27b][src-RA-357] · Échanges d’admission | Une candidate en vérification écrit à ses trois vérificateurs puis à une quatrième personne. | Échanges limités au dossier et aux destinataires désignés. Quatrième envoi refusé. Pas de justificatif dans l’historique commun. |
| <a id="t37"></a>T37 | [28][src-RA-363] · Juger un signalement | Signaler deux fois la même version. Essayer de désigner l’auteur au jury. Tester partage puis refus motivé du texte. | Un dossier par version, auteur et déclarant hors jury. Maintien à égalité. Masquage justifié avec possibilité de recours. |
| <a id="t38"></a>T38 | [29][src-RA-369] · Écrire dans deux langues | Traduire, modifier en allemand, changer la source française puis tenter de valider la retraduction. | Avertissement et blocage jusqu’à comparaison. Seule la révision française relue et signée est soumise. |

### 5 · Prioriser et sélectionner

| Test | Scénario | Situation à jouer | Critère de réussite proposé |
| --- | --- | --- | --- |
| <a id="t39"></a>T39 | [30a][src-RA-378] · Prioriser les problèmes | Poser deux jetons du même membre sur P. Déplacer simultanément le même jeton vers Q et R. | Aucun double soutien sur P ni double dépense. Un transfert invalide ne détruit pas la position précédente. |
| <a id="t40"></a>T40 | [30b][src-RA-384] · Juger une action | Déposer Passable, remplacer par Bien, resynchroniser le compte et l’action dans deux ordres. | Une seule note active sur la révision, identique dans les deux vues. Aucune modification après la clôture validée. |
| <a id="t41"></a>T41 | [31][src-RA-390] · Sélectionner et mandater | Rejouer les seuils du chapitre 04, deux premières places concurrentes et l’absence de volontaire au délai. | Résultat conforme à la charte explicitée, une sélection au plus par tour, une restitution. Désélection sans second mouvement. |

### 6 · Garantir la confiance

| Test | Scénario | Situation à jouer | Critère de réussite proposé |
| --- | --- | --- | --- |
| <a id="t42"></a>T42 | [32][src-RA-398] · Échanger sans forge | Importer deux fois le même lot signé, un bulletin remis tard et une opération dépendante d’un acte absent. | Aucun doublon. Le retard est expliqué, l’acte incomplet attend sa dépendance. |
| <a id="t43"></a>T43 | [33][src-RA-404] · Refuser une fusion | Présenter un état où l’autorité a fusionné l’amendement perdant. | Refus motivé et maintien sur le dernier état légal. Preuve conservée et demande de révocation possible. |
| <a id="t44"></a>T44 | [51][src-RA-410] · Faire vérifier par un tiers | Fournir au tiers un dossier de scrutin puis changer le texte déclaré adopté. | Le tiers reproduit le calcul et détecte la substitution. Il n’obtient ni contacts ni justificatifs et ne certifie pas l’unicité humaine. |
| <a id="t45"></a>T45 | [52][src-RA-416] · Reconstituer la communauté | Simuler la disparition des deux forges, deux initiatives simultanées et le retour d’une ancienne copie. | Un seul avis relayé par opération, vérification de la chaîne de confiance, divergence visible. Aucune racine remplacée automatiquement. |

## Dix essais transversaux

| Test | Parcours | Situation et résultat à exiger |
| --- | --- | --- |
| T46 | 06 KR → 33 → 40 | Révoquer une autorité qui contrôle encore une forge et suspendre son suppléant. Une ancienne clé ne peut valider de nouvelle décision. La procédure de vacance reste accessible. |
| T47 | 19 → 20 → 34 KR | Une preuve de remise figure sur un miroir et manque à la clôture. Geler la fusion, instruire le recours et justifier maintien ou nouvelle consultation identifiée. |
| T48 | 26 → 29 → 35 et 36 KR | Une instruction inscrite dans le texte demande de recommander un vote. Elle reste une donnée. Une sortie hors des droits de l’agent est rejetée. Remplacer son exécutant puis refuser l’ancienne clé. |
| T49 | 01b → 37 KR | Reprendre une archive sans signatures individuelles. Distinguer attestation d’import, signature de l’auteur et preuve de vote. Les comptes non confirmés ne participent pas aux quorums. |
| T50 | 15 → 43 KR → 44 → 22 | Une personne en attente consulte un groupe restreint puis demande une copie. Les droits restent identiques par l’interface, l’export et le dépôt accessible. |
| T51 | 14a → 41 → 14b → 21 → 47 → 30 | Essayer de poser un jeton sur une ébauche admise, puis sur la version collective refusée, enfin sur la version conforme. Seule la dernière l’accepte. |
| T52 | 30a → 30b → 31 | Deux miroirs ont des gagnants différents. Tester également une action liée à deux problèmes. Aucun double engagement, priorité restituée seulement sur le problème décisionnaire, conflit visible avant résolution. |
| T53 | 04b → 38a → 38b → 52 | Perdre le fichier local d’annuaire, changer de clé puis quitter la communauté. Un avis de reprise ancien envoyé avec la clé révoquée est refusé. |
| T54 | 05 → 19 → 28 → 46 → 47 | Interrompre la référence de temps pendant les délais. Aucun accord tacite, aucune éviction, aucun résultat définitif tant que les conditions de reprise ne sont pas satisfaites. |
| T55 | 21 → 31 → 51 | Sur petit écran, avec lecteur d’écran puis hors ligne, identifier la révision, le sens de chaque mention, le résultat, la participation et la visibilité du vote sans dépendre des couleurs. Le tiers vérifie la même décision sur son export. |

## Expériences de calcul réalisées

Le bloc ci-dessous est autonome sous Python 3. Les nombres sont des données de test, ni des votes réels ni une mesure de performance. Il modélise les comparaisons des textes et une proposition de départage, sans prétendre fournir une bibliothèque de jugement majoritaire. Le calcul du graphe examine un contre-exemple et une réparation, pas tous les annuaires possibles.

| Vérification | Résultat observé |
| --- | --- |
| Quatre états à 100 membres | Deux cas où les lectures divergent, un accord positif et un accord négatif |
| Bornes proposées, N = 5, 7, 30, 100, 101 | Minima respectifs en jetons et jugements de (2,1), (2,2), (7,6), (21,20) et (21,21) |
| Deux listes de mentions, ordre permuté | B devant A dans les 36 combinaisons. Trois contrôles de bord supplémentaires réussis. |
| Annuaire à deux contacts avec départ de A | Graphe initial valide, raccordement direct invalide, réparation valide. Deux cercles séparés sont rejetés. |
| Capacité, délais et décroissance | Trois contrôleurs extérieurs impossibles à cinq personnes avec trois participants. 132 appréciations à douze. 47 jours excèdent 45. Contribution nette de −0,5 dans l’exemple de 45. |

```python
from collections import Counter
from itertools import permutations
from math import ceil

# A est seule première. L'ordre des mentions va du pire (0) au meilleur (6).
# Bien = 4. Les trois lectures utilisent ici 5 * jetons > membres.
def lectures(n, j, q, mention):
    priorite = 5 * j > n
    return (priorite and 5 * q >= n and mention >= 4,
            priorite and 5 * q > n and mention >= 4,
            priorite and 5 * q > n and mention > 4)

for j, q, m, attendu in [(21,20,5,(True,False,False)),
                          (21,21,4,(True,True,False)),
                          (21,21,5,(True,True,True)),
                          (20,21,5,(False,False,False))]:
    assert lectures(100,j,q,m) == attendu
print("Quatre frontières reproduites")
for n in [5,7,30,100,101]:
    j, q = n//5 + 1, ceil(n/5)
    assert lectures(n,j,q,4)[0]
    assert not lectures(n,j-1,q,4)[0] and not lectures(n,j,q-1,4)[0]
    print(n, "membres, minima proposés", j, q)

# Uniquement le départage proposé pour deux distributions de même taille.
def comparer(a, b):
    a, b = sorted(a), sorted(b)
    assert len(a) == len(b)
    while a:
        i = (len(a)-1)//2
        x, y = a.pop(i), b.pop(i)
        if x != y:
            return 1 if x > y else -1
    return 0

for a in permutations([2,4,6]):
    for b in permutations([3,4,5]):
        assert comparer(a,b) == -1
assert comparer([2,5],[3,4]) == -1
assert comparer([2,4,6],[6,4,2]) == 0
assert comparer([],[]) == 0
print("Départage, 36 permutations et 3 cas limites")

# Chaque chaîne contient les deux voisins aval dans l'ordre des cases.
avant = dict(A="EC", B="CD", C="AE", D="BA", E="DB")
def sortie(g, partant):
    return {u: "".join(g[partant][k] if v == partant else v
                       for k, v in enumerate(voisins))
            for u, voisins in g.items() if u != partant}

def valide(g):
    if any(len(v)!=2 or len(set(v))!=2 or u in v or set(v)-set(g)
           for u,v in g.items()):
        return False
    if Counter("".join(g.values())) != Counter({u:2 for u in g}):
        return False
    for depart in g:
        vus = {depart}
        for _ in g:
            vus |= {v for u in vus for v in g[u]}
        if vus != set(g):
            return False
    return True

apres = sortie(avant,"A")
repare = dict(B="ED", C="DE", D="BC", E="CB")
assert valide(avant) and apres["C"] == "EE" and not valide(apres)
assert valide(repare)
assert not valide(dict(A="BC", B="AC", C="AB", D="EF", E="DF", F="DE"))
print("Annuaire avant, après, réparé", valide(avant), valide(apres), valide(repare))

assert 5-3 < 3 <= 6-3
assert 12*11 == 132 and 30+7+10 > 45
assert 2**(-180/180) - 1 == -0.5
print("Effectifs, durées et demi-vie vérifiés")
```

## Décider du passage à l’étape suivante

1. **Relecture commune.** Pour chaque résultat encore disputé, inscrire la décision dans une règle de charte ou dans le socle commun, puis mettre à jour le test et toutes les variantes. Une règle incertaine ne peut pas produire un test d’acceptation concluant.
2. **Essai de table.** Jouer T16–T24, T31 et T39–T41 avec des résultats écrits indépendamment sur deux postes, puis T47 et T51–T54 avec événements manquants ou désordonnés. Exiger les mêmes résultats, les mêmes motifs et les mêmes budgets à données identiques.
3. **Premier prototype.** Automatiser les préconditions de 19, 20, 21, 30, 31 et 33 avant l’interface complète. Ajouter les tests d’accès et de rotation de clés avant toute identité réelle. Conserver pour chaque test la version du vérificateur, les entrées et le verdict.
4. **Pilote.** Ne retenir pour le pilote que les fonctionnalités dont les P0 sont traités. Faire examiner les données personnelles et le protocole de vote avant usage engageant des personnes ou des ressources. Le succès du bloc Python est indépendant de cette validation.

[src-RA-115]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L115
[src-RA-121]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L121
[src-RA-127]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L127
[src-RA-133]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L133
[src-RA-139]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L139
[src-RA-145]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L145
[src-RA-166]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L166
[src-RA-172]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L172
[src-RA-178]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L178
[src-RA-184]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L184
[src-RA-190]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L190
[src-RA-196]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L196
[src-RA-213]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L213
[src-RA-219]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L219
[src-RA-227]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L227
[src-RA-235]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L235
[src-RA-241]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L241
[src-RA-247]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L247
[src-RA-253]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L253
[src-RA-259]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L259
[src-RA-265]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L265
[src-RA-271]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L271
[src-RA-277]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L277
[src-RA-283]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L283
[src-RA-289]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L289
[src-RA-295]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L295
[src-RA-301]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L301
[src-RA-307]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L307
[src-RA-313]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L313
[src-RA-319]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L319
[src-RA-325]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L325
[src-RA-333]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L333
[src-RA-339]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L339
[src-RA-345]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L345
[src-RA-351]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L351
[src-RA-357]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L357
[src-RA-363]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L363
[src-RA-369]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L369
[src-RA-378]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L378
[src-RA-384]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L384
[src-RA-390]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L390
[src-RA-398]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L398
[src-RA-404]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L404
[src-RA-410]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L410
[src-RA-416]: https://github.com/SergioArbarviro/NotesPubliques-amendedSergio/blob/083c670f58e099657f62cf8af7f736b985586f56/reteKuneAgi/rKA%20Analyse.md?plain=1#L416
