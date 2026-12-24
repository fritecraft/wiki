---
title: "Économie et banque"
description: "Les émeraudes, monnaie de Fritecraft, ce qu'elles valent, et la banque : compte, guichet, paiements entre joueurs."
---

L'économie de Fritecraft repose sur une seule monnaie : les **émeraudes**. Elles existent sous deux formes :

- des **émeraudes en poche** : de vrais objets, que l'on garde dans son inventaire ou dans ses coffres, comme dans le jeu de base, où les villageois échangent déjà contre des émeraudes. Neuf émeraudes forment un bloc d'émeraude ;
- un **compte en banque**, compté en émeraudes, à virgules (par exemple 10,90 émeraudes).

On passe librement de l'une à l'autre au [guichet de la banque](#la-banque). Les émeraudes se gagnent surtout en vendant ses butins dans les [boutiques](/boutiques/) et en livrant les commandes de ses [métiers](/metiers/), et servent à y acheter des ressources, à commercer entre joueurs et à monter dans les [rangs](/rangs/presentation/).

## La banque

Chaque joueur a un compte en banque, ouvert dès sa première connexion, avec un solde de départ de **0 émeraude**.

- **Le même compte partout** : votre compte est le même sur tous les mondes et tous les serveurs de Fritecraft. Ce que vous gagnez dans un monde vous attend dans tous les autres.
- **Les boutiques, les métiers et les récompenses** paient directement sur votre compte, et les achats en boutique y sont prélevés. Les centimes (0,25, 0,66…) y sont gardés : rien ne se perd dans les arrondis.
- **Rien ne se perd** : un achat ou un paiement se fait entièrement ou pas du tout. Si la banque ne répond pas, elle refuse l'opération et votre argent ne bouge pas.

### Le guichet

La commande **`/banque`** ouvre le **guichet** : un menu qui montre votre solde et permet, en un clic :

- de **déposer** toutes vos émeraudes et tous vos blocs d'émeraude, ou seulement la pile que vous tenez en main ;
- de **retirer** des émeraudes (1, 10, 64 ou tout ce que votre sac peut contenir) ou des blocs d'émeraude (1, 10 ou tout) ;
- de voir vos **derniers mouvements** et le **classement** des comptes les mieux garnis.

Un bloc d'émeraude vaut **9 émeraudes**. On ne retire que des émeraudes entières : avec 10,90 émeraudes au compte, vous pouvez en retirer 10, et 0,90 reste sur le compte. Les émeraudes **renommées** ou **spéciales** ne sont jamais prises par le guichet : seules les émeraudes ordinaires se déposent.

### Payer un autre joueur

**`/payer <joueur> <montant>`** (ou `/pay`) envoie des émeraudes de votre compte vers celui d'un autre joueur, par exemple `/payer Ventouz 12,5`. Le paiement est gratuit, sans taxe, et fonctionne même si l'autre joueur est dans un autre monde ou n'est pas connecté : il en sera prévenu à son retour. Vérifiez bien le pseudo : un paiement envoyé ne se reprend pas.

### Toutes les commandes

| Commande | Effet |
| --- | --- |
| `/banque` | ouvre le guichet |
| `/banque solde` | affiche votre solde dans le tchat |
| `/banque deposer` | dépose toutes vos émeraudes et tous vos blocs d'émeraude (`/banque deposer main` : seulement la pile tenue en main) |
| `/banque retirer <nombre>` | retire des émeraudes (`/banque retirer <nombre> blocs` : des blocs ; `/banque retirer tout` : tout ce qui tient dans votre sac) |
| `/banque historique` | vos derniers mouvements : dépôts, retraits, boutiques, paiements… |
| `/banque classement` | les dix comptes les mieux garnis |
| `/payer <joueur> <montant>` | payer un autre joueur (aussi `/pay`) |

## Ce que valent les émeraudes

Une émeraude a de la valeur : au prix normal, la boutique vous donne deux émeraudes pour quatre lingots de fer. Quelques prix de référence, pour se faire une idée :

| Objet | Achat | Vente |
| --- | ---: | ---: |
| <img class="shop-ico" src="/boutiques/icones/diamond.png" alt="" width="32" height="32" loading="lazy"> Diamant | 8 | 2 |
| <img class="shop-ico" src="/boutiques/icones/netherite_ingot.png" alt="" width="32" height="32" loading="lazy"> Lingot de netherite | 106,67 | 30 |
| <img class="shop-ico" src="/boutiques/icones/gold_ingot.png" alt="" width="32" height="32" loading="lazy"> Lingot d'or | 2,67 | 0,66 |
| <img class="shop-ico" src="/boutiques/icones/coal.png" alt="" width="32" height="32" loading="lazy"> Charbon | 0,8 | 0,2 |
| <img class="shop-ico" src="/boutiques/icones/iron_ingot.png" alt="" width="32" height="32" loading="lazy"> Lingot de fer | 2 | 0,5 |
| <img class="shop-ico" src="/boutiques/icones/lapis_lazuli.png" alt="" width="32" height="32" loading="lazy"> Lapis-lazuli | 1 | 0,25 |
| <img class="shop-ico" src="/boutiques/icones/redstone.png" alt="" width="32" height="32" loading="lazy"> Poudre de redstone (lot de 64) | 32 | 8 |
| <img class="shop-ico" src="/boutiques/icones/music_disc_cat.png" alt="" width="32" height="32" loading="lazy"> Disque de musique | 96 | 5,33 |
| <img class="shop-ico" src="/boutiques/icones/carrot.png" alt="" width="32" height="32" loading="lazy"> Carotte | 0,35 | 0,09 |

Un objet se revend en général environ **quatre fois moins cher** qu'il ne s'achète : mieux vaut chercher ses ressources soi-même que les acheter. Les objets rares qui ne se fabriquent pas (disques, têtes…) s'achètent très cher, pour que les trouver reste une vraie récompense.

Ces prix bougent en jeu : ils montent quand le stock d'un objet se vide et baissent quand il déborde. Le fonctionnement complet (stocks, plafond de ventes par jour, limites) est expliqué dans la [présentation des boutiques](/boutiques/).

## Le travail des artisans

Chaque joueur peut exercer deux [métiers](/metiers/). Chaque jour, ils demandent quelques livraisons, payées jusqu'à **deux fois** le prix de vente des boutiques : c'est le meilleur moyen de tirer un bon prix de ce que l'on fabrique. Les objets livrés remplissent les stocks, ce qui profite à tous les acheteurs.

## Et les villageois ?

Les villageois et le marchand ambulant dépannent, sans remplacer les boutiques :

- **ils achètent** vos ressources à la moitié du prix normal des boutiques (par exemple deux émeraudes pour huit lingots de fer) : c'est utile quand le stock d'une boutique déborde ou que votre plafond de ventes du jour est atteint ;
- **ils vendent** les objets des boutiques un peu moins cher qu'elles, environ 20 % de moins, et proposent aussi des cartes, des livres enchantés et des bannières ;
- **64 émeraudes par jour** au plus : c'est ce qu'un joueur peut recevoir des villageois et du marchand ambulant, tous mondes confondus. Au-delà, ils refusent l'échange et vous gardez vos objets. Leur acheter quelque chose reste sans limite. Le compte repart à zéro à 4 h du matin (heure de Paris).

Le trident et les débris de netherite ne se trouvent pas chez eux : ce sont des récompenses d'exploration.
