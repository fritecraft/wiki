---
title: "friteshop"
description: "friteshop fait tourner les boutiques de Fritecraft : une boutique par divinité, vente rapide, stocks communs, prix qui suivent l'offre et la demande."
sidebar:
  order: 2
---

<!-- Page écrite à la main (12/12/2026). Résumé : le détail est dans la section Boutiques (générée par generators/gen_boutiques.py). -->

<img src="/pages/accueil/barrel.png" alt="Tonneau" width="64" height="64" style="float: right; margin-left: 1rem;">

**friteshop** fait tourner les **boutiques** de Fritecraft : on y achète des ressources et on y revend ses butins contre des émeraudes. Le contenu de chaque boutique et tous les prix sont dans la section [Boutiques](/boutiques/).

## Ce qu'il apporte

- **Une boutique par divinité**, et quelques boutiques pratiques (construction, décoration, redstone…), toutes dans un même menu.
- **Achat et vente au clic**, sans écran de quantité : un lot ou une pile à la fois.
- **Vente rapide** de tout l'inventaire, de la main, ou d'un menu où l'on dépose ses objets : chaque objet part à la boutique qui le paie le mieux.
- **Des stocks communs** à tous les joueurs et à tous les mondes : ce que vous vendez, un autre joueur peut l'acheter.
- **Des prix vivants** : au stock normal, un objet est à son prix de référence ; il monte quand le stock se vide et baisse quand il déborde, dans des limites fixes.
- **Des butins rares** qu'on ne peut acheter que si des joueurs en ont vendu.
- **Un plafond de vente par jour**, relevé avec les rangs, pour que les fermes automatiques ne fassent pas exploser l'économie. Une journée commence à 4 h du matin.
- **Des objets à débloquer** : certains ne s'achètent qu'à partir d'un niveau d'adoration.
- **Le paiement par la banque** : les achats sont pris sur votre compte en banque et les ventes y sont versées (voir [fritebank](/plugins/fritebank/)).

## Commandes

| Commande | Effet |
| --- | --- |
| `/shop` (ou `/boutique`) | ouvre le menu des boutiques |
| `/sell` | ouvre le menu de vente |
| `/sellall` | vend tout ce qui peut l'être dans votre inventaire |
| `/sellhand` | vend la pile tenue en main |
| `/plafond` | vos ventes du jour et ce qu'il vous reste à vendre |

Dans une boutique : **clic gauche** pour acheter un lot, **Maj + clic gauche** pour une pile ; **clic droit** pour vendre un lot, **Maj + clic droit** pour vendre tout cet objet.

Par prudence, si le serveur ne peut pas enregistrer un échange, les boutiques se ferment le temps de régler le problème : rien ne s'achète ni ne se vend sans laisser de trace.
