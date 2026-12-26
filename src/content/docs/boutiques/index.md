---
title: "Boutiques"
description: "Les boutiques de Fritecraft : fonctionnement, prix, stocks et limites de vente."
sidebar:
  label: "Présentation"
  order: 0
---

<!-- Page générée par generators/gen_boutiques.py depuis les fichiers de boutique : ne pas modifier à la main. -->

Les boutiques permettent d'acheter des ressources et de vendre vos butins contre des émeraudes, la monnaie de Fritecraft. Elles sont rangées par affinité : une boutique par divinité, et quelques boutiques pratiques (redstone, construction, décoration…). **18 boutiques, 551 objets.**

| Boutique | Contenu | Objets |
| --- | --- | ---: |
| <img class="shop-ico" src="/boutiques/icones/blue_candle.png" alt="" width="32" height="32" loading="lazy"> [Nuggetsgirl](/boutiques/nuggetsgirl/) | Outils de culture, produits animaux, cultures. | 40 |
| <img class="shop-ico" src="/boutiques/icones/yellow_candle.png" alt="" width="32" height="32" loading="lazy"> [Fritegirl](/boutiques/fritegirl/) | Butins d'exploration et de monstres, objets en or. | 41 |
| <img class="shop-ico" src="/boutiques/icones/red_candle.png" alt="" width="32" height="32" loading="lazy"> [Hamburgirl](/boutiques/hamburgirl/) | Protection, viandes, construction et terrain. | 28 |
| <img class="shop-ico" src="/boutiques/icones/orange_candle.png" alt="" width="32" height="32" loading="lazy"> [Soupegirl](/boutiques/soupegirl/) | Objets du Nether. | 35 |
| <img class="shop-ico" src="/boutiques/icones/black_candle.png" alt="" width="32" height="32" loading="lazy"> [Hollowgirl](/boutiques/hollowgirl/) | Objets obscurs et surnaturels. | 27 |
| <img class="shop-ico" src="/boutiques/icones/lime_candle.png" alt="" width="32" height="32" loading="lazy"> [Sodagirl](/boutiques/sodagirl/) | Objets de l'océan et équipement de pêche. | 34 |
| <img class="shop-ico" src="/boutiques/icones/purple_candle.png" alt="" width="32" height="32" loading="lazy"> [Candygirl](/boutiques/candygirl/) | Objets de l'End et nourritures sucrées. | 28 |
| <img class="shop-ico" src="/boutiques/icones/light_blue_candle.png" alt="" width="32" height="32" loading="lazy"> [Flurrygirl](/boutiques/flurrygirl/) | Minerais, pierres et équipement d'exploration. | 39 |
| <img class="shop-ico" src="/boutiques/icones/brown_candle.png" alt="" width="32" height="32" loading="lazy"> [Chocogirl](/boutiques/chocogirl/) | Arbres, jungle et équipement de chasseur. | 34 |
| <img class="shop-ico" src="/boutiques/icones/oak_door.png" alt="" width="32" height="32" loading="lazy"> [Menuiserie](/boutiques/menuiserie/) | Portes, pancartes, étagères et coffres. | 37 |
| <img class="shop-ico" src="/boutiques/icones/brick.png" alt="" width="32" height="32" loading="lazy"> [Bâtisseur](/boutiques/batisseur/) | Blocs de construction. | 20 |
| <img class="shop-ico" src="/boutiques/icones/shears.png" alt="" width="32" height="32" loading="lazy"> [Atelier](/boutiques/atelier/) | Laine et tapis de toutes les couleurs. | 32 |
| <img class="shop-ico" src="/boutiques/icones/flower_pot.png" alt="" width="32" height="32" loading="lazy"> [Décoration](/boutiques/decoration/) | Fleurs, bougies, lits et lumières. | 19 |
| <img class="shop-ico" src="/boutiques/icones/anvil.png" alt="" width="32" height="32" loading="lazy"> [Outils et armures de base](/boutiques/outils/) | Outils et armures en fer et en cuivre. | 21 |
| <img class="shop-ico" src="/boutiques/icones/redstone.png" alt="" width="32" height="32" loading="lazy"> [Redstone](/boutiques/redstone/) | Tout pour les circuits de redstone. | 27 |
| <img class="shop-ico" src="/boutiques/icones/light_blue_stained_glass.png" alt="" width="32" height="32" loading="lazy"> [Verrerie et béton](/boutiques/verrerie/) | Verres, vitres et béton de toutes les couleurs. | 50 |
| <img class="shop-ico" src="/boutiques/icones/enchanting_table.png" alt="" width="32" height="32" loading="lazy"> [Livres enchantés](/boutiques/livres/) | Les livres des enchanteurs : outils, armures, armes et pêche. | 36 |
| <img class="shop-ico" src="/boutiques/icones/lectern.png" alt="" width="32" height="32" loading="lazy"> [Parchemins et grimoires](/boutiques/parchemins/) | Parchemins et grimoires : soins, réparations, savoirs… et un rayon interdit. | 3 |

