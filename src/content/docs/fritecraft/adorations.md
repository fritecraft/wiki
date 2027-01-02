---
title: "Adorations"
description: "Les adorations : prier, faire des offrandes, construire un autel et gagner la faveur des neuf divinités."
---

<!-- Page écrite à la main (réécrite le 25/12/2026 pour fritegods). Les offrandes et les matériaux de chaque divinité sont dans la section Adorations (générée par generators/gen_adorations.py). Chiffres : code/fritegods (divinites.yml, autels.yml, rangs.yml, fetes.yml). Styles : « Page Adorations » dans src/styles/fritecraft.css. -->

Les adorations mesurent votre dévotion envers chacune des [divinités](/lore/divinites/). On la gagne en leur rendant service, en priant et en déposant des offrandes sur leurs **autels**. Une divinité bien honorée accorde des titres, fait progresser plus vite ses talents favoris, et ouvre les portes du [clergé](/rangs/presentation/).

Vous n'avez pas à choisir : vous pouvez honorer les **neuf divinités à la fois**, ou vous consacrer à votre préférée.

<nav class="fc-cartes" aria-label="Actions des divinités">
<a href="/adorations/fritegirl/" style="--fc-c:#fed83d"><img src="/pages/divinites/yellow_candle.png" alt="" width="48" height="48"><span><b>Fritegirl</b><small>Combat, force, magie</small></span></a>
<a href="/adorations/hamburgirl/" style="--fc-c:#b02e26"><img src="/pages/divinites/red_candle.png" alt="" width="48" height="48"><span><b>Hamburgirl</b><small>Barbarie, résistance, terre</small></span></a>
<a href="/adorations/nuggetsgirl/" style="--fc-c:#3c44aa"><img src="/pages/divinites/blue_candle.png" alt="" width="48" height="48"><span><b>Nuggetsgirl</b><small>Paix, commerce, agilité</small></span></a>
<a href="/adorations/soupegirl/" style="--fc-c:#f9801d"><img src="/pages/divinites/orange_candle.png" alt="" width="48" height="48"><span><b>Soupegirl</b><small>Réparation, feu, Nether</small></span></a>
<a href="/adorations/sodagirl/" style="--fc-c:#80c71f"><img src="/pages/divinites/lime_candle.png" alt="" width="48" height="48"><span><b>Sodagirl</b><small>Eau, océan, pêche, potions</small></span></a>
<a href="/adorations/candygirl/" style="--fc-c:#8932b8"><img src="/pages/divinites/purple_candle.png" alt="" width="48" height="48"><span><b>Candygirl</b><small>Ruse, discrétion, l’End</small></span></a>
<a href="/adorations/flurrygirl/" style="--fc-c:#3ab3da"><img src="/pages/divinites/light_blue_candle.png" alt="" width="48" height="48"><span><b>Flurrygirl</b><small>Minage, TNT, glace, neige</small></span></a>
<a href="/adorations/chocogirl/" style="--fc-c:#835432"><img src="/pages/divinites/brown_candle.png" alt="" width="48" height="48"><span><b>Chocogirl</b><small>Bois, forêts, tir à l’arc</small></span></a>
<a href="/adorations/hollowgirl/" style="--fc-c:#4b4452"><img src="/pages/divinites/black_candle.png" alt="" width="48" height="48"><span><b>Hollowgirl</b><small>Faim, mort, malédictions</small></span></a>
</nav>

## Gagner de la dévotion

| Geste | Dévotion | Combien de fois |
| --- | ---: | --- |
| Prier devant un autel | 5 | une fois par jour pour chaque divinité |
| Déposer l'offrande du jour | 60 | trois offrandes par jour, une par divinité |
| Accomplir un service du jour (`/quetes`) | 10 | un par jour pour chaque divinité |
| Accomplir une quête de la semaine (`/quetes`) | 50 | une par semaine pour chaque divinité |

