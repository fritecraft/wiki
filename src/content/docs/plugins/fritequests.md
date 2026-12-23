---
title: "fritequests"
description: "fritequests tient les quêtes et les collections de Fritecraft : offrandes du jour et quêtes de la semaine des déesses, collections à paliers, succès des divinités, albums à compléter et classements."
sidebar:
  order: 4
---

<!-- Page écrite à la main (12/12/2026, mise à jour le 23/12/2026). Source : code/fritequests (README, SUIVI) et contenu du Test (plugins/fritequests/contenu/). Ne pas publier les montants des récompenses ni le barème des points : ils sont provisoires. Ce qui compte dans les collections des déesses : divinites.yml du Test. -->

<img src="/pages/plugins/bundle.png" alt="Sac" width="64" height="64" style="float: right; margin-left: 1rem;">

**fritequests** récompense ce que vous faites en jouant : couper du bois, miner, pêcher, cultiver, chasser, explorer… Les déesses vous confient des **quêtes**, chaque action compte dans des **collections**, les exploits donnent des **succès**, et chaque découverte remplit des **albums**.

## Les quêtes des déesses

Chaque jour, les huit déesses (toutes sauf Hollowgirl) vous demandent une **offrande** ; chaque semaine, elles vous confient une **quête**. La commande **`/quetes`** les réunit dans un menu : les offrandes du jour sur une ligne, les quêtes de la semaine sur une autre, une colonne par déesse.

- **Les offrandes du jour** sont rapides : quelques minutes chacune (récolter du blé mûr, préparer des potions de soin, pêcher des poissons-globes…). Elles changent chaque jour à 4 h du matin.
- **Les quêtes de la semaine** sont plus longues : une à deux heures de jeu, à faire quand vous voulez dans la semaine. Elles changent chaque lundi à 4 h du matin.
- Ce sont **les mêmes pour tous les joueurs**, sur tous les serveurs. Une quête ne revient pas tout de suite, et deux déesses ne demandent jamais la même chose le même jour.
- Chaque quête accomplie rapporte des **émeraudes**, versées sur votre [compte en banque](/plugins/fritebank/), et de l'**expérience d'adoration** auprès de la déesse. Accomplir **les huit** offrandes du jour, ou les huit quêtes de la semaine, donne un **bonus**.
- À chaque progrès, votre avancement s'affiche au-dessus de la barre d'objets.

## Les collections

Une collection compte vos actions et a plusieurs **paliers**. À chaque palier atteint, une fenêtre s'affiche en haut de l'écran, et vous recevez une **récompense** : des émeraudes versées sur votre compte en banque, de l'expérience d'adoration, parfois un objet ou un titre. Chaque palier n'est récompensé **qu'une fois**, même si vous jouez dans plusieurs mondes.

La commande **`/collections`** ouvre le menu des collections, rangées par lieux de l'archipel.

### Une collection par déesse

Chaque déesse a son lieu dans le menu, et sa collection réunit plusieurs actions de son domaine. Chaque action rapporte des points, plus ou moins selon sa difficulté : le barème est affiché dans le menu.

| Lieu | Collection | Ce qui compte |
| --- | --- | --- |
| **Bois de Chocogirl** | Flèches et forêts | les flèches qui touchent leur cible, les bûches coupées, les pousses plantées, les feuillages coupés |
| **Mines de Flurrygirl** | Neiges et cristaux | la neige creusée, les amas d'améthyste, les vagabonds vaincus |
| **Champs de Nuggetsgirl** | Ferme paisible | les animaux qui ont un petit, les moutons tondus, les cactus et les bambous, les blocs suspects dégagés au pinceau |
| **Côtes de Sodagirl** | Marées et alambics | les potions préparées, la distance parcourue à la nage, les algues et les cornichons de mer |
| **Arène de Fritegirl** | Lame et magie | les monstres vaincus, les objets enchantés |
| **Terres de Hamburgirl** | Terre et fonderie | la terre, le sable, le gravier, l'argile et la boue creusés, les lingots fondus |
| **Forges de Soupegirl** | Forge du Nether | les minerais du Nether, les débris antiques, les objets forgés (netherite, ornements), les soupes et les ragoûts, la distance parcourue sur un arpenteur |
| **Confiserie de Candygirl** | Douceurs de l'End | les gâteaux, les tartes et les cookies, les citrouilles, les pastèques et la canne à sucre, les créatures de l'End vaincues, le vol en élytres, la marche accroupie |