## Acheter et vendre

Ouvrez le menu des boutiques avec <code>/shop</code> (ou <code>/boutique</code>), puis choisissez une boutique. Dans une boutique :

- **clic gauche** : acheter un lot ; **Maj + clic gauche** : acheter une pile ;
- **clic droit** : vendre un lot ; **Maj + clic droit** : vendre tout cet objet.

Pour vendre sans passer par les menus :

| Commande | Effet |
| --- | --- |
| <code>/sell</code> | Ouvre le menu de vente : déposez-y les objets, la caisse annonce le total, puis cliquez sur « Vendre ». Si vous fermez le menu, rien n'est vendu et vos objets vous sont rendus. Il s'ouvre aussi depuis <code>/shop</code>, par le bouton « Vendre ». |
| <code>/sellall</code> | Vend tout ce qui peut l'être dans votre inventaire (l'armure portée et la seconde main ne sont pas vendues). |
| <code>/sellhand</code> | Vend la pile que vous tenez en main. |
| <code>/plafond</code> | Affiche vos ventes du jour et ce qu'il vous reste à vendre. |

Hors des menus, chaque objet est vendu à la boutique qui le paie le mieux. Seuls les objets « neufs » se vendent : ni renommés, ni enchantés, ni abîmés. Les livres enchantés font exception s'ils ne portent qu'un seul enchantement, au niveau de la [boutique](/boutiques/livres/) ; ils se vendent un par un, et <code>/sellall</code> les laisse dans votre sac.

Certains objets courants (fleurs, petites plantes…) ne sont proposés dans aucune boutique mais se revendent quand même avec ces commandes : voir les [objets rachetés](/boutiques/revente/).

## Des prix qui suivent le stock

Les stocks sont **communs à tous les joueurs** et à tous les mondes. Ce que les joueurs vendent remplit le stock, ce qu'ils achètent le vide, et il revient doucement vers sa valeur normale avec le temps.

Les objets fabriqués n'ont pas de stock à eux : ils utilisent celui de leurs **matériaux**. Une torche est faite de charbon et d'un peu de bois, un bloc d'or de neuf lingots d'or : acheter un bloc d'or retire neuf lingots du stock, en vendre un en rajoute neuf. La description de l'objet en jeu indique de quoi il est fait et le stock de chaque matériau. Les matériaux d'une même vente sont additionnés avant d'être rajoutés au stock : un bâton vendu seul ne suffit pas à rajouter une bûche, mais une pile entière, si.

Un objet fabriqué s'achète un peu plus cher que ses matériaux, et se revend ce que valent ses matériaux : fabriquer pour revendre ne rapporte donc rien de plus que vendre les matériaux eux-mêmes.

Le prix suit ce stock : au stock normal, l'objet est au **prix de référence** indiqué dans ce wiki. Quand le stock se vide, le prix monte, jusqu'au double ; quand il est bien rempli, il baisse, jusqu'à la moitié. Un objet fait de plusieurs matériaux suit surtout le stock de son matériau le plus précieux. Le prix du moment et sa tendance sont affichés dans la description de l'objet. Acheter pour revendre plus tard n'est donc pas une source de profit. Quelques objets ont un prix fixe.

Les **butins rares** (disques, têtes, butins de monstres rares…) ne se fabriquent pas : leur stock part de zéro, et on ne peut les acheter que si des joueurs en ont vendu.

## Limites de vente

- **Plafond du jour** : chaque joueur peut vendre pour un certain nombre d'émeraudes par jour, toutes boutiques confondues. Si une vente le dépasse, la partie qui passe est vendue et le reste vous est rendu.
- **Limites par catégorie** : les ressources faciles à produire en grande quantité (cultures, bois, pierre, butins des fermes à monstres…) ont en plus une limite de piles vendues par jour, commune à toute leur catégorie. Elle est indiquée dans la colonne « Remarques » des boutiques et dans la description de l'objet en jeu. Là aussi, le surplus vous est rendu. Après chaque vente, le chat récapitule ce qui a été vendu et pour combien.

- **Pour les artisans** : exercer un [métier](/metiers/) augmente la limite et le prix de vente des objets de ce métier.
- **Chez les villageois** : les émeraudes qu'ils vous donnent ne comptent pas dans ce plafond, mais elles ont leur propre limite, voir [Économie et banque](/fritecraft/economie/).

Le jour change à **4 h du matin** (heure de Paris) : plafond et limites repartent à zéro.