- L'autel d'un autre joueur est ouvert à tous, mais une offrande y rapporte **45** points au lieu de 60 : construire le sien vaut la peine.
- **Hollowgirl** ne confie ni service ni quête. En échange, ses offrandes rapportent **90** points.
- Le jour change à **4 h du matin** (heure de Paris).

Les divinités n'écoutent pas le mode créatif.

## Les autels

### Construire un autel

1. Sur votre île, posez une **magnétite**, puis une **bougie** dessus.
2. Allumez la bougie. **Sa couleur désigne la divinité** : jaune pour Fritegirl, rouge pour Hamburgirl… Un clic droit sur l'autel rappelle les couleurs.
3. Faites **Sneak + clic droit** : l'autel est consacré.

Vous pouvez construire autant d'autels que vous voulez. Pour en défaire un, cassez la magnétite : votre dévotion ne change pas.

### Prier et offrir

- **Clic droit** : vous priez, et recevez la **bénédiction** de la divinité, un effet qui dure plusieurs minutes (force, célérité, respiration aquatique…). Une seule bénédiction à la fois.
- Le tchat vous dit alors ce que la divinité **désire aujourd'hui**. L'offrande est la même pour tous les joueurs, et change chaque jour.
- **Clic droit avec l'objet demandé en main** : vous déposez l'offrande. Elle se fait en une fois, avec des objets neufs : ni usés, ni renommés, ni enchantés.

La page de chaque divinité donne la liste de ses [offrandes et sa bénédiction](/adorations/).

### Le rang d'un autel

Un autel bien entouré monte en rang, et sa bénédiction dure plus longtemps. Tout ce qui se trouve à **10 blocs** ou moins de la magnétite compte.

| | Oratoire | Autel | Sanctuaire | Temple |
| --- | :---: | :---: | :---: | :---: |
| Bougies | – | 4 | 8 | 16 |
| Blocs sacrés | – | 24 | 64 | 128 |
| Ornements | – | – | 16, de 3 sortes | 32, de 5 sortes |
| Objets religieux | – | – | 1 | 3 |
| Relique | – | – | – | 1 |
| Votre niveau auprès de la divinité | 1 | 5 | 10 | 15 |
| **Bénédiction** | **10 min** | **20 min** | **30 min** | **45 à 60 min** |