**Hollowgirl**, la neuvième, a son propre lieu, **Les deux visages de Hollowgirl**, avec trois collections : la combattre (**Veilleur de la nuit** : les morts-vivants vaincus) ou la servir (**Tribut à Hollowgirl** : les bêtes sacrifiées ; **La faim est une prière** : chaque point de faim perdu).

### Les autres collections

Les lieux ont aussi des collections plus simples, qui ne comptent qu'une chose : les bûches, les minerais, la roche, la glace d'Hivernel, les cultures, les poissons (et chaque espèce à part). Sur l'**Île Divine**, la collection **Dévotion** compte chacune de vos quêtes accomplies.

## Les succès

Les succès ne passent plus par l'écran des progrès de Minecraft, qui est **vide** : ils sont tous dans le menu `/collections`, sur une rangée de bougies, une par divinité. Il y a des **tâches**, des **objectifs** et des **défis**, sans ordre imposé, et une récompense à chaque quart des succès d'une divinité. Chaque succès obtenu s'affiche en haut de l'écran ; les défis sont aussi annoncés à tout le serveur.

La liste complète, divinité par divinité, est dans la section [Succès](/succes/).

## Les albums

Les albums se remplissent par **découvertes** : une case par biome, créature, fleur, structure ou objet, avec un indice pour la trouver. Chaque découverte rapporte quelques émeraudes, un peu plus pour les plus rares, et l'album entier a ses propres paliers, parfois avec un titre.

| Album | À découvrir |
| --- | --- |
| **Atlas de l'archipel** | les biomes du monde, y compris les nombreux biomes ajoutés au monde de Fritecraft (vallées de lavande, îles célestes, cratères volcaniques…) |
| **Bestiaire** | les créatures |
| **Herbier** | toutes les fleurs |
| **Exploration des structures** | plus de cent structures : villages, temples, ruines, donjons, mines, bastions du Nether, cités de l'End… Une case par bâtiment différent. |
| **Discothèque** | les disques de musique |
| **Ornements d'armure** | les modèles d'ornement d'armure |
| **Tessons de poterie** | les tessons des fouilles et des chambres d'épreuves |
| **Reliques de l'archipel** | les objets propres à Fritecraft |

- L'**Atlas** et le **Bestiaire** ne se remplissent que dans les mondes d'exploration (Survie et Ressources) ; l'**Exploration des structures**, dans le monde Ressources, son Nether et son End.
- Les albums d'objets se remplissent quand vous **ramassez** ou **fabriquez** l'objet, ou quand vous le trouvez dans un **coffre au trésor** que vous êtes le premier à ouvrir.

## L'album de polaroïds

Les [photos rares des neuf divinités](/aventures/polaroids/), trouvées dans les coffres, se collent dans un album à part.

## Règles du jeu

- Votre progression est **la même dans tous les mondes** de survie : rien ne se recommence en changeant de monde.
- Seul ce qui est **naturel** compte : un bloc que vous avez posé puis recassé, une créature sortie d'un générateur ou ce que l'on fait en créatif ne compte pas.
- Les distances comptent **en ligne droite** : tourner en rond ne rapporte rien.
- Les **classements** existent par mois, par année et depuis toujours.

## Commandes

| Commande | Effet |
| --- | --- |
| `/quetes` | ouvre les quêtes des déesses (aussi `/offrandes`) |
| `/collections` | ouvre les collections |
| `/succes <divinité>` | ouvre les succès d'une divinité (`/succes` seul : le menu des collections) |
| `/atlas` | ouvre l'Atlas de l'archipel |
| `/polaroids` | ouvre l'album de polaroïds (aussi `/album`) |
| `/structures` | ouvre l'Exploration des structures |
| `/bestiaire` | ouvre le Bestiaire |
| `/herbier` | ouvre l'Herbier |
| `/classement` | les classements d'une collection (mois, année, total) |

## Bientôt

Les **chroniques**, de longues histoires en plusieurs étapes, et les **événements** du serveur rejoindront fritequests plus tard.
