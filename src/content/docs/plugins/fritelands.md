---
title: "fritelands"
description: "fritelands, en essai : chaque joueur reçoit sa propre île, découpée dans un vrai paysage, à construire seul ou à plusieurs."
sidebar:
  order: 6
---

<!-- Page écrite à la main (12/12/2026). Source : code/fritelands (README). EN ESSAI : rester général, pas de nombres (relances, taille d'équipe) tant que rien n'est validé. -->

:::caution[En essai]
Les îles sont en cours d'essai : leur fonctionnement peut encore beaucoup changer avant l'ouverture.
:::

<img src="/pages/plugins/oak_sapling.png" alt="Pousse de chêne" width="64" height="64" style="float: right; margin-left: 1rem;">

**fritelands** donne à chaque joueur **sa propre île** : un morceau de vrai paysage, avec son relief, ses grottes, ses plages et ses falaises, entouré par la mer. C'est là que vous construisez votre base, à l'abri des autres.

## Votre île

- **Vous choisissez le paysage** : forêt, plaines, montagne, jungle, cerisiers… ou une surprise.
- **Une île par joueur.** Si le paysage ne vous plaît pas, vous pouvez recommencer ailleurs, un nombre limité de fois.
- **Votre île est fermée** au départ : personne n'y entre sans votre accord. Vous pouvez l'**ouvrir aux visiteurs**, qui peuvent alors s'y promener sans rien toucher.
- **Vos affaires vous suivent** : votre inventaire n'est jamais vidé en arrivant, en recommençant ou en rejoignant une équipe.

## Jouer à plusieurs

- **Les amis de confiance** peuvent construire chez vous tout en gardant leur propre île.
- **Une équipe** partage une seule île : en la rejoignant, on devient copropriétaire et on quitte son ancienne île.

## Commandes

| Commande | Effet |
| --- | --- |
| `/ile` | sans île : choisir un paysage ; avec une île : le menu de l'île (rentrer, visiter, ouvrir ou fermer, équipe, réglages) |
| `/ile visiter` | les îles ouvertes aux visiteurs |
| `/ile team trust <joueur>` | faire d'un joueur un ami de confiance |
| `/ile team invite <joueur>` | inviter un joueur dans votre équipe (il accepte avec `/ile team accept`) |