- Les **blocs sacrés**, les **ornements** et la **relique** dépendent de la divinité : ils sont sur [sa page](/adorations/).
- Les **objets religieux** (encensoirs, candélabres, calice…) s'obtiennent auprès du marchand d'équipement religieux, ou contre des [jetons d'artisan](/metiers/#les-jetons-dartisan).
- Votre **niveau** est celui de la personne qui prie. S'il est trop bas pour le rang de l'autel, vous recevez la bénédiction du rang que vous méritez.
- **Sneak + clic droit, la main vide**, affiche le rang de l'autel et ce qui manque pour le suivant.

Le Temple accorde en plus une bénédiction **renforcée** pour la force, la résistance, la célérité et les sauts ; elle dure 45 minutes. Les autres durent 60 minutes.

## Niveaux et titres

Il y a **20 niveaux** par divinité, et chacun demande un peu plus de dévotion que le précédent. Certains portent un titre et accordent un bonus d'expérience pour vos [talents](/talents/) :

| Niveau | Dévotion | Titre | Expérience des talents |
| ---: | ---: | --- | --- |
| 1 | 0 | Converti | – |
| 2 | 25 | Disciple | favoris ×1,1 |
| 4 | 150 | Admirateur | favoris ×1,5 |
| 6 | 375 | Partisan | tous ×1,1 |
| 8 | 700 | Fidèle | favoris ×2 |
| 10 | 1 125 | Zélote | – |
| 12 | 1 650 | Gardien | favoris ×2,5 |
| 14 | 2 275 | Champion | tous ×1,5 |
| 16 | 3 000 | Prêtre | favoris ×3 |
| 18 | 3 825 | Exalté | – |
| 20 | 4 750 | Illuminé | tous ×2 |

« Favoris » désigne les talents favoris de la divinité, « tous » l'ensemble de vos talents. Les bonus ne s'additionnent pas : pour chaque talent, c'est **le meilleur** qui compte. Le titre se choisit avec `/tags` et s'affiche dans le tchat.

Au **niveau 6** de Fritegirl, l'[épée en netherite](/boutiques/fritegirl/) devient disponible dans sa boutique.

## Les talents favoris

Chaque divinité a ses talents favoris : ce sont eux qui profitent de votre adoration.

| Divinité | Talents favoris |
| --- | --- |
| [Fritegirl](/adorations/fritegirl/) | Épées, Alchimie, Herboristerie, Minage |
| [Hamburgirl](/adorations/hamburgirl/) | Masses, Excavation, Réparation, Fonderie |
| [Nuggetsgirl](/adorations/nuggetsgirl/) | Acrobaties, Herboristerie, Bûcheronnage, Excavation |
| [Soupegirl](/adorations/soupegirl/) | Haches, Réparation, Fonderie, Minage |
| [Chocogirl](/adorations/chocogirl/) | Archerie, Bûcheronnage, Herboristerie, Fonderie |
| [Candygirl](/adorations/candygirl/) | Lances, Herboristerie, Excavation, Alchimie |
| [Sodagirl](/adorations/sodagirl/) | Tridents, Pêche, Alchimie, Bûcheronnage |
| [Flurrygirl](/adorations/flurrygirl/) | Arbalètes, Minage, Excavation, Fonderie |
| [Hollowgirl](/adorations/hollowgirl/) | Aucun |

## Les fêtes

La commande `/fetes` montre la fête en cours et les prochains jours sacrés.

### Le jour sacré

Chaque **dimanche**, de 4 h du matin au lundi 4 h, une déesse reçoit. Les huit déesses se relaient, une par semaine.

- **La dévotion est doublée pour toutes les déesses**, pas seulement pour celle qui reçoit : prières, offrandes et services du jour. Les quêtes de la semaine rapportent autant que d'habitude.
- **Les talents favoris de la déesse qui reçoit** progressent **une fois et demie** plus vite.
- **Hollowgirl** reste à l'écart : elle ne reçoit pas, et sa dévotion n'est jamais doublée.

### Les soirées à thème

De temps en temps, l'équipe lance une soirée, d'une heure en général. Les talents du thème progressent alors **une fois et demie** plus vite.

| Soirée | Déesse | Talents |
| --- | --- | --- |
| Soirée des mines | Flurrygirl | Minage, Excavation |
| Soirée des bûcherons | Chocogirl | Bûcheronnage |
| Soirée des moissons | Nuggetsgirl | Herboristerie |
| Soirée de la pêche | Sodagirl | Pêche |

Une barre en haut de l'écran montre le temps restant. Pour la cacher : `/parametres`, puis **Barre des soirées à thème**.

Ces bonus se cumulent avec ceux que vous accordent déjà vos adorations. Les talents ne progressent pas sur les îles : rejoignez un autre monde pour profiter d'une soirée.

## À quoi servent les adorations

- **Les rangs** : pour monter dans le [clergé](/rangs/presentation/), il faut atteindre un certain niveau auprès d'au moins une divinité, et un certain total en additionnant les neuf.
- **Les talents** : plus vous progressez auprès d'une divinité, plus ses talents favoris gagnent de l'expérience vite.
- **Les bénédictions** : un petit coup de pouce avant de partir miner, combattre ou plonger.

## Commandes

| Commande | Effet |
| --- | --- |
| `/adorations` | Le menu des neuf divinités, avec vos niveaux. |
| `/devotion` | Votre dévotion pour les neuf divinités, dans le tchat. |
| `/devotion <divinité>` | Votre niveau et votre progression auprès d'une divinité. |
| `/devotion classement [divinité]` | Les plus dévots, en général ou pour une divinité. |
| `/fetes` | La fête en cours et les prochains jours sacrés. |
| `/tags` | Choisir le titre affiché dans le tchat. |
